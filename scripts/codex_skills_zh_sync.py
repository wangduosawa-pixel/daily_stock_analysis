"""macOS: run with a persistent Python 3.10+ venv containing PyYAML.
python sync.py install | run | status
Source of truth: .agents/skills/<id>/SKILL.md on codex-skills-zh.
Optional sync.json example:
{"requires":["node"],"defaults":{"language":"zh"},"checks":["references/guide.md"]}
Defaults are written to ~/.config/codex-skills-zh/<id>.json only if absent.
Read these settings in the skill. Checks are required nonempty relative files.
No remote hooks, shell commands or package lifecycle scripts run during sync.
"""
import os, sys, json, hashlib, shutil, tempfile, subprocess, plistlib, fcntl
import datetime, re, ast, logging, logging.handlers
from pathlib import Path
import yaml

HOME = Path.home()
BASE = HOME / "Library/Application Support/CodexSkillsZH"
DEST = HOME / ".agents/skills"
OLD = Path(os.environ.get("CODEX_HOME", HOME / ".codex")) / "skills"
CFG = HOME / ".config/codex-skills-zh"
URL = "https://github.com/wangduosawa-pixel/daily_stock_analysis.git"
BRANCH = "codex-skills-zh"
LABEL = "local.codex.skills.zh"
PLIST = HOME / "Library/LaunchAgents" / (LABEL + ".plist")
LOG = logging.getLogger("sync")

def command(*args, cwd=None):
    return subprocess.check_output(args,cwd=cwd,timeout=300,stderr=subprocess.PIPE,
        env=dict(os.environ,GIT_TERMINAL_PROMPT="0",GIT_LFS_SKIP_SMUDGE="1"))

def save(path,data):
    tmp = path.with_suffix(".pending")
    tmp.write_text(json.dumps(data,ensure_ascii=False,indent=2))
    tmp.replace(path)

def metadata(d):
    s = (d/"SKILL.md").read_text(encoding="utf-8-sig")
    parts = re.split(r"(?m)^---[ \t]*$",s,maxsplit=2)
    if len(parts)!=3 or parts[0].strip() or not parts[2].strip():
        raise ValueError("invalid SKILL.md")
    info = yaml.safe_load(parts[1])
    for key in ("name","description"):
        if not isinstance(info.get(key),str) or not info[key].strip():
            raise ValueError(key)
    return info["name"].strip().casefold()

def digest(d):
    h=hashlib.sha256()
    if d.is_symlink() or not d.is_dir():
        raise ValueError("unsafe directory")
    for p in sorted(d.rglob("*")):
        if p.is_symlink():
            raise ValueError("link conflict")
        if p.is_dir(): continue
        if not p.is_file(): raise ValueError("special file")
        h.update(str(p.relative_to(d)).encode()+b"\0")
        h.update(bytes([bool(p.stat().st_mode & 0o111)]))
        h.update(hashlib.sha256(p.read_bytes()).digest())
    return h.hexdigest()

def test(d):
    name=metadata(d)
    for p in d.rglob("*"):
        if not p.is_file(): continue
        if p.suffix==".py": ast.parse(p.read_bytes(),filename=str(p))
        if p.suffix==".sh": command("/bin/bash","-n",str(p))
        if p.relative_to(d).as_posix()=="agents/openai.yaml":
            spec=yaml.safe_load(p.read_text())
            if not isinstance(spec,dict): raise ValueError("agent metadata")
    cfg=json.loads((d/"sync.json").read_text()) if (d/"sync.json").exists() else {}
    if not isinstance(cfg,dict) or set(cfg)-{"requires","defaults","checks"}:
        raise ValueError("sync.json schema")
    for field in ("requires","checks"):
        if not isinstance(cfg.get(field,[]),list): raise ValueError(field)
    for rel in cfg.get("checks",[]):
        p=d/rel
        if Path(rel).is_absolute() or ".." in Path(rel).parts or not p.is_file() or not p.stat().st_size:
            raise ValueError("check failed: "+rel)
    missing=[]
    for tool in cfg.get("requires",[]):
        if not re.fullmatch(r"[A-Za-z0-9_.+-]+",tool): raise ValueError("tool")
        if not shutil.which(tool): missing.append(tool)
    if not isinstance(cfg.get("defaults",{}),dict): raise ValueError("defaults")
    return name,cfg.get("defaults"),missing

def fetch():
    repo=BASE/"source"
    if not repo.exists():
        with tempfile.TemporaryDirectory(dir=BASE) as t:
            temp=Path(t)/"repo"
            command("git","init","-q",str(temp))
            command("git","sparse-checkout","init","--no-cone",cwd=temp)
            command("git","sparse-checkout","set","--no-cone","/.agents/skills/",cwd=temp)
            temp.rename(repo)
    command("git","fetch","--depth=1","--no-tags",URL,"refs/heads/"+BRANCH,cwd=repo)
    rev=command("git","rev-parse","FETCH_HEAD",cwd=repo).decode().strip()
    command("git","checkout","--detach","-f",rev,cwd=repo)
    src=repo/".agents/skills"
    if src.is_symlink() or src.parent.is_symlink() or not src.is_dir(): raise ValueError("source")
    return src,rev

def sync(src,rev):
    DEST.mkdir(parents=True,exist_ok=True)
    CFG.mkdir(parents=True,exist_ok=True)
    state=BASE/"managed.json"
    managed=json.loads(state.read_text()) if state.exists() else {}
    report={"revision":rev,"time":datetime.datetime.now().isoformat(),"skills":{}}
    names={}
    for root in (DEST,OLD):
        for p in root.glob("*/SKILL.md"):
            try: names.setdefault(metadata(p.parent),set()).add(p.parent.resolve())
            except Exception: pass
    for d in sorted(src.iterdir()):
        if not d.is_dir() or d.name.startswith("."): continue
        key=d.name
        dest=DEST/key
        status=report["skills"]
        try:
            if not re.fullmatch(r"[\w-][\w.-]*",key): raise ValueError("folder name")
            new=digest(d)
            name,defaults,missing=test(d)
            legacy=OLD/key
            if not os.path.lexists(dest) and legacy.is_dir() and not legacy.is_symlink():
                dest=legacy
            if names.get(name,set())-{dest.resolve()} or dest.is_symlink() or legacy.exists() and legacy.resolve()!=dest.resolve():
                raise ValueError("existing skill elsewhere")
            old=digest(dest) if dest.exists() else None
            if old and old!=new and old!=managed.get(key):
                raise ValueError("local changes preserved")
            if missing and old and old!=new: raise ValueError("missing: "+",".join(missing))
            conf=CFG/(key+".json")
            created=False
            if old!=new:
                with tempfile.TemporaryDirectory(dir=BASE) as tmp:
                    stage=Path(tmp)/key
                    shutil.copytree(d,stage)
                    if digest(stage)!=new: raise ValueError("copy")
                    backup=BASE/"backups"/key/str(old)
                    backup.parent.mkdir(parents=True,exist_ok=True)
                    if old:
                        if backup.exists(): backup=backup.with_name(old+"-"+os.urandom(4).hex())
                        dest.rename(backup)
                    moved=False
                    try:
                        stage.rename(dest)
                        moved=True
                        if defaults is not None and not os.path.lexists(conf):
                            with conf.open("x") as f:
                                created=True
                                json.dump(defaults,f,ensure_ascii=False)
                        if digest(dest)!=new or test(dest)[0]!=name: raise ValueError("verification")
                        save(state,{**managed,key:new})
                    except BaseException:
                        if created: conf.unlink(missing_ok=True)
                        if moved: dest.rename(stage)
                        if old: backup.rename(dest)
                        raise
            else:
                if defaults is not None and not os.path.lexists(conf):
                    with conf.open("x") as f: json.dump(defaults,f,ensure_ascii=False)
                if key not in managed: save(state,{**managed,key:new})
                elif managed[key]!=new: save(state,{**managed,key:new})
            managed[key]=new
            names.setdefault(name,set()).add(dest.resolve())
            status[key]="installed" if old is None else "updated" if old!=new else "verified"
            if missing: status[key]+="; pending dependencies: "+",".join(missing)
        except Exception as e:
            status[key]="skipped: "+str(e)[:200]
    save(BASE/"status.json",report)
    return report

def install():
    if sys.platform!="darwin": raise RuntimeError("macOS only")
    target=BASE/"sync.py"
    if PLIST.exists() and plistlib.loads(PLIST.read_bytes()).get("ProgramArguments",[])[1:2]!=[str(target)]:
        raise RuntimeError("LaunchAgent conflict")
    PLIST.parent.mkdir(parents=True,exist_ok=True)
    if Path(__file__).resolve()!=target.resolve():
        shutil.copyfile(__file__,BASE/"sync.new")
        (BASE/"sync.new").replace(target)
    job=dict(Label=LABEL,ProgramArguments=[sys.executable,str(target),"run"],
        RunAtLoad=True,StartInterval=1800,ProcessType="Background",
        EnvironmentVariables={"PATH":os.environ["PATH"],"CODEX_HOME":str(OLD.parent)},
        StandardErrorPath=str(BASE/"launch-error.log"))
    PLIST.write_bytes(plistlib.dumps(job))
    domain="gui/"+str(os.getuid())
    subprocess.run(["launchctl","bootout",domain+"/"+LABEL],capture_output=True)
    command("launchctl","bootstrap",domain,str(PLIST))
    command("launchctl","print",domain+"/"+LABEL)
    print(PLIST)

def main():
    os.umask(0o077)
    BASE.mkdir(parents=True,exist_ok=True)
    mode=sys.argv[1]
    if mode=="install": return install()
    if mode=="status": return print((BASE/"status.json").read_text())
    if mode!="run": raise ValueError(mode)
    handler=logging.handlers.RotatingFileHandler(BASE/"sync.log",maxBytes=500000,backupCount=3)
    handler.setFormatter(logging.Formatter("%(asctime)s %(message)s"))
    LOG.addHandler(handler)
    LOG.setLevel(logging.INFO)
    with (BASE/"lock").open("a") as lock:
        try: fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
        except BlockingIOError: return
        try:
            report=sync(*fetch())
            pending=[k for k,v in report["skills"].items() if v.startswith("skipped") or "pending dependencies" in v]
            marker=BASE/"attention.json"
            if pending and sys.platform=="darwin":
                if not marker.exists() or json.loads(marker.read_text())!=pending:
                    note='display notification "有 '+str(len(pending))+' 个技能存在冲突、依赖或验证问题，详见 status.json" with title "Codex 中文技能库"'
                    subprocess.run(["/usr/bin/osascript","-e",note],capture_output=True)
                    save(marker,pending)
            else: marker.unlink(missing_ok=True)
            LOG.info("%s %d skills",report["revision"],len(report["skills"]))
            for k,v in report["skills"].items():
                if v!="verified": LOG.info("%s %s",k,v)
            (BASE/"last-error").unlink(missing_ok=True)
        except Exception as e:
            LOG.error("sync failed %s",type(e).__name__)
            (BASE/"last-error").write_text(datetime.datetime.now().isoformat()+" "+type(e).__name__)
            raise

if __name__=="__main__": main()
