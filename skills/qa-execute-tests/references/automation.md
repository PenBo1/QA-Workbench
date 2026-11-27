# Automation practices

## Match the size of the test to the evidence needed

| Situation | Design choice |
| --- | --- |
| Stable domain rule or boundary | Parameterized unit/component test with an independently named input and oracle |
| Request/response or data mapping | Contract and focused integration test. Verify the relevant response and persistence or event evidence |
| Critical cross-boundary journey | A small number of end-to-end checks in approved representative environments |
| Fragile UI timing or delayed output | Synchronize on the relevant observable condition or event within the approved bound |
| Requirement still unresolved | Link the question and wait before writing an adjudicating assertion for the affected scope |

Use the existing runner, fixtures, conventions and CI behavior. Map rule, case and parameter to a test identifier and assert the business outcome, not the implementation's accidental shape. Use source-based observations for expectations and retain compatibility expectations deliberately when editing tests.

## Implement repeatable checks

1. Build each starting state with minimal fixtures. Use per-context or per-run IDs and dispose of resources in predictable teardown. Verify independence and idempotence when running test retries and parallel workers.
2. Keep meaningful steps readable as setup, act, assert, and cleanup. For UI tests, use stable accessible roles or project test IDs. For services, use the response/event or a bounded query. For date tests, freeze or inject clock when possible. Use the declared precision and case data. Record the failing seed/input when using generated cases.
3. Use the appropriate observation for success and expected rejections. Check persistence separately when promised. Verify which mocks matched and which pieces remain real. An unrelated toast, a server status, and a completed command each establish different evidence.
4. A defect regression compares observed old behavior and new behavior when the baselines are available and permitted. Keep the same test ID and approved assertion. Log old/new build identity and related regressions. When an old baseline is unavailable, record the specific evidence gap in the handoff.
5. Treat flakes as evidence. Review recorded first attempts, diagnostics, state isolation, asynchronous readiness and environment variance. Quarantine with reason, owner, review deadline and quantified impact on coverage if authorized. Report quarantine as skipped under the agreed policy.

## CI and machine-readable case handoff

- Validate discovered/selected case counts, worker runner, environments, and target build. An empty collection, skipped job or build mismatch needs separate handling. Fail or report per the existing CI policy. Retain the command, test output and result artifact identity.
- Store YAML as data under a declared schema. Bind known case IDs and fixture IDs to reviewed actions/observations in the repository. Include readiness and type checks, handle unknown cases explicitly, and keep risk-only or unresolved cases outside automatic adjudication. See the [exchange contract](../../qa-generate-test-cases/references/exchange.md).
- Report named cases, variants, builds, first/retest evidence and actual executed scope. Distinguish local, mocked, CI and live integration observations. Add a release gate only when its owner confirms the policy and threshold.

[Playwright best practices](https://playwright.dev/docs/best-practices) · [pytest fixture guide](https://docs.pytest.org/en/stable/how-to/fixtures.html) · [pytest parameterization](https://docs.pytest.org/en/stable/how-to/parametrize.html)
