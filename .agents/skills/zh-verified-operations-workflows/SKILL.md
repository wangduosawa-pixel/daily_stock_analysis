---
name: zh-verified-operations-workflows
description: 当用户需要可验证的运维操作时使用。用日志与目标状态交叉验证，避免重复写入。
---

# 可验证的运维操作

1. 从当前对话和已授权资料确定目标、输入和交付范围。只追问影响结果的缺失信息。
2. 规范参数，调用获准脚本，对可安全重试的短暂失败设置上限。
3. 用日志与目标状态交叉验证，避免重复写入。
4. 用简体中文先给结论，再附成果位置、验证依据和未通过项。无法运行的步骤标为未验证，勿模拟成功。

仅在已授权范围内执行外发、发布、扣款、删除或权限变更。默认隐藏密钥与个人标识。

来源主题：[Run verified operations](https://learn.chatgpt.com/use-cases/verified-operations-workflows)。个人中文改编，非官方译文。
