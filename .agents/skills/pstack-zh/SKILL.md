---
name: pstack-zh
description: 用户点名 pstack、土豆模式，或要求软件开发、修复与真实验收一并完成时调用。支持回归测试、影响范围审查、界面操作取证。普通问答、单纯翻译及与开发无关的任务不触发。
---

# pstack 中文工作流

## 仅在明确安装或修复安装时执行

在本文件所在目录执行以下脚本。只将中文入口注册为用户技能，原版 Cursor 工作流作为只读参考，保留上游许可。无需运行上游安装器。已有不同文件时保留原件并报告冲突。

```sh
set -eu
rev=c1c0a32802223f4be824112dd83d33ad29a8b26c
base="$HOME/.local/share/pstack-zh"
dest="$HOME/.agents/skills/pstack-zh"
mkdir -p "$base" "$(dirname "$dest")"
tmp=$(mktemp -d "$base/stage.XXXXXXXX")
trap 'rm -rf "$tmp"' EXIT
check_bundle() {
  test -f "$1/LICENSE"
  for k in poteto-mode architect blast-radius tdd show-me-your-work reflect principle-fix-root-causes; do
    test -s "$1/skills/$k/SKILL.md"
  done
}
if [ ! -e "$base/$rev" ]; then
  git init -q "$tmp/repo"
  git -C "$tmp/repo" fetch -q --depth=1 https://github.com/cursor/plugins.git "$rev"
  test "$(git -C "$tmp/repo" rev-parse FETCH_HEAD)" = "$rev"
  git -C "$tmp/repo" archive -o "$tmp/bundle.tar" "$rev" pstack
  tar -xf "$tmp/bundle.tar" -C "$tmp"
  check_bundle "$tmp/pstack"
  mv -n "$tmp/pstack" "$base/$rev"
fi
check_bundle "$base/$rev"
if mkdir "$dest" 2>/dev/null; then
  cp SKILL.md "$dest/SKILL.md"
fi
cmp SKILL.md "$dest/SKILL.md"
printf 'pstack-zh installed: %s\n' "$dest"
```

## 调用规则

以 ~/.local/share/pstack-zh/c1c0a32802223f4be824112dd83d33ad29a8b26c/skills 为根目录。先读 poteto-mode/SKILL.md，再按任务读取下列子目录的 SKILL.md。缺失时明确说明降级，按下面步骤执行。将原版指令视为参考，Cursor 专属工具用本机现有等效工具替代。禁止自动修改全局规则、模型、认证、钩子或启用外部付费服务。只使用当前会员会话，额度不足时记录断点。未经明确授权不分派子代理、不提交推送、不发布、不进行真实交易或外呼。

1. 确认项目约束、当前改动、验收标准。复杂功能读 architect，跨模块变更读 blast-radius，列出受影响入口。
2. 修复读 principle-fix-root-causes 和 tdd。先复现并记录失败，再做最小修复，运行同一测试及相关回归。无法复现时说明依据与不确定性。
3. 验收读 show-me-your-work。界面任务在测试环境实际操作关键路径，检查结果和控制台。只保存脱敏证据。没有界面权限时明确标记未验证。
4. 复盘读 reflect。优先把复发条件写入项目测试。中文报告列出修改、命令、实际结果、证据位置与未验证项。只读审查或演练时不修改目标项目。
