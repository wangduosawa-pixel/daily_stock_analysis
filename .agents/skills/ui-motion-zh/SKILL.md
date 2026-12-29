---
name: ui-motion-zh
description: 为网页、React 应用、仪表盘和移动网页设计或实现 UI 动效。用户要求苹果风格、液态玻璃、数字滚动、卡片拖拽排序、按钮反馈、背景特效、布局过渡或缓动调优时按需使用。纯数据分析、后端任务、原生 SwiftUI 和三维场景物理计算不触发。
---

# 中文 UI 动效设计与实现

## 工作顺序

1. 判断用户要方案还是要改代码。只咨询时提供选型与限制，不安装。实施时先读项目约定、工作区清单、锁文件、组件、主题与测试脚本，确认目标浏览器、框架、SSR、包管理器及现有动效依赖。记录已有改动，保留业务逻辑、数据和用户修改。
2. 把需求拆为触发动作、变化属性、结束状态和无动画替代。简单悬停与透明度变化优先 CSS。每项只选一个主要实现，复用已有库。非 React 页面优先原生方案或框架适配包，不为特效引入整套 React。
3. 按下表定位上游，从对应版本的官方文档确认安装方法、导出、peerDependencies 和许可。使用项目包管理器在目标子包安装兼容版本，更新原锁文件。组件源码先在临时目录预览，核对依赖和差异后只引入选中组件，不覆盖同名文件、全局样式或配置。避免全局安装和批量克隆。无法核实来源时保留基础交互并说明。
4. 实现后运行相关测试，检查实际页面，修复并复测。交付时列出采用的库与版本、改动文件、测试结果、未验证设备和回退办法。

## 八个上游与调用方法

| 需求 | 官方仓库 | 实施要点 |
|---|---|---|
| 玻璃浮层 | [Liquid Glass React](https://github.com/rdev/liquid-glass-react) | React 包 `liquid-glass-react` 仅用于小面积浮层。Safari、Firefox 不依赖位移折射，提供半透明底色、边框与可选 backdrop-filter，检查文字对比度。 |
| 弹簧与布局 | [Motion](https://github.com/motiondivision/motion) | 包 `motion`。React 用 `motion/react` 的 layout 和 AnimatePresence，列表使用稳定 key。普通 JS 从 motion 导入 animate，卸载时停止动画。 |
| 金额滚动 | [NumberFlow](https://github.com/barvian/number-flow) | React 用 `@number-flow/react`，原生页面可用 `number-flow`。传数值和 locale、format，保留原始精度与币种，空值显示占位，禁用动画时显示同一终值。 |
| 拖拽排序 | [dnd kit](https://github.com/clauderic/dnd-kit) | 新项目评估 `@dnd-kit/react`，已有 `@dnd-kit/core` 与 `@dnd-kit/sortable` 沿用对应版本，禁止混用两代 API。稳定 ID、独立把手、键盘上下移、取消还原，落下后再按原逻辑保存。 |
| 控件反馈 | [Animate UI](https://github.com/imskyleen/animate-ui) | 按官方组件注册表挑选开关、按钮或折叠面板。保留焦点、禁用态与可访问名称，等待期间防重复提交，失败可重试。 |
| 标题与背景 | [React Bits](https://github.com/DavidHDev/react-bits) | 选匹配项目的 JS/TS、CSS/Tailwind 版本。装饰层不拦截点击，离屏或标签隐藏时暂停，低性能设备改静态背景。 |
| 进度与微交互 | [Magic UI](https://github.com/magicuidesign/magicui) | 选公开免费组件，按当前主题接入。复制成功以写入结果为准，进度绑定实际任务，未知进度显示等待态。 |
| 自定义缓动 | [Bézier Easing](https://github.com/gre/bezier-easing) | CSS 能满足时使用 cubic-bezier。JS 逐帧计算可用 `bezier-easing` 的 BezierEasing(0.22, 1, 0.36, 1)，输入归一化到 0 至 1，验证两端值。 |

保留适用的版权及许可证声明。Animate UI 和 React Bits 带 Commons Clause，使用前核对目标版本条款，不打包转售或分发其组件库。此技能只维护上游链接与操作指引，不附带第三方源码。

## 验收

- 优先 transform、opacity。响应 prefers-reduced-motion，关闭非必要位移、数字滚动、循环背景，保留清晰状态。避免 SSR 水合差异，清理监听器、计时器和动画帧。
- 运行项目已有类型检查、构建和相关测试。检查窄屏与桌面、键盘焦点、触摸滚动、控制台错误。需要 Safari 时优先实机，WebKit 模拟单独标注。
- 数字测试负值、零、千位进位和快速连续刷新。排序测试首尾移动、取消、键盘操作和持久化失败。只执行涉及当前改动的测试。
- 自检可用虚构资产卡片，金额从 999.99 变到 1000.00，支持重排与减少动态效果。不得连接真实账户。没有页面运行证据时仅报告静态检查结果。

## 选型示例

- “让持仓总额平滑变化”选 NumberFlow，不改变收益计算。
- “让卡片可拖动排序”先选 dnd kit，仅当需要额外布局过渡时配合 Motion，避免两个库同时控制同一节点的 transform。
- “给 iPhone 的房屋查看器加玻璃楼层切换栏”先实现可读的 CSS 浮层，再按浏览器能力增强，不改三维模型。
- “查一下美债收益”不调用本技能。
