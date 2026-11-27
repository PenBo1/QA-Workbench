# QA Workbench

QA Workbench 4.2.0 provides five English skills for product testing. Start with the skill that delivers what you need. For a small change, a single record can hold the rules, cases, and open questions. For a release, connect planning, cases, fixtures, execution evidence, and the report with stable IDs.

| I need to… | Skill |
| --- | --- |
| Understand a requirement, resolve testable rules, or plan coverage | [QA · Plan Testing](skills/qa-plan-testing/SKILL.md) |
| Design or review cases, including boundaries, and export them | [QA · Generate Test Cases](skills/qa-generate-test-cases/SKILL.md) |
| Prepare synthetic data, fixtures, or dependency mocks | [QA · Prepare Test Data and Mocks](skills/qa-prepare-test-data/SKILL.md) |
| Implement automated checks, run tests, or verify a fix | [QA · Execute and Retest](skills/qa-execute-tests/SKILL.md) |
| Summarize progress, test completion, or release readiness | [QA · Write Test Reports](skills/qa-report-test-results/SKILL.md) |

## Case exports

QA Workbench confirms the format when none has been chosen and offers a local `.xmind` as the default. You can also request Excel, Markdown, YAML, or an in-chat inventory. If the Xmind integration is unavailable or its file cannot be verified, the bundled Python exporter generates the `.xmind` offline. Request a cloud map to use a separately configured Xmind MCP. [Xmind export guide](skills/qa-generate-test-cases/references/xmind-export.md) · [Case exchange guide](skills/qa-generate-test-cases/references/exchange.md)

## References

- [QA lifecycle and gates](skills/qa-plan-testing/references/lifecycle.md)
- [QA templates](skills/qa-plan-testing/references/templates.md)
- [Test design methods and worked attachment example](skills/qa-generate-test-cases/references/test-design.md)
- [Worked example from acceptance rules to a test report](skills/qa-plan-testing/references/quantity/README.md)

## Upgrade from 3.x

The existing planning, case generation, data, execution, and reporting skill IDs remain the entry points. Use planning for former intake, requirements analysis, and coordination requests. Use case generation for former boundary and review requests, and execution for former automation requests. Version 4.0 removes the Xmind styling skill and the plugin's Xmind MCP registration.
