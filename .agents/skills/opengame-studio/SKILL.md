---
name: opengame-studio
description: 当用户要求安装、打开或排查 OpenGame、游戏工作台、试玩模板、制作或修改 HTML5/Three.js 小游戏、调试游戏交互时按需使用。普通应用界面、行情簿、小计、投资分析及非游戏建模不触发。
---

# OpenGame 中文工作台

仅首次部署或明确要求修复时执行完整安装。日常先检测已有实例和工作区，只启动缺失的服务。与现有游戏技能配合，由本技能管理工作台和本地连接，避免重复生成项目。

## 安装和配置
1. 读取 https://github.com/nexu-io/opengame/blob/main/docs/opengame-setup.md 的公开 main 本地流程，核对源码和 package.json。检查 macOS 架构、可用空间、Git、Git LFS、npm、Node.js ≥22.18 及上游版本约束。复用兼容工具，用已有包管理器补缺，优先用户级隔离，不替换系统 Node。不得绕过公司权限。
2. 检查已有 OpenGame 来源、版本、工作区和 MCP。兼容则复用，保留未提交修改和原数据。新装用下列命令，目标已存在时不得覆盖。记录实际提交和构建结果，仅在首次或依赖变化时安装依赖。不要批量下载素材。
```bash
set -e
mkdir -p "$HOME/.opengame"
cd "$HOME/.opengame"
git -c filter.lfs.process= -c filter.lfs.smudge= -c filter.lfs.required=false clone --depth 1 --single-branch --branch main https://github.com/nexu-io/opengame.git studio
cd studio
git lfs install --local --skip-smudge
npm ci --include=optional
npm run build:studio
export APP_DATA_DIR="$HOME/.opengame/workspace"
mkdir -p "$APP_DATA_DIR"
npm run prepare:account
```
3. 本地账户初始化前核实脚本用途，保持凭据私密。仅使用本机已登录的 ChatGPT 订阅版 Codex；核对登录方式，避免继承计费 API 密钥或代理。不启用付费推理、云生成、购买额度、自动充值或对外发布。无法确认费用时只做本地操作，说明受限功能。
4. 在源码目录使用相同 APP_DATA_DIR 执行 npm start，确认仅监听回环地址，读取实际 previewUrl 并打开其 /game 页面。若监听外网则停止本次实例并按源码支持的本地绑定设置重启。为当前用户生成可重复使用的“打开 OpenGame.command”，保存到可写的用户目录，使用绝对路径和正确 PATH，后台保留进程与私有日志，等待就绪，复用同工作区健康实例，超时报告日志，不强杀占用端口的其他服务。无需开机自启。
5. 用 codex mcp list/get 检查本地 stdio 服务，先备份需变更的配置，按 codex mcp add --help 增量注册 opengame。环境 APP_DATA_DIR 与工作台完全一致，命令用 node 的绝对路径，参数为 --experimental-strip-types 和源码 mcp.ts 绝对路径。已有同名不同配置则保留并用唯一别名。不要输出密钥。工作台支持时选择本机 Codex，无法直连则由当前 Codex 经 MCP 操作。

## 验收
- 检查进程、监听地址、/game HTTP 响应，在浏览器确认模板卡片正常加载。试玩内置 Tidebreaker，验证画面推进和键盘操作，检查控制台异常。无浏览器工具时尝试本地 Playwright。
- 实际执行 MCP initialize、tools/list 并调用可用的只读项目或模板列表工具，核对同一工作区。区分独立协议测试与 Codex 会话发现。新会话验证技能可发现、游戏请求匹配、普通应用修改不匹配。无法实测的逐项标记待验证。
- 重开启动器验证未产生重复实例。报告设备、版本、技能路径、工作区、启动器、可点击网址、测试证据和失败项。失败只回滚本次变更，保留用户数据。

## 日常使用
按需启动并复用工作台。先定位指定项目，修改前保存快照，制作新游戏使用独立目录和原创或获授权素材。仅取所选模板，验证输入、画面、碰撞、重开和目标设备布局，返回本地试玩地址。未要求时不发布、不上传项目。若无法加载 MCP，明确告知并用本地工程及浏览器完成可执行部分。
