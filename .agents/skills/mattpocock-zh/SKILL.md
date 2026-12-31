---
name: mattpocock-zh
description: 中文调用 Matt Pocock 工程技能。用于明确指定 Matt、grill-me、grill-with-docs 等技能，或需要复杂需求澄清、规格拆解、测试驱动开发、疑难故障诊断、架构分析与代码审查时。简单修改跳过完整流程。
---

# 软件工程中文入口

按用户语言输出，默认简体中文。先读项目约定、现有实现和测试，保护未提交工作。已使用 pstack 或其他流程时沿用已有计划与验证结果，只补遗漏步骤。明确指定的技能优先，不自动串联全部技能。

## 选择和执行

- 计划讨论用 grill-me。涉及项目决策且需要沉淀文档时用 grill-with-docs。能从项目查清的先查，每次只问一个会影响实现的关键问题，附建议与理由。仅讨论时不落盘。
- 新功能先明确一个可观察的验收示例，再用 to-spec 和 to-tickets 拆分。仅在要求实施时用 implement。每次以公开接口测试一个行为，确认失败原因符合预期，再实现、重构并重跑。已有规格直接复用。
- 故障先记录预期、实际、最小复现和环境。每次验证一个假设，修复后重跑复现用例和相关测试。无法复现时区分推测与证据。
- 架构评估先给出当前依赖、候选边界、迁移代价和回退方法。审查按严重程度给出文件位置、触发条件、影响与验证办法。只要求评估时不改代码。
- 不自动发布、提交、发消息、创建远程工单、启用收费 API 或改全局配置。结束列出实际改动、测试结果和未验证项。

## 原版按需加载

来源 https://github.com/mattpocock/skills （MIT）。固定提交 558baad362af1352fb24c7998d758ba15ed8d581。下表链接相对于该提交根目录。
优先读取本技能目录下 upstream/ 对应路径，或使用同版本本地副本。缺失时用 GitHub 只读获取 https://github.com/mattpocock/skills/blob/558baad362af1352fb24c7998d758ba15ed8d581/ 加表中路径对应的文件。按需读取其相对引用，保留项目权限边界，不执行未经检查的脚本。无法读取时说明仅使用上面的中文流程，不声称已执行原版。

- `ask-matt` 按目标推荐最短工作流 — `skills/engineering/ask-matt/SKILL.md`
- `grill-with-docs` 逐项澄清项目需求，维护术语表与决策记录 — `skills/engineering/grill-with-docs/SKILL.md`
- `triage` 按复现条件、影响和下一步整理问题 — `skills/engineering/triage/SKILL.md`
- `improve-codebase-architecture` 找出接口复杂且封装不足的模块，给出改造候选和图示 — `skills/engineering/improve-codebase-architecture/SKILL.md`
- `setup-matt-pocock-skills` 检查项目约定并规划接入 — `skills/engineering/setup-matt-pocock-skills/SKILL.md`
- `to-spec` 整理范围、接口、非目标和验收标准 — `skills/engineering/to-spec/SKILL.md`
- `to-tickets` 按可独立验收的功能拆任务，注明依赖 — `skills/engineering/to-tickets/SKILL.md`
- `implement` 按任务逐步实现、测试并审查 — `skills/engineering/implement/SKILL.md`
- `implement-spec` 按照完整规格逐项实现和验收 — `skills/engineering/implement-spec/SKILL.md`
- `wayfinder` 为大型变更划分阶段和验证点 — `skills/engineering/wayfinder/SKILL.md`
- `retro` 复盘返工原因并建议流程改进 — `skills/engineering/retro/SKILL.md`
- `prototype` 用可丢弃的隔离原型验证关键假设 — `skills/engineering/prototype/SKILL.md`
- `diagnosing-bugs` 复现并缩小故障范围，验证根因并添加回归测试 — `skills/engineering/diagnosing-bugs/SKILL.md`
- `research` 基于仓库证据回答技术问题并标注出处 — `skills/engineering/research/SKILL.md`
- `tdd` 先写失败测试，再最小实现，最后重构 — `skills/engineering/tdd/SKILL.md`
- `domain-modeling` 统一业务术语和边界 — `skills/engineering/domain-modeling/SKILL.md`
- `codebase-design` 分析模块职责、依赖和接口 — `skills/engineering/codebase-design/SKILL.md`
- `code-review` 检查行为正确性和可维护性，按风险列出证据 — `skills/engineering/code-review/SKILL.md`
- `pr` 起草变更摘要、验证结果与风险 — `skills/engineering/pr/SKILL.md`
- `wizard` 设计交互式命令行向导 — `skills/engineering/wizard/SKILL.md`
- `grill-me` 追问计划中的关键假设，不默认写文档 — `skills/productivity/grill-me/SKILL.md`
- `handoff` 汇总进展、证据、未解决事项和下一步 — `skills/productivity/handoff/SKILL.md`
- `teach` 分步讲解并安排练习 — `skills/productivity/teach/SKILL.md`
- `to-questionnaire` 将待决策事项整理为问卷 — `skills/productivity/to-questionnaire/SKILL.md`
- `wait-what` 发现矛盾时定位误解并重新核对 — `skills/productivity/wait-what/SKILL.md`
- `grilling` 逐项追问影响决策的分歧 — `skills/productivity/grilling/SKILL.md`
- `writing-for-agents` 编写简洁可验证的智能体操作说明 — `skills/productivity/writing-for-agents/SKILL.md`

## 验收示例

“只讨论小计的预算方案”选 grill-me，不写文件。“行情簿切换币种后合计错误”选 diagnosing-bugs，先验证币种、汇率日期与舍入。“只改标题”直接修改并做针对性检查。
