# QA delivery templates

Adapt fields to the project and choose only the relevant sections. Keep IDs, baselines, and scope comparable across revisions. A row with an open decision links to a question and remains outside the approved work until the user responds.

## Requirements analysis and review

```markdown
# [Feature or change] requirements analysis

## Goal and baseline
- Business problem, success measure, users and primary journey
- Requirement revision and acceptance authority, with locators for relevant contracts or designs
- New, modified, indirectly affected and excluded areas
- Actor, ownership, data lifecycle, dependencies, flags and migration constraints

## Flow, states and evidence
- Entry, alternate routes, error/recovery paths and observable terminal states
- For each material transition, link the trigger, guard, side effect and observation point

| Rule ID | Requirement and locator | Given and when | Expected behavior and retained state | Point candidates | Confirmed rule or question ID |
| --- | --- | --- | --- | --- | --- |

| Question | Source gap or conflict | Cases or decision affected | Decision owner | Answer, authority and date |
| --- | --- | --- | --- | --- |

## Review disposition
- Approved scope, separately held work, review decision and changed downstream artifacts
```

## Test plan

```markdown
# [Release or change] test plan

- Objective, requirements baseline, owner, target build and evidence
- Included modules, entry points, integrations, roles, environments, and exclusions with reasons
- Priority and risk scale, selected levels/types/techniques, mandatory paths and sampling constraints
- Environment, runner, dependencies, fixtures, clock, accounts, and cleanup
- Responsibilities, dependencies, milestones, reporting and exception owners

| Risk ID | Impact | Likelihood and source | Priority | Planned coverage or exception | Owner |
| --- | --- | --- | --- | --- | --- |

| Gate | Observable condition | Scope and source | Evidence required | Owner |
| --- | --- | --- | --- | --- |
```

## Requirements, questions, and test points

| Artifact | Core fields |
| --- | --- |
| Context register | Product, revision, objective, actor and dependency model, in/out scope, requirements authority, and ready scope |
| Clarification | Question ID, source locator or conflict, exact question, affected decision and IDs, answer with source/date, status |
| Rule | Rule ID, originating requirement or issue and revision, role and state, predicate/trigger and units, observable results, confirmation |
| Test point | Point ID, rule IDs, equivalence/threshold/decision/state/tuple, inputs, outcomes and effect, rationale, linked cases or open question |
| Coverage review | Rule or point, design status with reason, case and evidence, exact gap, priority, fix and verification |

## Test coverage matrix

| Requirement and rule | Risk | Point and technique | Expected at the observation point | Case / variant | Environment | Design state | Run or held reason |
| --- | --- | --- | --- | --- | --- | --- | --- |

Assign one row per selected coverage unit. Identify exclusions and pending questions, preserve variant identity, and keep design adequacy and execution verdict in separate fields. For machine checks, use the [coverage JSON contract](../../qa-generate-test-cases/references/coverage-format.md).

## Case, fixture, and mock

```markdown
### [MODULE_001] [Scenario → Action → Observable result]

- Rules and test points: [IDs and baseline]
- Priority and tags: [P0/P1/P2, platform/type/technique]
- Preconditions: [role, starting state, version/flags, upstream assumptions]
- Data: [fixture ID and exact values relevant to this case]
- Steps: [ordered action, object and synchronization condition]
- Expected: [observation point, value, resulting or retained state and side effect]
- Cleanup: [reset action and confirmation]
```

A fixture has `DATA-ID`, case/point references, baseline and independent namespace, initial state, inputs, intended invalid dimension, creation/validation/cleanup, and optional seed/version. A mock has `MOCK-ID`, dependency/mode, contract revision, matcher, request assertion, response/error sequence and timing, unexpected-match behavior, and teardown.

## Execution ledger

| Run ID | Case/variant | Attempt | Build and environment | Data/mock IDs | Timestamp | Step and expected | Actual | Status | Evidence | Cleanup |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |

Use one scoped ledger row per attempt. Keep the raw evidence locator and the final-status policy used for rollup.

## Defect and retest

```markdown
# [Observed discrepancy and impact]

- Issue ID, linked case/variant and rule, affected build/OS/surface
- Setup, test data and reproducible actions
- Expected with authority, actual with evidence, observed frequency
- Impact/severity, business priority, workaround and owner
- Current status and recorded disposition
- Retest build and run IDs, original symptom, verdict, related regression and open risks
```

The [report templates](../../qa-report-test-results/references/report-templates.md) cover test progress, completion, targeted retest, release assessment, rollout verification, and quality retrospectives.
