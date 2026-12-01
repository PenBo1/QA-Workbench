# Agent routing and handoff

Start from what the tester wants to receive. Prefer a single skill when it can finish the request. A handoff passes facts, pending decisions and evidence already gathered. For a new UI stack, ask the tester to choose among reasoned options. For an approved stack, continue directly.

| User intent | Owner | Output and stopping point |
| --- | --- | --- |
| Understand a requirement or plan coverage | [Plan testing](../../qa-plan-testing/SKILL.md) | Acceptance rules, risks and open decisions |
| Write or review manual cases, Excel or XMind | [Case design](../../qa-generate-test-cases/SKILL.md) | Executable cases or review findings in the selected format |
| Choose a framework or resolve competing stacks | [Select automation](../SKILL.md) | Candidate trade-offs and tester selection, or a comparison if requested |
| Design deterministic accounts, clocks and dependency responses | [Test data](../../qa-prepare-test-data/SKILL.md) | Fixture definitions, setup verification and reset |
| Test a Python rule, fixture or pytest collection | [Pytest](../../qa-pytest/SKILL.md) | Test code or a selected run with node IDs |
| Configure Allure for pytest or render existing Allure results | [Allure reporting](../../qa-allure-report/SKILL.md) | Adapter setup, run artifacts or verified HTML report |
| Test an interaction in a real browser | [UI automation](../../qa-ui-automation/SKILL.md) | User-visible assertions, browser target and evidence |
| Test an API response or persisted side effect | [API automation](../../qa-api-automation/SKILL.md) | Contract verdict and durable read-back where applicable |
| Test latency, throughput or endurance | [Performance](../../qa-performance/SKILL.md) | Workload, criteria and scoped results if run |
| Select accessibility, migration, recovery or other specialty coverage | [Specialist testing](../../qa-specialist-testing/SKILL.md) | Prioritized risk-specific charters and acceptance evidence |
| Execute selected cases, retest a fix or coordinate regression | [Execution](../../qa-execute-tests/SKILL.md) | Attempt ledger, candidate, result and residual scope |
| Explain an existing failure or flaky outcome | [Failure diagnosis](../../qa-diagnose-failure/SKILL.md) | First divergence, evidence, hypotheses and next experiment |
| Draft a reportable defect, triage or close it | [Defect reporting](../../qa-file-defect/SKILL.md) | Reproducible ticket, independent severity and priority, evidence and disposition |
| Summarize execution or assess a release | [Reporting](../../qa-report-test-results/SKILL.md) | Reconciled metrics, gaps and contextual recommendation |

When a request combines tasks, keep one primary owner. For “use our Python Playwright suite to verify checkout,” UI owns the customer observation; pytest supplies fixture mechanics if needed. For “review this red CI run,” diagnosis owns the first response; execution resumes when there is a candidate or a discriminating experiment. For “draft the steps only,” finish with a design.

**Handoff example.** Case C-17, admin editing a disposable sandbox order, Python suite selected in the conversation, acknowledged write versus terminal event still unresolved. Pass those facts to API automation. The next skill asks only for the event that establishes completion.
