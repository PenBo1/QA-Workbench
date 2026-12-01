# Research notes and reusable testing prompts

These are original QA Workbench instructions distilled from publicly documented workflows. The cited skills and plugins are references; none are runtime dependencies of the core pytest skill.

| Primary source | Practice retained | How to use it here |
| --- | --- | --- |
| [Microsoft Playwright test agents](https://playwright.dev/docs/test-agents) | Separate planning, generation and repair | Carry a case ID and approved expected result into code. A repaired locator or fixture must still prove that result. |
| [Anthropic webapp-testing skill](https://github.com/anthropics/skills/blob/main/skills/webapp-testing/SKILL.md) | Inspect the actual interface before selecting browser actions | For UI tests, locate the observable control or event before writing an assertion. Pick a project-specific readiness signal. |
| [Superpowers test-driven-development](https://github.com/obra/superpowers/blob/main/skills/test-driven-development/SKILL.md) | Observe the failure before trusting a regression check | With an available faulty baseline, distinguish a meaningful assertion failure from one caused by broken setup. |
| [Superpowers verification-before-completion](https://github.com/obra/superpowers/blob/main/skills/verification-before-completion/SKILL.md) | Ground completion in fresh verification output | Report the command, selected scope and status. A prior green build is historical evidence. |
| [pytest fixture and parametrization guidance](https://docs.pytest.org/en/stable/how-to/parametrize.html) | Independently address and report rows | Keep stable case IDs and independent expected constants in each parameter row. |

For a new hypothesis, ask “Which input would make this faulty behavior and the documented behavior return different values?” For a flaky test, ask “What change in order, clock, fixture or dependency would explain the first failure, and how can one rerun isolate it?” For a report, ask “What did this run actually exercise and what evidence is still absent?”
