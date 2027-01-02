# 我的 Codex 中文技能库

依据 [官方目录](https://learn.chatgpt.com/use-cases/llms.txt) 的 121 个主题独立编写，按个人用途重组。这里提供简版操作指引，不是全文翻译或内置服务。安全与部分生物研究条目只做防御复核或资料整理。

## 使用

在检出本分支的项目根目录启动 Codex，输入下方调用名并补充材料。跨项目使用可把需要的 zh- 开头的技能目录复制到 ~/.agents/skills/ 下，保留已有同名目录，重新启动会话。需要相应应用、授权和运行环境。仅保存技能不会启动定时任务。

- `$zh-dcf-model 依据附件年报建立三情景估值，列出所有假设。`
- `$zh-manage-your-inbox 整理今天的开户邮件，只给草稿。`
- `$zh-incident-to-tested-fix 检查通话中断日志，先复现再修复。`

## 办公与协作

| 编号 | 技能 | 调用 | 来源 |
|---|---|---|---|
| 1 | [演示文稿制作与改版](.agents/skills/zh-generate-slide-decks/SKILL.md) | `$zh-generate-slide-decks` | [Create or revise a slide deck](https://learn.chatgpt.com/use-cases/generate-slide-decks) |
| 2 | [邮箱清理与回复草稿](.agents/skills/zh-manage-your-inbox/SKILL.md) | `$zh-manage-your-inbox` | [Get your email to inbox zero](https://learn.chatgpt.com/use-cases/manage-your-inbox) |
| 4 | [电脑界面操作](.agents/skills/zh-use-your-computer-with-codex/SKILL.md) | `$zh-use-your-computer-with-codex` | [Use your computer with ChatGPT](https://learn.chatgpt.com/use-cases/use-your-computer-with-codex) |
| 5 | [项目跟进助手](.agents/skills/zh-project-teammate/SKILL.md) | `$zh-project-teammate` | [Set up a project teammate](https://learn.chatgpt.com/use-cases/project-teammate) |
| 12 | [每日工作简报](.agents/skills/zh-daily-work-brief/SKILL.md) | `$zh-daily-work-brief` | [Set up a work chief of staff](https://learn.chatgpt.com/use-cases/daily-work-brief) |
| 29 | [定制活动传单](.agents/skills/zh-make-a-custom-flyer/SKILL.md) | `$zh-make-a-custom-flyer` | [Make a custom flyer](https://learn.chatgpt.com/use-cases/make-a-custom-flyer) |
| 31 | [持续推进可验证目标](.agents/skills/zh-follow-goals/SKILL.md) | `$zh-follow-goals` | [Follow a goal](https://learn.chatgpt.com/use-cases/follow-goals) |
| 39 | [会前准备](.agents/skills/zh-meeting-prep-briefs/SKILL.md) | `$zh-meeting-prep-briefs` | [Prepare meeting briefs](https://learn.chatgpt.com/use-cases/meeting-prep-briefs) |
| 42 | [新员工入职安排](.agents/skills/zh-new-hire-onboarding/SKILL.md) | `$zh-new-hire-onboarding` | [Coordinate new-hire onboarding](https://learn.chatgpt.com/use-cases/new-hire-onboarding) |
| 46 | [Zoom 会后跟进](.agents/skills/zh-zoom-meeting-follow-ups/SKILL.md) | `$zh-zoom-meeting-follow-ups` | [Turn meetings into follow-ups](https://learn.chatgpt.com/use-cases/zoom-meeting-follow-ups) |
| 54 | [Slack 待办分流](.agents/skills/zh-slack-action-triage/SKILL.md) | `$zh-slack-action-triage` | [Prioritize Slack action items](https://learn.chatgpt.com/use-cases/slack-action-triage) |
| 64 | [从消息完成待办](.agents/skills/zh-complete-tasks-from-messages/SKILL.md) | `$zh-complete-tasks-from-messages` | [Complete tasks from messages](https://learn.chatgpt.com/use-cases/complete-tasks-from-messages) |
| 83 | [每周工作总结](.agents/skills/zh-weekly-work-summary/SKILL.md) | `$zh-weekly-work-summary` | [Write a weekly work summary](https://learn.chatgpt.com/use-cases/weekly-work-summary) |
| 86 | [团队需求收集与排期](.agents/skills/zh-collect-and-schedule-team-requests/SKILL.md) | `$zh-collect-and-schedule-team-requests` | [Manage creative requests from brief to delivery](https://learn.chatgpt.com/use-cases/collect-and-schedule-team-requests) |
| 94 | [委员会会议材料](.agents/skills/zh-prepare-committee-packet/SKILL.md) | `$zh-prepare-committee-packet` | [Prepare a committee packet](https://learn.chatgpt.com/use-cases/prepare-committee-packet) |
| 97 | [个人入职学习计划](.agents/skills/zh-build-personal-onboarding-plan/SKILL.md) | `$zh-build-personal-onboarding-plan` | [Build an onboarding portal](https://learn.chatgpt.com/use-cases/build-personal-onboarding-plan) |

## 财务与投资

| 编号 | 技能 | 调用 | 来源 |
|---|---|---|---|
| 19 | [现金流预测](.agents/skills/zh-cash-flow-forecast/SKILL.md) | `$zh-cash-flow-forecast` | [Forecast cash flow](https://learn.chatgpt.com/use-cases/cash-flow-forecast) |
| 20 | [现金流折现估值](.agents/skills/zh-dcf-model/SKILL.md) | `$zh-dcf-model` | [Model a DCF valuation](https://learn.chatgpt.com/use-cases/dcf-model) |
| 21 | [账单订阅与支出追踪](.agents/skills/zh-track-bills-subscriptions-and-spending/SKILL.md) | `$zh-track-bills-subscriptions-and-spending` | [Track bills, subscriptions, and spending](https://learn.chatgpt.com/use-cases/track-bills-subscriptions-and-spending) |
| 22 | [预算与实际差异](.agents/skills/zh-budget-vs-actuals-review/SKILL.md) | `$zh-budget-vs-actuals-review` | [Review budget vs. actuals](https://learn.chatgpt.com/use-cases/budget-vs-actuals-review) |
| 36 | [董事会财务报告包](.agents/skills/zh-cfo-board-reporting-pack/SKILL.md) | `$zh-cfo-board-reporting-pack` | [Prepare a leadership reporting pack](https://learn.chatgpt.com/use-cases/cfo-board-reporting-pack) |
| 40 | [多方案权衡模型](.agents/skills/zh-scenario-tradeoff-model/SKILL.md) | `$zh-scenario-tradeoff-model` | [Model strategic scenarios and tradeoffs](https://learn.chatgpt.com/use-cases/scenario-tradeoff-model) |
| 66 | [预测风险复核](.agents/skills/zh-forecast-risk-review/SKILL.md) | `$zh-forecast-risk-review` | [Review forecast risk](https://learn.chatgpt.com/use-cases/forecast-risk-review) |
| 81 | [财务模型整理](.agents/skills/zh-finance-model-cleanup/SKILL.md) | `$zh-finance-model-cleanup` | [Clean and review a financial model](https://learn.chatgpt.com/use-cases/finance-model-cleanup) |
| 88 | [财务差异桥接分析](.agents/skills/zh-variance-driver-bridge/SKILL.md) | `$zh-variance-driver-bridge` | [Build a variance driver bridge](https://learn.chatgpt.com/use-cases/variance-driver-bridge) |
| 93 | [滚动更新预测计划](.agents/skills/zh-refresh-forecast-and-plan/SKILL.md) | `$zh-refresh-forecast-and-plan` | [Refresh a forecast and plan](https://learn.chatgpt.com/use-cases/refresh-forecast-and-plan) |
| 109 | [填写费用报销单](.agents/skills/zh-fill-out-an-expense-report/SKILL.md) | `$zh-fill-out-an-expense-report` | [Fill out an expense report](https://learn.chatgpt.com/use-cases/fill-out-an-expense-report) |

## 数据与研究

| 编号 | 技能 | 调用 | 来源 |
|---|---|---|---|
| 3 | [自动更新数据看板](.agents/skills/zh-analyze-data-export/SKILL.md) | `$zh-analyze-data-export` | [Build a dashboard that stays up to date](https://learn.chatgpt.com/use-cases/analyze-data-export) |
| 7 | [清洗杂乱数据](.agents/skills/zh-clean-messy-data/SKILL.md) | `$zh-clean-messy-data` | [Clean and prepare messy data](https://learn.chatgpt.com/use-cases/clean-messy-data) |
| 10 | [数据集与分析报告](.agents/skills/zh-datasets-and-reports/SKILL.md) | `$zh-datasets-and-reports` | [Analyze datasets and ship reports](https://learn.chatgpt.com/use-cases/datasets-and-reports) |
| 45 | [监控指标看板](.agents/skills/zh-dashboard-builder-monitor/SKILL.md) | `$zh-dashboard-builder-monitor` | [Plan a dashboard and monitoring workflow](https://learn.chatgpt.com/use-cases/dashboard-builder-monitor) |
| 49 | [分析需求助手](.agents/skills/zh-analytics-request-agent/SKILL.md) | `$zh-analytics-request-agent` | [Scope an analytics request](https://learn.chatgpt.com/use-cases/analytics-request-agent) |
| 50 | [关键指标变化归因](.agents/skills/zh-kpi-root-cause-analysis/SKILL.md) | `$zh-kpi-root-cause-analysis` | [Analyze KPI root causes](https://learn.chatgpt.com/use-cases/kpi-root-cause-analysis) |
| 55 | [研究转决策备忘录](.agents/skills/zh-research-to-decision-memo/SKILL.md) | `$zh-research-to-decision-memo` | [Turn research into a decision memo](https://learn.chatgpt.com/use-cases/research-to-decision-memo) |
| 76 | [研究证据综合](.agents/skills/zh-synthesize-research-evidence/SKILL.md) | `$zh-synthesize-research-evidence` | [Synthesize research evidence](https://learn.chatgpt.com/use-cases/synthesize-research-evidence) |
| 84 | [业务影响评估](.agents/skills/zh-business-impact-readout/SKILL.md) | `$zh-business-impact-readout` | [Measure business impact](https://learn.chatgpt.com/use-cases/business-impact-readout) |

## 产品与经营

| 编号 | 技能 | 调用 | 来源 |
|---|---|---|---|
| 9 | [从资料起草产品需求](.agents/skills/zh-draft-prds-from-sources/SKILL.md) | `$zh-draft-prds-from-sources` | [Draft PRDs from internal context](https://learn.chatgpt.com/use-cases/draft-prds-from-sources) |
| 13 | [用户反馈归纳](.agents/skills/zh-feedback-synthesis/SKILL.md) | `$zh-feedback-synthesis` | [Analyze product feedback across tools](https://learn.chatgpt.com/use-cases/feedback-synthesis) |
| 38 | [月度经营复盘](.agents/skills/zh-monthly-business-review-narrative/SKILL.md) | `$zh-monthly-business-review-narrative` | [Prepare a business review](https://learn.chatgpt.com/use-cases/monthly-business-review-narrative) |
| 47 | [从用户故事设计界面](.agents/skills/zh-user-stories-to-ui-mocks/SKILL.md) | `$zh-user-stories-to-ui-mocks` | [Turn user stories into UI mocks](https://learn.chatgpt.com/use-cases/user-stories-to-ui-mocks) |
| 51 | [工作流程审计](.agents/skills/zh-audit-workflow/SKILL.md) | `$zh-audit-workflow` | [Audit a workflow](https://learn.chatgpt.com/use-cases/audit-workflow) |
| 58 | [战略项目进展评估](.agents/skills/zh-strategic-initiative-health-update/SKILL.md) | `$zh-strategic-initiative-health-update` | [Prepare an initiative health update](https://learn.chatgpt.com/use-cases/strategic-initiative-health-update) |
| 65 | [项目偏离计划诊断](.agents/skills/zh-initiative-off-track-brief/SKILL.md) | `$zh-initiative-off-track-brief` | [Write an initiative off-track brief](https://learn.chatgpt.com/use-cases/initiative-off-track-brief) |
| 91 | [联合规划预算和日程](.agents/skills/zh-plan-budget-and-schedule/SKILL.md) | `$zh-plan-budget-and-schedule` | [Plan a budget and schedule](https://learn.chatgpt.com/use-cases/plan-budget-and-schedule) |

## 销售与推广

| 编号 | 技能 | 调用 | 来源 |
|---|---|---|---|
| 59 | [产品发布推广材料](.agents/skills/zh-launch-campaign-kit/SKILL.md) | `$zh-launch-campaign-kit` | [Build a launch campaign kit](https://learn.chatgpt.com/use-cases/launch-campaign-kit) |
| 60 | [客户优先级排序](.agents/skills/zh-prioritize-accounts/SKILL.md) | `$zh-prioritize-accounts` | [Prioritize accounts](https://learn.chatgpt.com/use-cases/prioritize-accounts) |
| 79 | [活动上线执行手册](.agents/skills/zh-event-launch-playbooks/SKILL.md) | `$zh-event-launch-playbooks` | [Run event playbooks](https://learn.chatgpt.com/use-cases/event-launch-playbooks) |
| 96 | [重点客户经营计划](.agents/skills/zh-strategic-account-plan/SKILL.md) | `$zh-strategic-account-plan` | [Refresh a strategic account plan](https://learn.chatgpt.com/use-cases/strategic-account-plan) |
| 98 | [停滞商机诊断](.agents/skills/zh-stalled-deal-diagnosis/SKILL.md) | `$zh-stalled-deal-diagnosis` | [Diagnose a stalled deal](https://learn.chatgpt.com/use-cases/stalled-deal-diagnosis) |
| 106 | [营销活动效果比较](.agents/skills/zh-compare-campaign-performance/SKILL.md) | `$zh-compare-campaign-performance` | [See which campaigns bring in leads](https://learn.chatgpt.com/use-cases/compare-campaign-performance) |

## 应用与网站

| 编号 | 技能 | 调用 | 来源 |
|---|---|---|---|
| 6 | [内部应用搭建与部署](.agents/skills/zh-build-and-deploy-internal-apps/SKILL.md) | `$zh-build-and-deploy-internal-apps` | [Build and deploy internal apps](https://learn.chatgpt.com/use-cases/build-and-deploy-internal-apps) |
| 23 | [制作智能导游](.agents/skills/zh-build-an-ai-tour-guide/SKILL.md) | `$zh-build-an-ai-tour-guide` | [Build an AI tour guide](https://learn.chatgpt.com/use-cases/build-an-ai-tour-guide) |
| 35 | [前端视觉设计](.agents/skills/zh-frontend-designs/SKILL.md) | `$zh-frontend-designs` | [Build responsive front-end designs](https://learn.chatgpt.com/use-cases/frontend-designs) |
| 48 | [想法快速验证](.agents/skills/zh-idea-to-proof-of-concept/SKILL.md) | `$zh-idea-to-proof-of-concept` | [Get from idea to proof of concept](https://learn.chatgpt.com/use-cases/idea-to-proof-of-concept) |
| 53 | [应用与网站部署](.agents/skills/zh-deploy-app-or-website/SKILL.md) | `$zh-deploy-app-or-website` | [Deploy an app or website](https://learn.chatgpt.com/use-cases/deploy-app-or-website) |
| 62 | [界面操作验收测试](.agents/skills/zh-qa-your-app-with-computer-use/SKILL.md) | `$zh-qa-your-app-with-computer-use` | [QA your app with Computer Use](https://learn.chatgpt.com/use-cases/qa-your-app-with-computer-use) |
| 68 | [Figma 设计转代码](.agents/skills/zh-figma-designs-to-code/SKILL.md) | `$zh-figma-designs-to-code` | [Turn Figma designs into code](https://learn.chatgpt.com/use-cases/figma-designs-to-code) |
| 69 | [原创浏览器游戏](.agents/skills/zh-browser-games/SKILL.md) | `$zh-browser-games` | [Create browser-based games](https://learn.chatgpt.com/use-cases/browser-games) |
| 78 | [开发 ChatGPT 应用](.agents/skills/zh-chatgpt-apps/SKILL.md) | `$zh-chatgpt-apps` | [Bring your app to ChatGPT](https://learn.chatgpt.com/use-cases/chatgpt-apps) |

## 智能体与自动化

| 编号 | 技能 | 调用 | 来源 |
|---|---|---|---|
| 41 | [从 Slack 消息处理开发任务](.agents/skills/zh-slack-coding-tasks/SKILL.md) | `$zh-slack-coding-tasks` | [Kick off coding tasks from Slack](https://learn.chatgpt.com/use-cases/slack-coding-tasks) |
| 43 | [AI 应用效果评测](.agents/skills/zh-ai-app-evals/SKILL.md) | `$zh-ai-app-evals` | [Add evals to your AI application](https://learn.chatgpt.com/use-cases/ai-app-evals) |
| 70 | [将流程封装成 Codex 技能](.agents/skills/zh-reusable-codex-skills/SKILL.md) | `$zh-reusable-codex-skills` | [Save workflows as skills](https://learn.chatgpt.com/use-cases/reusable-codex-skills) |
| 71 | [复杂问题迭代求解](.agents/skills/zh-iterate-on-difficult-problems/SKILL.md) | `$zh-iterate-on-difficult-problems` | [Iterate on difficult problems](https://learn.chatgpt.com/use-cases/iterate-on-difficult-problems) |
| 72 | [可验证的运维操作](.agents/skills/zh-verified-operations-workflows/SKILL.md) | `$zh-verified-operations-workflows` | [Run verified operations](https://learn.chatgpt.com/use-cases/verified-operations-workflows) |
| 74 | [面向智能体的命令行工具](.agents/skills/zh-agent-friendly-clis/SKILL.md) | `$zh-agent-friendly-clis` | [Create a CLI Codex can use](https://learn.chatgpt.com/use-cases/agent-friendly-clis) |

## 代码维护与发布

| 编号 | 技能 | 调用 | 来源 |
|---|---|---|---|
| 8 | [缺陷自动分流](.agents/skills/zh-automation-bug-triage/SKILL.md) | `$zh-automation-bug-triage` | [Automate bug triage](https://learn.chatgpt.com/use-cases/automation-bug-triage) |
| 25 | [Codex 桌面端变更审阅](.agents/skills/zh-review-code-changes-in-codex-desktop/SKILL.md) | `$zh-review-code-changes-in-codex-desktop` | [Review code changes in Codex Desktop](https://learn.chatgpt.com/use-cases/review-code-changes-in-codex-desktop) |
| 30 | [GitHub 拉取请求审查](.agents/skills/zh-github-code-reviews/SKILL.md) | `$zh-github-code-reviews` | [Review GitHub pull requests](https://learn.chatgpt.com/use-cases/github-code-reviews) |
| 34 | [快速读懂代码库](.agents/skills/zh-codebase-onboarding/SKILL.md) | `$zh-codebase-onboarding` | [Understand large codebases](https://learn.chatgpt.com/use-cases/codebase-onboarding) |
| 61 | [API 集成迁移](.agents/skills/zh-api-integration-migrations/SKILL.md) | `$zh-api-integration-migrations` | [Upgrade your API integration](https://learn.chatgpt.com/use-cases/api-integration-migrations) |
| 95 | [更新项目文档](.agents/skills/zh-update-documentation/SKILL.md) | `$zh-update-documentation` | [Keep documentation up-to-date](https://learn.chatgpt.com/use-cases/update-documentation) |
| 107 | [线上事故修复与回归](.agents/skills/zh-incident-to-tested-fix/SKILL.md) | `$zh-incident-to-tested-fix` | [Investigate an incident and test a fix](https://learn.chatgpt.com/use-cases/incident-to-tested-fix) |
| 108 | [自定义 GitHub Actions 评审流程](.agents/skills/zh-create-custom-review-workflows-with-github-actions/SKILL.md) | `$zh-create-custom-review-workflows-with-github-actions` | [Create custom review workflows with GitHub Actions](https://learn.chatgpt.com/use-cases/create-custom-review-workflows-with-github-actions) |
| 110 | [从工单到已测试的拉取请求](.agents/skills/zh-issue-to-tested-pr/SKILL.md) | `$zh-issue-to-tested-pr` | [Turn an issue into a tested pull request](https://learn.chatgpt.com/use-cases/issue-to-tested-pr) |
| 112 | [代码重构](.agents/skills/zh-refactor-your-codebase/SKILL.md) | `$zh-refactor-your-codebase` | [Refactor your codebase](https://learn.chatgpt.com/use-cases/refactor-your-codebase) |
| 118 | [代码迁移](.agents/skills/zh-code-migrations/SKILL.md) | `$zh-code-migrations` | [Run code migrations](https://learn.chatgpt.com/use-cases/code-migrations) |
| 121 | [校验模块迁移](.agents/skills/zh-migrate-a-validation-module/SKILL.md) | `$zh-migrate-a-validation-module` | [Migrate a validation module](https://learn.chatgpt.com/use-cases/migrate-a-validation-module) |

## 移动与桌面开发

| 编号 | 技能 | 调用 | 来源 |
|---|---|---|---|
| 33 | [macOS 三栏界面](.agents/skills/zh-macos-sidebar-detail-inspector/SKILL.md) | `$zh-macos-sidebar-detail-inspector` | [Build a Mac app shell](https://learn.chatgpt.com/use-cases/macos-sidebar-detail-inspector) |
| 63 | [React Native 与 Expo 应用](.agents/skills/zh-react-native-expo-apps/SKILL.md) | `$zh-react-native-expo-apps` | [Build React Native apps with Expo](https://learn.chatgpt.com/use-cases/react-native-expo-apps) |
| 111 | [原生 iOS 应用开发](.agents/skills/zh-native-ios-apps/SKILL.md) | `$zh-native-ios-apps` | [Build for iOS](https://learn.chatgpt.com/use-cases/native-ios-apps) |
| 113 | [iOS 模拟器排错](.agents/skills/zh-ios-simulator-bug-debugging/SKILL.md) | `$zh-ios-simulator-bug-debugging` | [Debug in iOS simulator](https://learn.chatgpt.com/use-cases/ios-simulator-bug-debugging) |
| 114 | [iOS Liquid Glass 界面](.agents/skills/zh-ios-liquid-glass/SKILL.md) | `$zh-ios-liquid-glass` | [Adopt liquid glass](https://learn.chatgpt.com/use-cases/ios-liquid-glass) |
| 115 | [原生 macOS 应用开发](.agents/skills/zh-native-macos-apps/SKILL.md) | `$zh-native-macos-apps` | [Build for macOS](https://learn.chatgpt.com/use-cases/native-macos-apps) |
| 116 | [iOS App Intents 集成](.agents/skills/zh-ios-app-intents/SKILL.md) | `$zh-ios-app-intents` | [Add iOS app intents](https://learn.chatgpt.com/use-cases/ios-app-intents) |
| 117 | [macOS 遥测与日志](.agents/skills/zh-macos-telemetry-logs/SKILL.md) | `$zh-macos-telemetry-logs` | [Add Mac telemetry](https://learn.chatgpt.com/use-cases/macos-telemetry-logs) |
| 119 | [SwiftUI 视图重构](.agents/skills/zh-ios-swiftui-view-refactor/SKILL.md) | `$zh-ios-swiftui-view-refactor` | [Refactor SwiftUI screens](https://learn.chatgpt.com/use-cases/ios-swiftui-view-refactor) |

## 防御与合规

| 编号 | 技能 | 调用 | 来源 |
|---|---|---|---|
| 15 | [代码安全报告复核](.agents/skills/zh-find-vulnerabilities-in-your-code/SKILL.md) | `$zh-find-vulnerabilities-in-your-code` | [Run your first security scan](https://learn.chatgpt.com/use-cases/find-vulnerabilities-in-your-code) |
| 18 | [Daybreak Blue 权限准备](.agents/skills/zh-getting-started-with-daybreak-blue/SKILL.md) | `$zh-getting-started-with-daybreak-blue` | [Getting Started with Daybreak Blue](https://learn.chatgpt.com/use-cases/getting-started-with-daybreak-blue) |
| 24 | [修复安全报告已知问题](.agents/skills/zh-fix-a-finding-from-your-security-scan/SKILL.md) | `$zh-fix-a-finding-from-your-security-scan` | [Fix a finding from your security scan](https://learn.chatgpt.com/use-cases/fix-a-finding-from-your-security-scan) |
| 26 | [建立安全审查背景资料](.agents/skills/zh-set-up-security-context/SKILL.md) | `$zh-set-up-security-context` | [Set up security context](https://learn.chatgpt.com/use-cases/set-up-security-context) |
| 27 | [GitHub 云端安全审查配置](.agents/skills/zh-automate-security-reviews-in-github-cloud/SKILL.md) | `$zh-automate-security-reviews-in-github-cloud` | [Automate security reviews in GitHub Cloud](https://learn.chatgpt.com/use-cases/automate-security-reviews-in-github-cloud) |
| 28 | [持续集成供应链风险管理](.agents/skills/zh-manage-supply-chain-risk-in-cicd/SKILL.md) | `$zh-manage-supply-chain-risk-in-cicd` | [Manage supply chain risk in the CI/CD](https://learn.chatgpt.com/use-cases/manage-supply-chain-risk-in-cicd) |
| 44 | [深度安全审查报告整理](.agents/skills/zh-deep-security-scan/SKILL.md) | `$zh-deep-security-scan` | [Run a deep security scan](https://learn.chatgpt.com/use-cases/deep-security-scan) |
| 52 | [代码变更安全复核](.agents/skills/zh-scan-code-changes-for-security/SKILL.md) | `$zh-scan-code-changes-for-security` | [Scan code changes for security](https://learn.chatgpt.com/use-cases/scan-code-changes-for-security) |
| 56 | [已知安全问题积压处理](.agents/skills/zh-remediate-vulnerability-backlog/SKILL.md) | `$zh-remediate-vulnerability-backlog` | [Remediate a vulnerability backlog](https://learn.chatgpt.com/use-cases/remediate-vulnerability-backlog) |
| 57 | [依赖事件影响核查](.agents/skills/zh-dependency-incident-audits/SKILL.md) | `$zh-dependency-incident-audits` | [Audit dependency incidents](https://learn.chatgpt.com/use-cases/dependency-incident-audits) |
| 73 | [多仓库安全报告汇总](.agents/skills/zh-scan-multiple-repositories/SKILL.md) | `$zh-scan-multiple-repositories` | [Scan multiple repositories](https://learn.chatgpt.com/use-cases/scan-multiple-repositories) |
| 103 | [持续集成防御检查](.agents/skills/zh-automate-security-scans-in-ci/SKILL.md) | `$zh-automate-security-scans-in-ci` | [Automate security scans in CI](https://learn.chatgpt.com/use-cases/automate-security-scans-in-ci) |
| 120 | [命令行安全报告复核](.agents/skills/zh-run-security-reviews-from-the-cli/SKILL.md) | `$zh-run-security-reviews-from-the-cli` | [Run security reviews from the CLI](https://learn.chatgpt.com/use-cases/run-security-reviews-from-the-cli) |

## 生命科学资料整理

| 编号 | 技能 | 调用 | 来源 |
|---|---|---|---|
| 11 | [蛋白折叠模型文献整理](.agents/skills/zh-discover-protein-folding-architectures/SKILL.md) | `$zh-discover-protein-folding-architectures` | [Discover protein folding models](https://learn.chatgpt.com/use-cases/discover-protein-folding-architectures) |
| 14 | [药物靶点研究证据归档](.agents/skills/zh-target-prioritization/SKILL.md) | `$zh-target-prioritization` | [Prioritize drug targets](https://learn.chatgpt.com/use-cases/target-prioritization) |
| 16 | [单细胞 RNA 计数后质控报告解读](.agents/skills/zh-scrna-seq-post-count-qc/SKILL.md) | `$zh-scrna-seq-post-count-qc` | [Annotate scRNA-seq data](https://learn.chatgpt.com/use-cases/scrna-seq-post-count-qc) |
| 17 | [批量 RNA 测序质控报告解读](.agents/skills/zh-bulk-rna-seq-fastq-qc/SKILL.md) | `$zh-bulk-rna-seq-fastq-qc` | [Validate bulk RNA-seq inputs](https://learn.chatgpt.com/use-cases/bulk-rna-seq-fastq-qc) |

## 教学与个人成长

| 编号 | 技能 | 调用 | 来源 |
|---|---|---|---|
| 37 | [学习新概念](.agents/skills/zh-learn-a-new-concept/SKILL.md) | `$zh-learn-a-new-concept` | [Learn a new concept](https://learn.chatgpt.com/use-cases/learn-a-new-concept) |
| 67 | [学生社团项目管理](.agents/skills/zh-run-student-club-project/SKILL.md) | `$zh-run-student-club-project` | [Run a student club project](https://learn.chatgpt.com/use-cases/run-student-club-project) |
| 75 | [互动教学资源](.agents/skills/zh-build-interactive-lesson-resource/SKILL.md) | `$zh-build-interactive-lesson-resource` | [Build an interactive lesson resource](https://learn.chatgpt.com/use-cases/build-interactive-lesson-resource) |
| 77 | [更新课程材料](.agents/skills/zh-refresh-course-materials/SKILL.md) | `$zh-refresh-course-materials` | [Refresh course materials](https://learn.chatgpt.com/use-cases/refresh-course-materials) |
| 80 | [制作教学课件](.agents/skills/zh-create-lesson-deck/SKILL.md) | `$zh-create-lesson-deck` | [Create a lesson deck](https://learn.chatgpt.com/use-cases/create-lesson-deck) |
| 82 | [求职申请追踪](.agents/skills/zh-track-job-applications/SKILL.md) | `$zh-track-job-applications` | [Track job applications](https://learn.chatgpt.com/use-cases/track-job-applications) |
| 85 | [学期工作区整理](.agents/skills/zh-organize-semester-workspace/SKILL.md) | `$zh-organize-semester-workspace` | [Organize a semester workspace](https://learn.chatgpt.com/use-cases/organize-semester-workspace) |
| 87 | [从资料设计教学单元](.agents/skills/zh-build-unit-plan-from-sources/SKILL.md) | `$zh-build-unit-plan-from-sources` | [Build a unit plan from source files](https://learn.chatgpt.com/use-cases/build-unit-plan-from-sources) |
| 89 | [课堂材料包](.agents/skills/zh-create-classroom-materials-pack/SKILL.md) | `$zh-create-classroom-materials-pack` | [Create a classroom materials pack](https://learn.chatgpt.com/use-cases/create-classroom-materials-pack) |
| 90 | [课时与单元文件归档](.agents/skills/zh-organize-lesson-unit-folder/SKILL.md) | `$zh-organize-lesson-unit-folder` | [Organize a lesson or unit folder](https://learn.chatgpt.com/use-cases/organize-lesson-unit-folder) |
| 92 | [评估标准校准](.agents/skills/zh-calibrate-assessments/SKILL.md) | `$zh-calibrate-assessments` | [Calibrate assessments](https://learn.chatgpt.com/use-cases/calibrate-assessments) |
| 99 | [课程参与度追踪](.agents/skills/zh-track-course-engagement/SKILL.md) | `$zh-track-course-engagement` | [Track course engagement](https://learn.chatgpt.com/use-cases/track-course-engagement) |
| 100 | [考试复习系统](.agents/skills/zh-build-exam-study-system/SKILL.md) | `$zh-build-exam-study-system` | [Build an exam study system](https://learn.chatgpt.com/use-cases/build-exam-study-system) |
| 101 | [平行课程一致性检查](.agents/skills/zh-audit-course-section-consistency/SKILL.md) | `$zh-audit-course-section-consistency` | [Audit course section consistency](https://learn.chatgpt.com/use-cases/audit-course-section-consistency) |
| 102 | [修订整套教案](.agents/skills/zh-revise-lesson-package/SKILL.md) | `$zh-revise-lesson-package` | [Revise a lesson package](https://learn.chatgpt.com/use-cases/revise-lesson-package) |
| 104 | [制作学生网站](.agents/skills/zh-build-student-website/SKILL.md) | `$zh-build-student-website` | [Build a student website](https://learn.chatgpt.com/use-cases/build-student-website) |
| 105 | [工作坊练习网站](.agents/skills/zh-build-workshop-practice-site/SKILL.md) | `$zh-build-workshop-practice-site` | [Build a hackathon site](https://learn.chatgpt.com/use-cases/build-workshop-practice-site) |

## 表格处理

| 编号 | 技能 | 调用 | 来源 |
|---|---|---|---|
| 32 | [合并多张表格](.agents/skills/zh-consolidate-spreadsheets/SKILL.md) | `$zh-consolidate-spreadsheets` | [Consolidate spreadsheets](https://learn.chatgpt.com/use-cases/consolidate-spreadsheets) |

## 个人扩展 · 3D 产品设计（共 122 项，含原 121 项）

| 编号 | 技能 | 调用 | 来源 |
|---|---|---|---|
| 122 | [3D 产品设计](.agents/skills/zh-3d-product-design/SKILL.md) | `$zh-3d-product-design` | 个人扩展 |

安装 cadquery 和 trimesh 后运行 `python .agents/skills/zh-3d-product-design/scripts/smoke.py ./case-test`，输出目录须不存在。

## 个人扩展 · 3D 游戏场景与物理仿真

- [3D 游戏场景与物理仿真](.agents/skills/game-scene-physics-zh/SKILL.md) — `$game-scene-physics-zh`；15 项开源候选组件、工程车沙盒分阶段实施、画质及浏览器验收，与现有游戏技能和 OpenGame/SceneAnything 协同。
- [组件目录](.agents/skills/game-scene-physics-zh/references/tools.md)；可使用现有中文技能同步脚本按需更新，运行时依赖仅在当前游戏项目选择安装。

## 个人扩展 · 免费读取公开网页

- [本地网页读取](.agents/skills/zh-public-web-local/SKILL.md) 支持按需匹配公开网址的解读、翻译和核实任务。例如“帮我核实这个网页里的公告”。也可指定 `$zh-public-web-local`。本技能不调用 Firecrawl 或收费接口，不改变其他插件。
- 已启用 [macOS 同步器](scripts/codex_skills_zh_sync.py) 的设备在下次成功同步时收到技能。同步时检查元数据、依赖、脚本语法和文件完整性。每次抓取前自动离线测试，通过后才会请求页面。仅需 Python 3.10+ 标准库。动态网页可按需使用现有获准的隔离浏览器。
- 同步器仅在缺少配置时创建 `~/.config/codex-skills-zh/zh-public-web-local.json`。其中 `enabled` 控制本技能，`allow_browser` 控制浏览器备用路径，`max_chars` 控制最多输出的正文字符数（1 到 50000）。停用可将 `enabled` 改为 `false`，保留其余配置。同步不会自动删除旧技能。
- 可在 `~/Library/Application Support/CodexSkillsZH/status.json` 查找 `zh-public-web-local`。若显示本地冲突，同步器保留已有副本。若没有同步服务或未联网，GitHub 更新本身不能启动本机服务。
