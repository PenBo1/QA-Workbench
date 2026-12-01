---
name: qa-prepare-test-data
description: Prepare synthetic test data, isolated fixtures, clock and concurrency controls, and contract-grounded dependency mocks. Cover setup, verification, reset, and case mapping for confirmed test objectives.
---

# QA · Prepare Test Data and Mocks

## Clarify isolation and reset

Before provisioning shared data, resolve the tenant, allowed setup/read-back, clock control and cleanup ownership if they are unknown. Ask whether an external dependency must be real or may be stubbed when that changes the objective. For a specification only, name these as prerequisites and supply synthetic fixtures. See [decision prompts](../qa-select-automation/references/interview.md).

Use this skill to make a scenario reproducible. Read the case points, field and dependency contracts, approved target, setup mechanisms, and [data and evidence rules](references/data-and-evidence.md). Resolve any uncertainty that changes data validity, intended dependency behavior, or the permitted target before creating the affected fixture.

## Inputs from the case owner

Carry forward the case IDs, fixed decisions, open questions, units and observable end state. For an unresolved business rule, propose contrasting inputs with the expected result marked pending. For a confirmed rule, include a read-back that proves the fixture starts in the advertised partition. Return fixture IDs, control values, and reset steps to the requesting skill. Creating a fixture specification completes a design-only request.

## Design the data inventory

| Purpose | Starting state and values to identify |
| --- | --- |
| Baseline control | Minimum valid business record, actor, permissions, flags and dependencies |
| Invalid or boundary | Exact intended invalid dimension with valid controls, type and format, threshold unit and expected retained state |
| Stateful path | Role, owning entity or tenant, version, history, timestamps, linked records and expected starting state |
| Legacy or migration | Approved old schema or historical record shapes, deterministic current snapshot and comparison rule |
| Parallel/repeated run | Unique run namespace and ownership, known record revision, data allocation or controls for interleaving |
| Volume or timing | Seed/version, size and distribution, cardinality, fixed clock/time zone, and approved representative mix |

1. Assign `DATA-xx` and map it to case and variant IDs. Prefer synthetic, minimal records. Use the project's fixture factories or controlled seed jobs. Record setup inputs, ID generation, parent/child relationships, isolation strategy, and approved read-back.
2. Fix the precise values that determine a partition or clock boundary. If the test needs random variation, record the seed and generator version, and explicitly include the fixed edge values. Preserve uniqueness, reference integrity and input validity except where a negative objective requires a violation.
3. For dates, establish the reference time, time zone and precision, freeze or inject the clock where supported, and record which component observes it. For simultaneous actions choose explicit barriers or controllable dependency responses, and record how the runner confirms their order.
4. Use named test accounts scoped to the selected environment. Reference secrets through the project's approved mechanism and omit their values from cases, fixtures, Xmind and logs. Record how each run verifies the account or role without exposing credentials.

## Choose and specify a dependency substitution

Use real integration when the objective depends on the provider's actual behavior or service compatibility. Use a unit fake for an internal dependency, a mock/stub for controlled consumer outcomes, and an approved sandbox for the provider contract where required. Name the part of the stack replaced and the evidence it can support.

For each `MOCK-xx` record the consuming call or event, contract revision, method/path/event ID and matching constraints, expected request assertions, response shape and status/error, sequence and timing, expected count, unmatched-call policy, and teardown. Derive responses from approved contracts or explicit exploratory scope. Use an observable signal to release a delayed or second response. Confirm that the intended request actually hit the mock, in the expected order and count. A fallback that bypasses the intended condition leaves that check unverified.

## Provision, verify and reset

1. Confirm the build, target and namespace before applying fixtures. Probe readiness with the smallest scoped operation. Read back required IDs, relationships, flags, role and initial values before the case runs.
2. Execute a minimal fixture smoke when setup verification is requested and possible. Exercise the intended mock matcher, record the test-only mode and any live dependency, and verify the mock's assertion behavior with a suitable control.
3. Reset only resources owned by the run using supported cleanup. Release handlers, timers and queued work, then verify no state can bleed into the next attempt. Record cleanup failures and which subsequent cases are affected.
4. If a prerequisite cannot be established, record the missing capability and blocked IDs. Deliver the fixture specification and evidence for other confirmed entries. Obtain the required environment capability or target decision before applying the held operation.

## Deliver and check

Provide fixtures or an actionable preparation specification, a case-to-fixture/mock map, version and seed where relevant, setup verification, teardown and its proof, and a description of live versus simulated surfaces. Include the environment and prerequisite failures. Use the [fixture and mock templates](../qa-plan-testing/references/templates.md#case-fixture-and-mock) and [controlled retry example](references/mock-example.md).

## Worked fixture example

For `ORDER_006`, `DATA-06` creates one synthetic order owned by the test actor. `MOCK-01` matches only its summary request and returns the documented temporary error followed by its valid summary after the user retries. The run observes two ordered hits for that order and the recovered display. Teardown removes the handler and test record. Verification of the provider's live recovery has a separate integration case and evidence record.
