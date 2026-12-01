# QA Workbench

[English](README.md) · **简体中文**

QA Workbench 提供 14 个技能，覆盖需求澄清、用例设计、测试执行和结果记录。按需要交付的结果选择技能，使用指定的语言和格式。技能指令、内置示例和插件界面使用英文。

| 任务 | 技能 |
| --- | --- |
| 为新项目比较自动化框架，或在多套测试框架中做选择 | [选择自动化框架](skills/qa-select-automation/SKILL.md) |
| 编写可复现的缺陷报告，评估严重度和优先级，准备关闭缺陷 | [缺陷报告](skills/qa-file-defect/SKILL.md) |
| 调查失败或时好时坏的测试 | [诊断测试失败](skills/qa-diagnose-failure/SKILL.md) |
| 澄清需求，规划测试覆盖 | [测试规划](skills/qa-plan-testing/SKILL.md) |
| 编写、修改或评审可执行的测试用例 | [生成测试用例](skills/qa-generate-test-cases/SKILL.md) |
| 准备可复现的测试数据、时钟或模拟依赖 | [准备测试数据](skills/qa-prepare-test-data/SKILL.md) |
| 编写、运行或排查 Python pytest 测试 | [pytest](skills/qa-pytest/SKILL.md) |
| 为 pytest 接入 Allure，或将已有 Allure 结果生成 HTML 报告 | [Allure 报告](skills/qa-allure-report/SKILL.md) |
| 使用真实浏览器验证用户操作流程 | [UI 自动化](skills/qa-ui-automation/SKILL.md) |
| 验证 API 契约、写入和回读结果 | [接口自动化](skills/qa-api-automation/SKILL.md) |
| 设计负载模型、验收阈值和执行范围 | [性能测试](skills/qa-performance/SKILL.md) |
| 覆盖无障碍、数据迁移等专项变更风险 | [专项测试](skills/qa-specialist-testing/SKILL.md) |
| 组织测试执行、自动化或复测 | [执行测试](skills/qa-execute-tests/SKILL.md) |
| 汇总执行证据或评估发布准备情况 | [测试报告](skills/qa-report-test-results/SKILL.md) |

## 开始使用

可以提供需求、已有用例、接口契约、失败日志，或直接说明要执行的测试。写明想要的交付物，以及已知的测试环境或团队使用的框架。Agent 会按交付物进入对应技能。[技能选择指南](skills/qa-select-automation/references/routing.md)

新项目需要选择 UI 测试框架时，Agent 会比较可行方案、说明适用条件，并等待测试人员选择。遇到会改变测试结论的信息缺口，Agent 会追问，并先完成已确认的部分。[UI 测试辅导与排查](skills/qa-ui-automation/references/tester-assistance.md) · [需求追问指南](skills/qa-select-automation/references/interview.md)

## 平台接入

使用源码或解压发行包，即可获取可移植技能、各平台的插件清单和项目级安装脚本。[WorkBuddy、TRAE、Kiro、Qoder、GitHub Copilot、Codex、Claude Code、Gemini CLI、Cursor 和 OpenCode 的接入指南](docs/platforms.md)

在解压后的插件根目录预览项目级安装。下面以 TRAE 为例。

```sh
python3 scripts/install_project_skills.py --platform trae --project /absolute/path/to/project
```

确认预览后加上 `--apply` 执行安装。由脚本管理且未手动修改的旧版本可用 `--update --apply` 升级。必要时重新打开项目或新建对话以加载技能。若宿主已经启用原生插件，使用现有安装即可。执行测试需要相应的环境、权限和运行工具。XMind 文件通过 Xmind 官方集成制作。

[Agent 入口](AGENTS.md) · [平台字段与官方资料](docs/platforms.md#display-and-instruction-field-reference) · [技能审查记录](docs/skill-audit.md) · [验证指南](evals/README.md)

新建 Python 自动化工程时可使用 [pytest 工程模板](skills/qa-pytest/assets/pytest-project/README.md)。默认运行单元、HTTP 接口和客户端与服务的集成测试；可选配置覆盖 PC Web、移动 Web、Android、iOS、Windows 和 macOS 原生应用。

pytest 模板可选接入 Allure，生成包含用例标签、步骤和附件的 HTML 报告。已有项目接入、本地生成和 CI 留存可参考 [Allure 技能](skills/qa-allure-report/SKILL.md)。

## 请求示例

- 「评审这条需求。请给一个最小示例，帮我确认两种理解中哪一种符合验收规则。」
- 「按指定模板制作 XMind 测试用例，保留准确的输入值及每个操作对应的可观察结果。」
- 「将已确认的用例转成 pytest，先将到期规则待确认的场景留在用例清单中。」
- 「用 Allure 跑结算冒烟用例，给我 HTML 报告和失败步骤。」
- 「根据这些 JUnit 结果汇总实际执行范围和首次失败。」

[XMind 用例规范](skills/qa-generate-test-cases/references/xmind-case-writing.md) · [可编辑的 XMind 模板](skills/qa-generate-test-cases/assets/case-template.xmind) · [四层登录用例示例](skills/qa-generate-test-cases/assets/sign-in-design.xmind) · [缺陷字段与分级](skills/qa-file-defect/references/triage.md) · [XMind 制作与原生标记](skills/qa-generate-test-cases/references/xmind-export.md) · [Excel、Markdown 和 YAML 转换](skills/qa-generate-test-cases/references/exchange.md) · [行为验证](evals/README.md)

## 许可证

本项目采用 MIT 许可证。引用的第三方工具和资料各自适用其原有许可证。[MIT 许可证](LICENSE)
