---
name: qa-report-test-results
description: Produce QA progress, completion, defect retest, release assessment, rollout verification, or retrospective reports from reconciled evidence and confirmed decision criteria.
---

# QA · Write Test Reports

Use [Allure reporting](../qa-allure-report/SKILL.md) to configure pytest collection or render an Allure HTML report. For a completion or release assessment, reconcile the Allure run with the inventory and approved criteria below.

## Resolve the audience and denominator

If builds or attempts disagree, ask which release scope, retry policy or cut-off owns the denominator. If the user supplies only designs, return design coverage and request run records before judging a pass rate. For a root-cause question use [failure diagnosis](../qa-diagnose-failure/SKILL.md). See [decision prompts](../qa-select-automation/references/interview.md).

Use this skill to communicate the observed quality state and any pending decision. Read the [report templates](references/report-templates.md) and [reporting rules](references/reporting-and-release.md). Start with the type of decision, intended audience, scope and revision, candidate, environment, recording window and timezone, planned units, run records, defects and exit criteria. Use the approved project format where it exists.

## Select the report that answers the request

| Need | Governing evidence | Required conclusion |
| --- | --- | --- |
| Progress | Current plan and run/issue events within the reporting window | What changed, what remains, blockers, affected scope and upcoming decision |
| Test completion | Inventory, final status ledger, risks, defects, and applicable exit criteria | What the candidate demonstrated, gaps, criteria outcomes, and residual risk |
| Fix verification | Original issue, before/after build and attempts, related regression | Reproduced/fixed/reopened/inconclusive, observed regression and ticket disposition |
| Release assessment | Candidate, approved release criteria, evidence, exceptions, rollout and recovery plan | Ready, conditional, recommend delay, or insufficient evidence with basis |
| Rollout and retrospective | Actual deployment/scope/window, probes, telemetry, defects and timeline | Observed rollout state and improvement actions with owner and verification |

Confirm a disputed source, scope, or counting rule with the requester when the choice changes the conclusion. Deliver evidence-backed findings and identify which decision is held. For a design-only task, use a design or readiness report and show planned and missing run evidence.

## Handoff from planning and execution

Read the inventory, unresolved decisions, and evidence-bearing attempts for the chosen scope. A design-only handoff can support a coverage or readiness review. If the user asks for execution results and no run evidence exists, state the evidence gap and request the run records that would supply it. Preserve the original case, question, and attempt IDs when relaying gaps back to planning or execution.

## Reconcile the evidence and metrics

1. Freeze report scope by requirement revision, build(s), environment, mandatory variants and time window. Choose a counting unit, such as case × data variant × required environment for the selected build. Record scope changes and their authority. Keep excluded and unplanned work separately identified.
2. Reconcile run attempts to the inventory. Apply a declared final-status policy for the chosen candidate. Keep first failures and later attempts accessible. Exclude stale attempts from final-state rollups and distinguish actual product runs, mocked runs, and offline demonstrations. Explain unequal scope before comparing candidates.
3. Check `planned = passed + failed + blocked + skipped + not_run` for the stated denominator. Compute `judged = passed + failed`, `judged completion = judged / planned` and `pass rate = passed / judged`. Show numerator, denominator and percentage together. Use `N/A` with reason for zero or unknown denominators. Report planned, designed, and observed requirement/risk coverage with their own counting rules.
4. Summarize defects with IDs, impact, severity, priority and scoped state. Count unique records under the current policy and keep retests and residual risks linked. Associate every material conclusion with a dated source, run or approved decision. Reference supporting evidence through allowed locations and redact sensitive values.

## Assess release and follow through

- Evaluate each approved criterion as `Met`, `Unmet` or `Unknown` at the selected scope. Include core paths, required regression, material defects, migration/recovery and performance or security evidence when the plan requires them. An aggregate pass rate is only one input.
- Present the recommendation, material gaps and next verification. Attach conditional acceptance to a named authority, compensating action, deadline and pause/rollback trigger. Attribute actual release decisions to the project owner and record timing and scope.
- If production follow-up is in scope, report the deployed revision, rollout slice, checked user journeys, telemetry window and result against the agreed limits. Link detected incidents and authorized release actions. Mark any missing observations explicitly.
- For retrospectives, identify where a failure escaped or could have been detected earlier, using the verified timeline and root-cause certainty. Turn findings into assigned actions, dates and success measures. Link updates to requirements, fixtures, cases, smoke sets, automation, monitoring or team SOP as applicable.

## Deliver and verify

Start with the quality summary, key blocker or recommendation, and actual scope. Include metrics, coverage and evidence, defects and retests, exit criteria and remaining risks, and next action and owner. Verify arithmetic, status mapping, build identity, trace links, disagreement handling, and the evidence behind each material conclusion before delivery.

**Example.** A fictional scoped run plans six units. Five passed and `QTY_006` was blocked by `Q-01`. The pass rate is `5/5 (100%)` and judged completion is `5/6 (83.3%)`. A gate requiring all six to be judged is unmet. The recommendation identifies the duplicate-save oracle, its product decision owner, and the required subsequent candidate test. See the [worked completion report](references/quantity-completion-report.md).
