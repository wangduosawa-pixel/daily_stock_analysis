# 上游组件目录

15 项来自 [KANA 的公开3D场景分享](https://x.com/KanaWorks_AI/status/2138845191582908785)，各项目仓库已于 2027-01-01 核实存在。下列包是常见入口，安装前重新查对应上游文档、发布版本、许可证和包管理器元数据；不将 GitHub 仓库名自动当成 npm 包名。未经核实不安装。默认不复制任何源码或素材；公开 GitHub 不等于所有资产都可商用。

| 工具与官方仓库 | 常用软件包/接入形式 | 作用 |
|---|---|---|
| [mrdoob/three.js](https://github.com/mrdoob/three.js) | `three` | Three.js 核心渲染：相机、材质、灯光、阴影、几何体与场景树。 |
| [pmndrs/postprocessing](https://github.com/pmndrs/postprocessing) | `postprocessing` | 后期效果：景深、辉光和色调，验证已有渲染管线兼容性。 |
| [ashima/webgl-noise](https://github.com/ashima/webgl-noise) | `GLSL 源文件（非默认 npm 依赖）` | 连续噪声：云、水、纹理扰动。按选用函数保留许可证及署名。 |
| [Alchemist0823/three.quarks](https://github.com/Alchemist0823/three.quarks) | `three.quarks` | 粒子系统：水花、尘土等；按需要限粒子预算。 |
| [georgealways/lil-gui](https://github.com/georgealways/lil-gui) | `lil-gui` | 本地调试面板：灯光、雾、材质、粒子、性能开关。 |
| [pmndrs/react-three-fiber](https://github.com/pmndrs/react-three-fiber) | `@react-three/fiber` | React 场景组件，使用兼容的 React/Three.js 版本。 |
| [pmndrs/drei](https://github.com/pmndrs/drei) | `@react-three/drei` | R3F 辅助组件：天空、阴影、相机等，验证版本。 |
| [yomotsu/camera-controls](https://github.com/yomotsu/camera-controls) | `camera-controls` | 相机移动及目标过渡；不重复绑定相机。 |
| [tweenjs/tween.js](https://github.com/tweenjs/tween.js) | `@tweenjs/tween.js` | 时间插值、非物理的镜头及 UI/物体动画。 |
| [dimforge/rapier](https://github.com/dimforge/rapier) | `@dimforge/rapier3d-compat` | 浏览器 3D 刚体物理，按目标构建选择官方 JS/WASM 变体。 |
| [gkjohnson/three-mesh-bvh](https://github.com/gkjohnson/three-mesh-bvh) | `three-mesh-bvh` | 复杂网格的空间索引、拾取或射线加速。 |
| [goldfire/howler.js](https://github.com/goldfire/howler.js) | `howler` | 声音播放、空间音效、静音及浏览器音频解锁。 |
| [donmccurdy/glTF-Transform](https://github.com/donmccurdy/glTF-Transform) | `@gltf-transform/core / @gltf-transform/cli` | 离线资产清理、网格/纹理优化，使用副本与兼容解码器。 |
| [mrdoob/stats.js](https://github.com/mrdoob/stats.js) | `stats.js` | 开发模式 FPS、帧时间观察，不把调试 UI 内置到正式游戏。 |
| [microsoft/playwright](https://github.com/microsoft/playwright) | `@playwright/test` | 开发依赖：自动启动、键盘/触控模拟、截图、回归及控制台检查。 |

## 选择和安装

纯 Three.js 游戏最小集合通常是 Three.js + 按需 Rapier；R3F 仅在 React 项目使用，再按需添加 Drei。光影、音频和模型工具在原型稳定后选择；Playwright 与性能调试放入开发依赖。所有新增依赖锁定到经核验兼容版本，记录变更和撤销办法。原有项目锁文件必须保留。
