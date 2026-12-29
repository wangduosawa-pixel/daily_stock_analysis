---
name: premium-frontend-ui
description: 为网页或 Web 应用设计、实现和测试前端界面。适用于小计记账界面改版、投资仪表盘与交互图表、拖拽导入、命令面板、深色模式、无障碍弹窗、微交互和动画。仅查账、投资分析、后端任务不触发。
---

# 高级前端设计与交互

## 先确定范围

读取目标项目规则、清单、锁文件、主题、相邻组件与测试。识别框架、渲染方式、包管理器及现有依赖。只要求建议时只给方案。实现时先复用现有组件，缺少能力才按下表选用。原生 SwiftUI 或非 React 项目优先使用平台组件，禁止仅为引入组件迁移框架。保留数据、接口、权限、导航和历史功能。

## 八个上游项目与选择规则

| 需求 | 官方源码 | 接入与验收 |
| --- | --- | --- |
| 重点数字、卡片微动效 | [Magic UI](https://github.com/magicuidesign/magicui) | 核对 React、Tailwind 与组件依赖，仅引入所需开源组件。检查源码和许可证，避开付费模板。金额原值可复制，读屏只读最终值。 |
| 弹窗、菜单、标签页 | [Radix UI](https://github.com/radix-ui/primitives) | 按需选用 @radix-ui/react-dialog 等原语，绑定标题与描述，验证 Tab 焦点、Esc 关闭及焦点归还。 |
| 列表重排、页面过渡、手势 | [Motion](https://github.com/motiondivision/motion) | 核对已装版本，新版 React 可用 motion/react。使用稳定键，优先透明度和位移。提供按钮替代拖动。 |
| 文件拖放与选择 | [React Dropzone](https://github.com/react-dropzone/react-dropzone) | 使用 react-dropzone 的 useDropzone 和原生文件输入，限制类型、大小、数量，展示拒绝原因。服务端复核，选择文件后按已有授权流程上传。 |
| 趋势、K 线、资产分布 | [Apache ECharts](https://github.com/apache/echarts) | 从 echarts/core 注册必要图表、组件及渲染器。客户端挂载，监听容器尺寸，卸载时清理监听和实例。提供可读表格，标明币种、单位与时区。 |
| SVG 路径、编排动画 | [Anime.js](https://github.com/juliangarnier/anime) | 用 animejs 对应主版本的时间线 API，离开页面时清理。普通过渡优先 CSS 或已有 Motion，避免两个引擎操作同一属性。 |
| 全局命令搜索 | [cmdk](https://github.com/pacocoursey/cmdk) | 用 cmdk 创建命令面板，支持 ⌘K、Ctrl+K 和触屏入口，处理中文输入法组合态，验证空结果、方向键与回车。按权限筛选动作。 |
| 明暗切换按钮 | [React Toggle Dark Mode](https://github.com/JoseRFelix/react-toggle-dark-mode) | 先验证 react-toggle-dark-mode 与当前 React 兼容。按钮连接现有主题状态，保留系统跟随和用户偏好，验证刷新无闪烁。若不兼容用原生开关。 |

## 执行步骤

1. 明确主要操作和页面信息层级。沿用设计变量，先处理加载、空白、错误、正常四种状态。遵守 prefers-reduced-motion，减少动态时直接呈现最终状态。
2. 从上表挑最少的实现，核对上游 README、许可、版本和同伴依赖。在目标子项目用原包管理器安装并更新对应锁文件。禁止全局批量安装、强制忽略依赖冲突或执行未经检查的远程脚本。
3. 只用模拟数据测试。小计按币种分组，分别核对支出、退款和净支出，缺失值不能当零。投资图表区分实际与预测。知识库上传先显示文件预览和错误，测试时禁止发送真实文件。
4. 执行项目已有类型检查、lint、相关测试和构建。浏览器检查 390px 和 1440px 宽度、键盘、触屏替代入口、明暗主题、减少动态和控制台。列出变更、依赖、验证证据与未测项。未经要求不发布或推送。

## 独立验收

在临时 React 项目中用模拟数据实现月度支出折线图与 CSV 拖放区。用 ECharts 和 React Dropzone，保留点击选择入口。输入支出 1200 JPY、退款 200 JPY、另有支出 8 USD，应分别显示净支出 1000 JPY 和 8 USD。检查非法文件拒绝、图表缩放及重复挂载。只做技能选择测试时输出所选库和理由，不改文件。
