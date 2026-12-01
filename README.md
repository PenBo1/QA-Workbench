# QA Workbench

Fourteen skills for turning a requirement into decisions, executable cases and evidence. Start at the requested deliverable. Preserve the user's selected format and language. The skill instructions, bundled examples and plugin interface are written in English.

The source checkout also includes a Simplified Chinese guide in `README.zh-CN.md`.

| Task | Skill |
| --- | --- |
| Choose a greenfield tool stack or resolve competing suites | [Select automation](skills/qa-select-automation/SKILL.md) |
| Draft a reproducible defect, propose severity/priority and prepare closure | [Defect reporting](skills/qa-file-defect/SKILL.md) |
| Investigate an existing failure or flaky retry | [Diagnose failure](skills/qa-diagnose-failure/SKILL.md) |
| Clarify a requirement or plan coverage | [Plan testing](skills/qa-plan-testing/SKILL.md) |
| Design, revise or review executable cases | [Generate test cases](skills/qa-generate-test-cases/SKILL.md) |
| Make data, clocks or dependencies reproducible | [Prepare test data](skills/qa-prepare-test-data/SKILL.md) |
| Author, run or diagnose Python pytest tests | [Pytest](skills/qa-pytest/SKILL.md) |
| Add Allure to pytest or render existing Allure results as HTML | [Allure reporting](skills/qa-allure-report/SKILL.md) |
| Implement real-browser journey checks | [UI automation](skills/qa-ui-automation/SKILL.md) |
| Verify API contracts, writes and read-back | [API automation](skills/qa-api-automation/SKILL.md) |
| Design workload models, thresholds and bounded runs | [Performance testing](skills/qa-performance/SKILL.md) |
| Expand coverage across accessibility, migration and other change risks | [Specialist testing](skills/qa-specialist-testing/SKILL.md) |
| Coordinate execution, automation or retesting | [Execute tests](skills/qa-execute-tests/SKILL.md) |
| Report run evidence or release readiness | [Report results](skills/qa-report-test-results/SKILL.md) |

## Start here

An agent should select the requested deliverable from the [routing table](skills/qa-select-automation/references/routing.md) and open the owning skill. For guided browser onboarding and troubleshooting, see the [tester assistance playbook](skills/qa-ui-automation/references/tester-assistance.md). A tester can start with a story, existing cases, a contract, a failing trace or a requested run. Include the desired output and any known environment or team runner. For a new UI project, the agent compares viable options with reasons and waits for the tester's choice. The [interview guide](skills/qa-select-automation/references/interview.md) explains how to handle partial answers and avoid repeat questions.

## Agent integration

Use a source checkout or extract the release archive to get the portable skills, native manifests and project-scope installer. The [platform guide](docs/platforms.md) covers WorkBuddy, TRAE, Kiro, Qoder, GitHub Copilot, Codex, Claude Code, Gemini CLI, Cursor and OpenCode.

Preview a project-scope installation from the extracted plugin root:

```sh
python3 scripts/install_project_skills.py --platform trae --project /absolute/path/to/project
```

Add `--apply` to install the preview. A managed, unedited older copy can be upgraded with `--update --apply`. Reopening the host's project or starting a new chat may be needed for discovery. Reuse an already active native installation or choose a project installation to avoid duplicate skills. Test execution needs the corresponding target, permissions, runtime and runner. XMind writing uses an official integration.

[Agent entry point](AGENTS.md) · [Host fields and official references](docs/platforms.md#display-and-instruction-field-reference) · [Per-skill audit](docs/skill-audit.md) · [Verification](evals/README.md)

For a new Python QA repository, use the [pytest engineering project template](skills/qa-pytest/assets/pytest-project/README.md). Its default run covers unit, API and client/service integration. Optional profiles cover desktop and mobile web plus Android, iOS, Windows and macOS applications.

Enable the optional Allure integration for HTML reports with case labels, steps and attachments. Use the [Allure skill](skills/qa-allure-report/SKILL.md) to adapt it to an existing suite, generate a local report or retain report artifacts in CI.

## Examples

- “Review the requirement. Ask for the smallest example that distinguishes the two possible acceptance rules.”
- “Use the specified template to produce an executable XMind map. Show exact inputs and pair each action with an observable outcome.”
- “Convert the confirmed cases to pytest. Keep the pending expiry rule out of the judged run.”
- “Run the checkout smoke tests with Allure, then show me the HTML report and any failed steps.”
- “Report the executed scope and first failure from these JUnit results.”

[XMind writing standard and source notes](skills/qa-generate-test-cases/references/xmind-case-writing.md) · [Editable compact XMind template](skills/qa-generate-test-cases/assets/case-template.xmind) · [Four-level sign-in design](skills/qa-generate-test-cases/assets/sign-in-design.xmind) · [Defect fields and triage](skills/qa-file-defect/references/triage.md) · [Native XMind authoring](skills/qa-generate-test-cases/references/xmind-export.md) · [Excel, Markdown and YAML exchange](skills/qa-generate-test-cases/references/exchange.md) · [Behavioral evaluations](evals/README.md)

## License

This release is distributed under the [MIT License](LICENSE). Referenced third-party tools and materials retain their own licenses.
