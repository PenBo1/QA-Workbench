---
name: qa-execute-tests
description: Implement automated checks, execute scoped QA cases, and retest fixes. Capture candidate evidence, select regression coverage, or verify an authorized rollout.
---

# QA · Execute and Retest

## Scope the run or hand off diagnosis

If the user supplies a failed run and wants the cause, use [failure diagnosis](../qa-diagnose-failure/SKILL.md). For a new run, establish candidate, target, cases and permitted writes. If “test this” could mean a design or an actual run, ask which deliverable they need while preparing the case selection. See [decision prompts](../qa-select-automation/references/interview.md).

Start from the confirmed test objective, expected outcome, and target. For a test run, use the case inventory or exploratory charter and the [data and evidence guide](../qa-prepare-test-data/references/data-and-evidence.md) and [defect, regression and rollout SOP](../qa-plan-testing/references/lifecycle.md). Use the authorized project runner, CLI, API, files or MCP interface. For a requested UI run, prefer the project's UI tests. When the observable result exists only in the browser, use an available browser-testing skill on the specified test environment and return the resulting observation against its case ID. Preserve the user's execution scope and test data.

## Handoff from design

Before selecting cases, read their design status and question IDs. Run confirmed independent cases in the authorized target. Carry provisional rows into the ledger with the missing decision named. When requirements are known but the expected value cannot be observed, report the missing observation or fixture. Return case and attempt IDs, expected and actual values, and evidence to the requester. A request only to write or review cases ends in case design.


## Choose the implementation owner

Use the [skill decision table](../qa-select-automation/references/routing.md) when the task calls for authoring at a specific layer. This skill owns run selection, attempts, retest and regression across those layers.

## Confirm entry conditions for a run

1. Identify build or commit, deployment and flags, environment and tenant, time zone, platform/device, dependencies, tool versions, data scope and allowed mutations. Check that relevant contract and case revisions match the target. Capture a safe environment probe and fixture read-back where appropriate.
2. Verify account/role, data baseline, cleanup, dependency and telemetry availability. Ensure the oracle can be observed. If setup, authority or the target state fails, record affected cases and the exact unblock condition. Use confirmed independent slices when supported.
3. Select the run order from risk. Run core smoke first, then the targeted feature path and risk-driven layers. Record run window, exclusions, expected evidence and stop conditions. A core smoke failure holds the dependent batch. Continue independent diagnostics or checks within the task scope.

| Batch | Observe and record |
| --- | --- |
| Smoke | Candidate deploy and availability, core journey, service and data readiness, severe stop conditions |
| Functional and contract | Normal, boundary, state and permission outcomes plus request/status/schema and approved error paths where applicable |
| Data and integration | Before/after values via approved read surfaces, side effects, durable vs eventual state, duplicate or missing effects, real vs substituted dependency |
| Specialist and exploratory | Scoped platform/network/load/observability checks with a charter, time budget, invariant and known limits |
| Fix and regression | Original failure on comparable setup, candidate outcome, shared and downstream paths selected from the actual change |

## Execute and adjudicate per attempt

- Establish the initial state, perform the ordered action, and record expected and actual at the agreed observation point. For asynchronous behavior record the event that starts timing and the bounded observation window. Capture targeted evidence and link each judgment to case, variant, attempt, build, environment, data/mock IDs and timestamps.
- Mark `passed` when the required confirmed observations agree and `failed` when a confirmed oracle is contradicted by the authorized action. Use `blocked` when the oracle or execution prerequisite prevented a judgment, `skipped` when a known planned unit was deliberately omitted under policy, and `not_run` for a planned unit with no attempt in scope. Keep both initial and later attempts.
- When evidence is unclear, isolate the failure stage and rerun only with one documented change when useful. Differentiate product discrepancy, runner or fixture failure, requirements gap, and known environment limitation. Redact session values and attach only scoped evidence. Verify cleanup and record any uncertain residue.

## Triage, retest and select regression

1. Capture the confirmed discrepancy, minimal reproducible setup, expected rule, actual observation, frequency/attempts, affected build and scope, impact, evidence and workaround. Record severity by impact and priority by response urgency using the project's definitions. Link related issues or duplicate dispositions when established. Keep unresolved causes as hypotheses.
2. Track owner, current state, fix candidate, retest condition and evidence. A nonreproduced failure has a recorded attempt and next diagnostic step. A deferral has a recorded risk owner and acceptance within the stated release scope.
3. Retest the original rule and condition on the stated candidate under comparable setup. Preserve the original failure and report what changed. Expand regression using changed code/contracts, shared defaults, affected states, platform or flag combinations, and upstream/downstream consumers. Include negative/invariant assertions where the fix can move the failure. Record excluded combinations and why.
4. Recommend close, reopen, defer, or further investigation with evidence. Use [defect reporting](../qa-file-defect/SKILL.md) for the ticket and disposition. Update a shared tracker only when that action is requested and available. Use fresh evidence for fixes and related regression.

## Verify a rollout when requested

Confirm the actual release slice, authorized production scope, canary/window, supported synthetic account, monitoring owner and project stop thresholds. Start with low-impact checks. Observe the deployed version/flag, core smoke and monitored indicators, and check data side effects only within the authorized scope. Escalate to the release owner if the stated limit is crossed. Record action owner and timing for a pause, rollback or forward recovery. A staging run remains staging evidence until production observations are available.

## Deliver and check

Provide the run ledger, evidence locations, observed failures and defects, retest and regression results, excluded/blocked cases, cleanup state, and next owner. Every scheduled unit has a stated scoped status. Keep offline, mocked, real integration and production observations separately labeled. Route the evidence to `qa-report-test-results` when the user requests a report.

**Example.** If `QTY_005` saves `4` and read-back confirms it on a candidate with a documented upper limit of `3`, record the approved oracle, observed value and run ID as a failure. If provisioning fails before the submission, record a blocked attempt with the setup evidence. If a later build rejects `4` and retains `2`, link a new run to the original issue and execute regression on valid saves and adjacent cases that share the changed validation path.
