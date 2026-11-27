# Quality Owner SOP

Own the evidence and risk assessment from the first requirement discussion through rollout verification and improvement. Apply the parts relevant to the requested outcome and the project's adopted terminology. Track each stage's input revision, owner, state, controlling questions, evidence and handoff. A one-page record can serve a small change. A multi-team or risky change benefits from separate linked artifacts and clear decision ownership.

## Lifecycle procedures and gates

| Stage | Work to perform | Evidence and gate |
| --- | --- | --- |
| Intake | Establish purpose, actors, success, affected system and requested scope. Read the primary artifacts and identify the governing authority. Ask about gaps that change the work | Context and question register. Record the approved scope or the decision that holds it |
| Requirements review | Model the end-to-end path and alternative, failure, permission, data and recovery transitions. Split obligations into independently testable rules. Review ambiguity, contradictions, migrations and observability with product and engineering | Rule ledger with original locators, observable oracles, point candidates and decisions |
| Risk and strategy | Identify business, technical, change and dependency risks. Use impact and likelihood to choose depth, layers and sequencing. Include historically sensitive and shared surfaces | Risk register and coverage intent. Explain the coverage or unresolved disposition for critical risks |
| Test approach | Select environments, platform matrix, data types, tooling and dependency modes. Estimate staffing, prerequisites and milestones. Set measurable test/release gates and evidence requirements | Executable plan, environment/dependency inventory, owner assignments and linked gate decisions |
| Design and review | Derive partitions, boundary neighbors, decision tables, state paths and relevant combinations. Write cases with independent setup, ordered action, observable outcome and cleanup. Review forward and reverse traceability | Reviewed rule–point–case matrix, cases, priority and approved gaps. Mark any cases that need an oracle or new fixture |
| Preparation | Identify the exact candidate and environment. Provision roles, data and dependencies. Validate fixtures, permissions, cleanup and telemetry. Prepare automation and check readiness | Entry checklist and setup evidence with affected case IDs and recovery conditions |
| Execution | Run smoke before dependent batches. Select functional, service, integration, data consistency and specialist checks based on the plan. Timebox exploratory testing and capture observed evidence | Run ledger, issues, specialist findings and known unjudged units. Preserve build, scope and initial attempts |
| Defect closure and regression | Confirm the oracle and observed impact. Assign severity, priority and owner. Retest the actual candidate and determine shared or downstream regression | Issue status and fix/reopen/deferral evidence with affected builds and cases |
| Report and release assessment | Reconcile planned scope, attempts and results. Evaluate each agreed exit gate. State residual risks, compensating controls, and recommendation for the release owner | Reproducible report and recorded risk or release decisions when available |
| Rollout and retrospective | Observe the actual deployed slice, check approved smoke and telemetry, follow escalation criteria, and review how gaps escaped. Convert findings into owned preventive actions | Rollout observation, incident and decision references, retrospective actions and verification dates |

Use [intake](intake.md), [test types](test-types.md), [case standards](../../qa-generate-test-cases/references/case-standard.md), [data and run evidence](../../qa-prepare-test-data/references/data-and-evidence.md), and [report and release rules](../../qa-report-test-results/references/reporting-and-release.md) for stage detail. Use the [delivery templates](templates.md) to record each decision.

## Risk, test depth and decision authority

Use the project's scoring model and release criteria. Estimate impact from business outcomes, data integrity, impacted users, security/privacy and recoverability. Estimate likelihood from the change, dependency and implementation complexity, usage and known failures. Record high-impact uncertainty and the basis of any override. Link each high-risk condition to a test and proof source or an explicit risk decision.

Choose levels, types and techniques independently. A component test is a level, field validation is a type of behavior, and boundary analysis is a technique. Choose the lowest-cost level with sufficient evidence. Plan integration when actual wiring, downstream behavior or state is part of the claim. Design and prepare early where requirement decisions support it. Plan exploratory sessions around a specific risk, target, invariant and timebox.

| Decision or input | Typical owner and responsibility |
| --- | --- |
| Acceptance, scope and priority | Product owner confirms what behavior and user context govern acceptance |
| Design feasibility and fix | Engineering owns implementation details, deployment correspondence and investigated causes |
| Environment, test data and dependencies | Environment/service owner confirms readiness, controls, permissions and reset procedures |
| Coverage and evidence | QA proposes strategy, checks quality, flags gaps and recommends a release disposition |
| Rollout, risk acceptance and recovery | Designated release or project owner records the decision and owns escalation and response |

Use the real project's assignment where available. Keep each decision's effective scope and date. When the requirement or candidate changes, record superseded evidence, affected rules and tests, and the evidence needed to re-establish the claim.

## Defect, regression and rollout gates

1. **Pause and resume.** Record what failed, what it affects, the owner and an observable re-entry condition. For a failed core smoke, pause dependent verification and continue confirmed independent checks when appropriate. Resume from the correct build and known starting state. Retain previous judgments in their original scope.
2. **Disposition and impact.** Use the project's defect lifecycle and terminology. A practical flow is observed → triaged → assigned → candidate available → verified → closed. Reopen for a confirmed recurrence. If a discrepancy cannot be reproduced, record the attempts and decision. Deferral needs a scoped risk record, owner and review date.
3. **Fix and regression.** Compare the original and candidate behavior, then select regression from the changed code, shared data/contracts, role/state/platform differences and dependent journeys. A fix in a shared validator warrants adjacent valid and invalid paths where they share implementation. Record regression slices held by environment or oracle gaps.
4. **Exit and rollout.** Evaluate each approved threshold with relevant evidence. Record gaps, exceptions, verification and rollback or forward-recovery ownership. For authorized rollout validation, record the actual candidate and slice, time window, smoke and monitoring results, stop triggers and owner action. Use an approved test identity and low-impact operations.
5. **Retrospective.** Review the evidence timeline for late discovery, repeated failures, requirement ambiguities, environment differences, weak assertions, and operational gaps. Where root cause remains uncertain, assign investigation. Turn each finding into a measurable change with owner, due date, and confirmation method.

## Quality Owner checklist

Copy the relevant checkpoints into the test plan or readiness review. For each selected checkpoint record `ID | Complete / Open / Blocked / Outside scope | evidence or reason | owner and next action`. Assess the release against its agreed gates and recorded exceptions.

### Requirements analysis and review

- [ ] `INT-01` State the business problem, objective, and approved measure of success.
- [ ] `INT-02` Identify actors, user scenarios, entry points, and observable ends of the core journey.
- [ ] `INT-03` Distinguish new, modified, indirectly affected, and excluded areas. Name the shared data and dependencies.
- [ ] `INT-04` Model the workflow and break it down into independently testable rules with source locators.
- [ ] `INT-05` Log ambiguity, conflicting acceptance rules, missing branches, and obligations that lack an observable criterion.
- [ ] `INT-06` Record review decisions and hold dependent work for unresolved material questions.

### Test strategy and design

- [ ] `DES-01` Rate product and change risks, record why, and establish test priority.
- [ ] `DES-02` Define coverage scope and the depth justified by business and technical impact.
- [ ] `DES-03` Choose test layers, evidence channels, owners, timing, and measurable gates.
- [ ] `DES-04` Identify target environments, platform coverage, roles, data, dependencies, and known parity gaps.
- [ ] `DES-05` Apply appropriate techniques, including boundary, decision, and transition analysis where relevant. Review the resulting cases for feasibility.
- [ ] `DES-06` Review requirement-to-point-to-case links in both directions and retain coverage gaps.

### Test preparation

- [ ] `PRE-01` Verify the actual build, deployment, flags, and agreed target.
- [ ] `PRE-02` Check dependent services, connectivity, and evidence sources. Record real and simulated components.
- [ ] `PRE-03` Verify the scoped test roles, fixture state, isolation, and reset.
- [ ] `PRE-04` Verify required test tools, runners and evidence capture against a representative check.
- [ ] `PRE-05` Evaluate entry criteria and record the affected batch and recovery conditions for any blocker.

### Test execution

- [ ] `EXE-01` Run the core smoke checks and record the continue or pause decision.
- [ ] `EXE-02` Exercise the selected business workflows and observable outcomes.
- [ ] `EXE-03` Verify scoped API and dependency contracts, including appropriate real-integration checks.
- [ ] `EXE-04` Exercise selected exception, boundary, state, and recovery cases.
- [ ] `EXE-05` Verify approved role, ownership, access and privacy behavior with scoped test identities.
- [ ] `EXE-06` Verify agreed performance, reliability, network and platform coverage where relevant.
- [ ] `EXE-07` Check relevant persisted state, read-back, data integrity and dependent side effects.
- [ ] `EXE-08` Run the planned exploratory charter and capture observations and follow-up points.

### Defects and regression

- [ ] `DEF-01` Record reproducible actions, expected and actual behavior, build, and impact evidence.
- [ ] `DEF-02` Apply project definitions for severity and fix priority.
- [ ] `DEF-03` Track ownership, candidate fix, defect disposition and any accepted deferral.
- [ ] `DEF-04` Verify the reported behavior on the fix candidate and preserve prior attempts.
- [ ] `DEF-05` Determine shared and downstream impact from the actual fix and environment changes.
- [ ] `DEF-06` Run relevant regression checks and record held or deferred coverage and why.

### Release, rollout and retrospective

- [ ] `REL-01` Reconcile the planned population, execution metrics, and observed coverage for the stated candidate.
- [ ] `REL-02` Document open issues, residual risk, compensating measures, decision owner, and review deadline.
- [ ] `REL-03` Deliver the evidence-based test report with findings, exclusions, and follow-up.
- [ ] `REL-04` Evaluate the approved release gates and record the release owner's decision if available.
- [ ] `REL-05` Verify the authorized rollout slice using low-impact smoke and monitored signals. Record the observation window and escalation disposition.
- [ ] `REL-06` Review where problems escaped, assign corrective actions, and update reusable QA assets with success measures and owners.

**Worked planning sequence.** For a fictional refund feature, intake confirms eligible order states and actors. Requirements review identifies amount rules, provider state transitions and reconciliation. The risk plan defines duplicate delivery and failure recovery as critical. While implementation continues, prepare synthetic paid orders and deterministic provider fixtures. On the actual candidate run core smoke, targeted state and integrity checks and a scoped real sandbox integration. Check the regression slices and bring unresolved callback or monitoring gaps to the release decision. After any authorized rollout, use observations and incident evidence to update the regression set and ownership record.
