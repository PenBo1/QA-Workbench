# Test data, mocks, and evidence

## Prepare repeatable data

| Need | Record and verify |
| --- | --- |
| Baseline | Schema revision, tested object ID, owner/tenant/role, flags, initial state, and applicable env |
| Valid dataset | All relevant validation and referential rules, fixed sample IDs and boundaries, generator seed/version/locale if varied |
| Negative dataset | One intended invalid dimension per independent partition, valid controls, exact representation (`null`, missing, empty, etc.) |
| Timing and state | Clock/timezone, starting counter, sequence barrier, observing query or state, expiry/reset |
| Isolation and cleanup | Per-run namespace, provisioning, teardown and how to verify deletion or state restoration |

Use synthetic data by default. Read sensitive values through the project's credential mechanisms. Put deliberate test values in the source-controlled fixture and reference dynamic test records via opaque IDs. If approved sanitized reference characteristics matter, record the transformation and recheck edge behavior. Avoid using stable globally shared mutable fixtures for parallel tasks.

## Define and exercise mocks

A mock contract records `MOCK-ID`, the replaced contract revision and surface, request matcher, required request assertions, deterministic response/error or sequence, transition/release conditions, unexpected-call handling, and teardown. Specify method/path/event, exact required predicates and an observation that distinguishes targeted calls from unrelated traffic. Match close to the consumer boundary the test intends to isolate.

Define realistic response schema and business outcome for each agreed case. Use independently observable events to release a pending call before modeling retries or concurrency. Verify matched count and order. Confirm the expected client action and real unmocked effects within test scope. Record mock setup failure separately from a product failed assertion. Use separate live integration evidence for the substituted dependency when that evidence is required.

For a retry demonstration with an authorized fixture, the first request responds with the documented transient state. A test-controlled event releases the follow-up response. Verify the route performed the expected sequence and the ultimate observable state. Remove the mock and confirm the restored behavior using the fixture teardown. See the [worked mock](mock-example.md).

## Runs and evidence

1. Record the case/variant ID, build/commit, environment/mode, runner and command, relevant flags and dependency versions, fixture IDs, and time with timezone. Use an evidence path that identifies the observation and run.
2. Observe the contract's result within the stated elapsed or consistency window and record exact actual values and side effects. For asynchronous behavior capture the observed request, event or suitable state. For rejected inputs verify unchanged state where required. Keep logs, trace, screenshots or redacted response excerpts only when useful to reproduce the result.
3. Use `passed` or `failed` for judged cases and retain evidence. Use `blocked` for a missing prerequisite, `skipped` for an explicitly omitted unit, and `not_run` for a planned unit with no execution. Attach reason and owner or next check where relevant. Treat a case design, CI configuration, and static archive verification as separate observations of their respective artifacts.
4. On unexpected behavior, distinguish product symptom, test bug, invalid fixture, environment issue, and missing oracle. Preserve both initial and repeat attempts. Record changes in build, test, values or environment before interpreting a retry. Link the relevant defect or clarification with scope.
5. Capture teardown and residue. Where cleanup fails, carry that as a constraint on the next run. Keep identifiers required for evidence without exposing secrets or personal data.

[Execution ledger fields](../../qa-plan-testing/references/templates.md#execution-ledger) · [Reporting and release rules](../../qa-report-test-results/references/reporting-and-release.md)
