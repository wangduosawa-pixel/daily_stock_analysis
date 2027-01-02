#!/usr/bin/env python3
"""Read one public HTTPS page. Standard library only, Python 3.10+."""
import argparse
import codecs
from datetime import datetime, timezone
from fnmatch import fnmatchcase
import http.client
from html.parser import HTMLParser
import ipaddress
import json
import os
from pathlib import Path
import re
import socket
import ssl
import sys
import time
from urllib import parse, robotparser

NAME = "zh-public-web-local"
AGENT = "LocalPublicReader"
LIMIT = 3 * 1024 * 1024


class Stop(Exception):
    pass


def configuration():
    defaults = Path(__file__).resolve().parents[1] / "sync.json"
    cfg = json.loads(defaults.read_text(encoding="utf-8"))["defaults"]
    path = Path.home() / ".config" / "codex-skills-zh" / (NAME + ".json")
    if os.path.lexists(path):
        if path.is_symlink() or not path.is_file() or path.stat().st_size > 16384:
            raise Stop("请核对本技能的配置文件")
        override = json.loads(path.read_text(encoding="utf-8"))
        if not isinstance(override, dict):
            raise Stop("技能配置应为 JSON 对象")
        cfg.update(override)
    if cfg.get("enabled") is not True:
        raise Stop("本机已停用技能或 enabled 无效")
    if type(cfg.get("allow_browser")) is not bool:
        raise Stop("allow_browser 应为布尔值")
    if type(cfg.get("max_chars")) is not int or not 1 <= cfg["max_chars"] <= 50000:
        raise Stop("max_chars 必须为 1 至 50000 的整数")
    return cfg


def normalize(url):
    if len(url)>4096 or '\\' in url or any(ord(c)<33 or ord(c)==127 for c in url):
        raise Stop("网址格式不支持")
    p = parse.urlsplit(url)
    if p.scheme != "https" or not p.hostname or p.username is not None or p.port not in (None,443):
        raise Stop("仅支持不含账号的公开 HTTPS 链接和标准端口")
    host = p.hostname.encode("idna").decode("ascii").lower().rstrip(".")
    if (len(host) > 253 or not re.fullmatch(r"[a-z0-9.-]+", host) or
        not host.rsplit(".", 1)[-1][:1].isalpha() or "." not in host or
        host.endswith((".local",".internal",".localhost",".lan",".home.arpa")) or
        host == "firecrawl.dev" or host.endswith(".firecrawl.dev")):
        raise Stop("不允许该主机")
    if re.search(r"token|signature|credential|password|secret|api.?key|session|(^|[&;])sig=",parse.unquote_plus(p.query),re.I):
        raise Stop("请去除敏感参数")
    path = parse.quote(p.path or "/",safe="/%:@!$&'()*+,;=-._~")
    query = parse.quote(p.query,safe="/?%:@!$&'()*+,;=-._~")
    return parse.urlunsplit(("https",host,path,query,""))


def public_address(host):
    answers = socket.getaddrinfo(host,443,type=socket.SOCK_STREAM)
    if not answers:
        raise Stop("DNS 无结果")
    for answer in answers:
        ip = ipaddress.ip_address(answer[4][0])
        if (not ip.is_global or ip.is_multicast or ip.is_reserved or ip.is_loopback or
            ip.is_link_local or ip.is_unspecified or ip.is_private or
            (ip.version==6 and (ip.ipv4_mapped or ip.sixtofour or ip.teredo or
              ip in ipaddress.ip_network("64:ff9b::/96")))):
            raise Stop("只允许公网地址")
    return answers[0]


def request(url,limit):
    p = parse.urlsplit(url)
    family,kind,proto,_,endpoint = public_address(p.hostname)
    conn = http.client.HTTPSConnection(p.hostname,timeout=12,context=ssl.create_default_context())
    def connect(address,timeout,source_address=None):
        # 连接已检查的 IP，TLS 仍校验证书中的原始域名。
        sock = socket.socket(family,kind,proto)
        try:
            sock.settimeout(timeout)
            sock.connect(endpoint)
            return sock
        except BaseException:
            sock.close()
            raise
    conn._create_connection = connect
    try:
        target = parse.urlunsplit(("","",p.path,p.query,""))
        conn.request("GET",target,headers={"User-Agent":AGENT+"/1.0","Accept-Encoding":"identity",
                     "Accept":"text/html,application/xhtml+xml,text/plain"})
        with conn.getresponse() as res:
            if res.status != 200:
                return res.status,res.headers,b""
            if res.getheader("Content-Encoding","identity").lower()!="identity":
                raise Stop("不支持压缩响应")
            data = res.read(limit+1)
            if len(data)>limit:
                raise Stop("页面超过大小限制")
            return res.status,res.headers,data
    finally:
        conn.close()


class Body(HTMLParser):
    ignore = {"script","style","noscript","template","svg","nav","footer","aside","form","iframe"}
    blocks = {"p","div","li","br","article","section","main","tr","h1","h2","h3","h4","h5","h6","pre","blockquote"}
    def __init__(self):
        super().__init__()
        self.skip=[]
        self.title=[]
        self.in_title=False
        self.body=[]
        self.main=[]
        self.depth=0
    def add(self,s):
        self.body.append(s)
        if self.depth:
            self.main.append(s)
    def handle_starttag(self,t,attrs):
        if t in self.ignore:
            self.skip.append(t)
        if self.skip:
            return
        if t=="title":
            self.in_title=True
        if t in ("main","article"):
            self.depth+=1
        if t in self.blocks:
            self.add("\n")
        if t in ("th","td"):
            self.add("  ")
    def handle_endtag(self,t):
        if self.skip:
            if t==self.skip[-1]:
                self.skip.pop()
            return
        if t=="title":
            self.in_title=False
        if t in self.blocks:
            self.add("\n")
        if t in ("main","article"):
            self.depth=max(0,self.depth-1)
    def handle_data(self,s):
        if not self.skip:
            if self.in_title:
                self.title.append(s)
            else:
                self.add(s)


def extract(headers,raw):
    mime=headers.get_content_type()
    if mime not in ("text/html","application/xhtml+xml","text/plain"):
        raise Stop("只支持 HTML 和纯文本")
    charset=headers.get_content_charset()
    if not charset and mime!="text/plain":
        m=re.search(br'<meta\b[^>]*charset\s*=\s*["\x27 ]*([A-Za-z0-9._-]+)',raw[:4096],re.I)
        if m:
            charset=m[1].decode("ascii")
    enc=codecs.lookup(charset or "utf-8-sig").name
    if enc not in {"utf-8","utf-8-sig","shift_jis","cp932","euc_jp","iso2022_jp","gb2312","gbk","gb18030","big5","ascii","cp1252","iso8859-1"}:
        raise Stop("页面编码不支持")
    s=raw.decode(enc)
    title=""
    if mime!="text/plain":
        doc=Body()
        doc.feed(s)
        doc.close()
        title=" ".join("".join(doc.title).split())[:240]
        s="".join(doc.main).strip() or "".join(doc.body)
    s="\n".join(" ".join(line.split()) for line in s.splitlines() if line.strip())
    if re.search(r"captcha|verify you are human|just a moment\.\.\.|access denied|sign in to continue|登录后查看|请完成验证|会員限定|ロボットでは",title+" "+s[:700],re.I):
        raise Stop("可能需要验证、登录或订阅")
    return title,s


def fetch(url, get=request, pause=time.sleep, max_chars=50000):
    url=normalize(url)
    host=parse.urlsplit(url).hostname
    rurl="https://"+host+"/robots.txt"
    code,h,raw=get(rurl,512*1024)
    delay=2
    wildcards=[]
    policy=robotparser.RobotFileParser(rurl)
    if code==200:
        if h.get_content_type()!="text/plain" or b"<html" in raw[:500].lower():
            raise Stop("无法确认 robots.txt")
        rules=raw.decode("utf-8-sig")
        # 额外保守检查通配禁令。不因其他路径含有通配符就拒绝整个站点。
        for rule in rules.splitlines():
            key,_,value=rule.partition("#")[0].partition(":")
            value=value.strip()
            if key.strip().lower()=="disallow" and ("*" in value or value.endswith("$")):
                pattern=parse.unquote(value).replace("[","[[]").replace("?","[?]")
                wildcards.append(pattern[:-1] if pattern.endswith("$") else pattern+"*")
        policy.parse(rules.splitlines())
        delay=max(delay,policy.crawl_delay(AGENT) or 0)
        rate=policy.request_rate(AGENT)
        if rate:
            delay=max(delay,rate.seconds/max(rate.requests,1))
        if delay>30:
            raise Stop("站点要求较长的访问间隔")
    elif code not in (404,410):
        raise Stop("robots.txt 无法确认，HTTP "+str(code))
    for _ in range(4):
        resource=parse.unquote(url[len("https://"+host):])
        if code==200 and (not policy.can_fetch(AGENT,url) or
                          any(fnmatchcase(resource,pat) for pat in wildcards)):
            raise Stop("robots.txt 禁止读取")
        pause(delay)
        status,h,raw=get(url,LIMIT)
        if status in (301,302,303,307,308) and h.get("Location"):
            url=normalize(parse.urljoin(url,h["Location"]))
            if parse.urlsplit(url).hostname!=host:
                raise Stop("跨主机跳转，需独立核对目标")
            continue
        if status!=200:
            raise Stop("页面 HTTP "+str(status))
        title,body=extract(h,raw)
        return dict(status="ok" if body else "needs_browser",url=url,title=title,
                    fetched_utc=datetime.now(timezone.utc).isoformat(),text=body[:max_chars],
                    truncated=len(body)>max_chars)
    raise Stop("跳转过多")


def selftest():
    from email.message import Message
    from unittest.mock import patch
    def response(status,body="",content="text/plain",loc=None):
        h=Message()
        h["Content-Type"]=content
        if loc:
            h["Location"]=loc
        return status,h,body.encode() if isinstance(body,str) else body
    def verify(ok):
        if not ok:
            raise Stop("离线测试未通过")
    def refused(fn):
        try:
            fn()
        except Stop:
            return
        raise Stop("离线测试未通过，未能拒绝受限输入")
    def read(*replies):
        queue=iter(replies)
        return fetch("https://example.com/news",lambda u,n:next(queue),lambda d:None)
    absent=response(404)
    html=response(200,"<title>标题</title>头部<main><p>中日 &amp; 文章</p><script>假正文</script></main>尾部","text/html")
    data=read(absent,response(301,loc="/target"),html)
    verify(data["url"].endswith("/target") and data["text"]=="中日 & 文章" and data["title"]=="标题")
    verify(read(absent,response(200,"大阪".encode("cp932"),"text/plain; charset=cp932"))["text"]=="大阪")
    verify(read(absent,response(200,"<script>app()</script>","text/html"))["status"]=="needs_browser")
    verify(read(absent,response(200,"x"*50001))["truncated"])
    refused(lambda:read(absent,response(302,loc="https://other.example.com/")))
    refused(lambda:read(response(200,"User-agent: *\nDisallow: /news")))
    refused(lambda:read(response(200,"User-agent: *\nDisallow: /private"),response(302,loc="/private")))
    refused(lambda:read(response(200,"User-agent: *\nDisallow: /n*")))
    verify(read(response(200,"User-agent: *\nDisallow: /private*"),html)["title"]=="标题")
    refused(lambda:read(response(503)))
    for code in (401,403,429):
        refused(lambda:read(absent,response(code)))
    refused(lambda:read(absent,response(200,"Verify you are human")))
    refused(lambda:read(absent,response(200,"data","application/pdf")))
    for bad in ("https://127.0.0.1/", "https://10.0.0.1/", "http://example.com","https://u:p@example.com","https://example.com:8080","https://api.firecrawl.dev/","https://example.com/?token=x"):
        refused(lambda:normalize(bad))
    for ip in ("127.0.0.1","192.168.2.1","169.254.169.254","::1","fc00::1"):
        with patch.object(socket,"getaddrinfo",return_value=[(2,1,0,"",(ip,443))]):
            refused(lambda:public_address("example.com"))

    verify(read(absent,response(200,"<main>Example</main>","text/html"))["text"]=="Example")
    verify(read(absent,response(200,"中文网页".encode("gb18030"),
                                "text/plain; charset=gb18030"))["text"]=="中文网页")


def main():
    if sys.version_info < (3, 10):
        raise Stop("需要 Python 3.10 或更高版本")
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="action", required=True)
    sub.add_parser("test")
    sub.add_parser("fetch").add_argument("url")
    args = parser.parse_args()
    cfg = configuration()
    selftest()
    result = {"status": "tested", "selftest": "passed", "allow_browser": cfg["allow_browser"]}
    if args.action == "fetch":
        import signal
        from urllib.request import getproxies

        normalize(args.url)
        if set(getproxies()).intersection({"all", "https", "http", "socks"}):
            if not cfg["allow_browser"]:
                raise Stop("检测到代理且本机禁用浏览器备用路径")
            result.update(status="needs_browser", reason="禁止绕开代理，请使用获准的代理浏览器")
        else:
            def timeout(*_):
                raise Stop("总等待时间超过 50 秒")

            signal.signal(signal.SIGALRM, timeout)
            signal.alarm(50)
            try:
                result.update(fetch(args.url, max_chars=cfg["max_chars"]))
            finally:
                signal.alarm(0)
            if result["status"] == "needs_browser" and not cfg["allow_browser"]:
                raise Stop("未取得正文，本机禁用浏览器备用路径")
    print(json.dumps(result, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except (Stop, OSError, ValueError, LookupError, TypeError, http.client.HTTPException) as exc:
        reason = str(exc) if isinstance(exc, Stop) else type(exc).__name__
        print(json.dumps({"status": "stopped", "reason": reason}, ensure_ascii=False), file=sys.stderr)
        sys.exit(2)
