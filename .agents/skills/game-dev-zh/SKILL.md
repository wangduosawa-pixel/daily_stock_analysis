---
name: game-dev-zh
description: 开发或调试网页游戏、儿童学习闯关、赛车、触控玩法、多人联机、交互式三维产品展示、程序化地图、物理碰撞及游戏打包时使用。按需选择组件并验证可玩性。纯 CAD 建模和打印切片交给已有设计技能。
---

# AI 游戏开发与三维交互系统 V1.0

## 执行步骤

1. 确认目标设备、玩法或展示目标与交付格式。检查当前项目、锁文件、现有引擎、资源格式及测试入口。复用已有栈，新项目使用独立目录。仅咨询或选型时不安装。
2. 先完成可操作的最小场景。每个场景默认用一个主引擎。按需从下表选取，说明每项用途。无须下载整个目录。上游仓库名不能直接当作包名。
3. 引入前核对上游 README、发布版本、依赖兼容性、代码与素材许可。示例只作参考。许可不明时跳过并说明。使用原包管理器在项目内锁定版本，保留已有配置。默认本地运行，不开通付费 API、不上传私人模型、不自动发布。
4. 实现输入、状态切换、暂停与重置。物理使用固定时间步，限制后台恢复时的追帧。移动端先降低像素比和后期效果，再按实测调整。退出时清理事件、音频和渲染资源。

## 组件目录


### 画面与特效

- [pmndrs/postprocessing](https://github.com/pmndrs/postprocessing) — Three.js 后期辉光与景深
- [patriciogonzalezvivo/lygia](https://github.com/patriciogonzalezvivo/lygia) — LYGIA 着色器，逐项核对许可
- [00vchannel/00GameDevs-VFX-Library](https://github.com/00vchannel/00GameDevs-VFX-Library) — 00GameDevs 特效素材，检查目标引擎和素材授权
- [PavelDoGreat/WebGL-Fluid-Simulation](https://github.com/PavelDoGreat/WebGL-Fluid-Simulation) — WebGL 流体效果示例，先测移动端性能

### 场景生成与展示

- [mxgmn/WaveFunctionCollapse](https://github.com/mxgmn/WaveFunctionCollapse) — WaveFunctionCollapse 地图生成算法参考，验证关卡可达性
- [dgreenheck/ez-tree](https://github.com/dgreenheck/ez-tree) — EZ-Tree 生成树木
- [ZyFou/ProceduralTerrains](https://github.com/ZyFou/ProceduralTerrains) — Procedural Terrains 地形生成参考，先核对运行环境
- [sparkjsdev/spark](https://github.com/sparkjsdev/spark) — Spark 高斯泼溅场景展示，另建碰撞代理

### 渲染、引擎与示例

- [mrdoob/three.js](https://github.com/mrdoob/three.js) — Three.js 网页三维渲染
- [BabylonJS/Babylon.js](https://github.com/BabylonJS/Babylon.js) — Babylon.js 综合三维引擎
- [playcanvas/engine](https://github.com/playcanvas/engine) — PlayCanvas 网页游戏引擎
- [KilledByAPixel/LittleJS](https://github.com/KilledByAPixel/LittleJS) — LittleJS 二维闯关
- [phoboslab/q1k3](https://github.com/phoboslab/q1k3) — Q1K3 第一人称游戏架构参考，仅研究设计

### 物理与操作

- [dimforge/rapier](https://github.com/dimforge/rapier) — Rapier 刚体与碰撞，按维度选 JS/WASM 绑定
- [yomotsu/camera-controls](https://github.com/yomotsu/camera-controls) — Camera Controls 三维镜头控制
- [KilledByAPixel/ZzFX](https://github.com/KilledByAPixel/ZzFX) — ZzFX 合成音效，用户操作后开启声音
- [juliangarnier/anime](https://github.com/juliangarnier/anime) — Anime.js 菜单与界面动效
- [yoannmoinet/nipplejs](https://github.com/yoannmoinet/nipplejs) — nipplejs 触屏摇杆

### 联机与交付

- [dmotz/trystero](https://github.com/dmotz/trystero) — Trystero 点对点联机，核查信令与中继需求
- [richardtallent/vite-plugin-singlefile](https://github.com/richardtallent/vite-plugin-singlefile) — vite-plugin-singlefile 内联打包，另查外部资源

## 选型示例与验收

- 日语假名闯关：LittleJS 或复用现有二维框架。验证答题反馈、重玩清零、触屏点击和静音。
- 手机赛车：Three.js + Rapier，按需增加 nipplejs。测试转向、刹车、撞墙、复位、触控取消和横竖屏切换。
- 产品展示：从现有设计流程接收模型副本，核对单位和坐标轴，使用 Three.js + Camera Controls 测试旋转、缩放、复位。仅在输入为兼容泼溅数据时考虑 Spark。保留工程源文件。
- 多人模式：明确需要时才连接网络，校验消息和状态归属。用两个独立客户端验证加入、同步、断线与重连。
- 单文件交付：构建后断网打开，检查纹理、字体、音频、WASM 和网络请求。无法完全内联则交付资源目录和本地启动说明，标明限制。

运行项目现有检查和生产构建，在可用浏览器实际操作核心流程，检查控制台异常。报告所选组件与版本、许可待查项、启动方式、测试环境、通过项、未测项与回退方法。区分模拟视口与真机测试。
