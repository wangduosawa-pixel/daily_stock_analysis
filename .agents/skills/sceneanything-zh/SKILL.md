---
name: sceneanything-zh
description: 作为 zh-3d-product-design 的场景扩展，在用户指定 SceneAnything、从视频重建房间或车内、拆分检查 Blender 场景并设计配件时使用。普通零件建模仍交给原技能。
---

# SceneAnything 场景到产品

仅在相关请求时运行。沿用 Codex 当前登录，禁止调用收费 API、云算力或上传素材。所有输出用新目录，保留原件。

## 本地操作

以下从技能目录运行。B 指向 Blender 可执行文件。先用空目录做自检，确认输出中的两个独立网格及尺寸。
```sh
"$B" -b --factory-startup --disable-autoexec --python-exit-code 1 -P scene.py -- "$OUT"
```
已有可信 blend 文件时，在 -P 前插入 "$INPUT"，在命令末尾追加 read。核实加载路径及导出清单。若要修改，按清单选取对象，在副本上操作，另存新文件并回读。官方示例从 https://research.nvidia.com/labs/rtr/project/sceneanything/ 进入，按需选择厨房等场景，核对来源、许可与大小，不执行内嵌脚本。

只有视频时先在本机运行
```sh
mkdir "$FRAMES" && ffmpeg -nostdin -n -i "$VIDEO" -vf 'fps=1,scale=960:-2' -frames:v 36 "$FRAMES/%03d.jpg"
```
检查非空、清晰度及视角覆盖，长视频按时间段补抽。记录目标、遮挡、参照物和待测尺寸。先从上述官网核实是否已有官方实现、许可证、硬件要求及免费本地路径。仅在核实兼容且无需付费时按官方文档隔离部署运行并回读结果。否则明确报告自动重建不可用，按关键帧用 Blender 基本体搭建可编辑布局草模，独立命名各物体，标注估算和不可见部分，保存 blend 后用 read 检查。不得把草模、示例或抽帧称为官方重建。

## 产品衔接

需要配件或打印时，读取相邻 zh-3d-product-design/SKILL.md 并执行原流程。传入对象名称、安装方向、可用空间、实测基准、避让区域与公差。清单为世界坐标轴对齐包围盒，单位未定义时仅列 Blender 单位。已声明的比例也需用实测长度校准并用第二处尺寸复核。缺数据时只做概念样件。交付时分列输入来源、生成方法、文件、实测与估算、未验证项。
