# Test case and traceability standard

Use the project's identifiers and approved acceptance sources. Capture one rule per independently judgeable outcome. Define the actor and initial state, event, exact predicates and precedence, expected result, and relevant side effects. Include the source revision and location. The result should identify what evidence would confirm it at the interface in scope.

## Required case content

| Field | Acceptance criterion |
| --- | --- |
| ID, title, and priority | The ID is unique and stable. The title uses `scenario → action → observable result`. Priority reflects the project's risk or required run order. |
| Initial state and data | A second tester can obtain the role, record, environment, and exact value. Reference fixture and mock IDs where applicable. |
| Steps | Ordered actions name their target and any synchronization needed for a repeatable observation. |
| Expected results | Each check describes the expected value, state, event, or approved text, as well as where and when to observe it. Include material side effects or retained state. |
| Cleanup | Record the reset for modified state or disposable fixture, with a way to verify cleanup when needed. |
| Trace references | Link the applicable rule or issue and selected test point. Attach later evidence to the run record. |

Choose one primary verification objective. Several observations can prove the same objective, such as a documented rejection and retention of the previous value. An independent rule with distinct conditions or results deserves its own case. Parameterized cases need stable variant identifiers and a verdict for each variant when coverage depends on it.

For example, “saved correctly” is too vague for a persistence rule. “After Step 2 closes Edit, reopen item `demo-01`. Quantity displays `3`” gives a checkable result. If a rule concerns a committed write, select an observation channel that reads the resulting state under the authorized scope. Waiting for the visible response addresses timing of the UI and may require a separate persistent-state check.

## Identifiers, priority, and status

- Preserve project IDs. Typical new IDs include `AC-01` for an acceptance rule, `BND-01` or `SCN-01` for a test point, `MODULE_001` for a case, and `DATA-01` or `MOCK-01` for preparation.
- `P0` normally covers must-run gates or critical workflows, `P1` important rules, and `P2` supplementary coverage. Explain deviations with the actual risk. Defect severity is recorded on the defect and reflects impact.
- Use design states such as `Designed`, `Partial`, `Missing`, and `Awaiting clarification` when reviewing coverage. Keep `passed`, `failed`, `blocked`, `skipped`, and `not_run` on evidence-bearing run records. A specified rejection can earn a passing run.
- For an unknown expected outcome, record the `Q-xx` question and its affected scope. Separate confirmed and pending behavior if each can be observed independently. A pending case exported with a `risk` entry has `review_required` status and stays outside runnable coverage until the decision is confirmed.

## Review and revise cases

1. **Coverage.** Follow `source/revision → rule → point → case/variant` and back. Identify untested rules, unexplained exclusions, outdated values, and cases from a superseded source. A link checker verifies the supplied identifiers and structural readiness. Evaluate the actual steps and assertions separately.
2. **Verdict.** Imagine a likely defect, such as returning success without a durable write. Check whether the case would fail on that defect. Confirm an observation for documented error, state retention, exact threshold, relevant intermediate state, or side effect whenever that is the objective.
3. **Repeatability.** Check that the data isolates the intended rule, preparation is feasible, waits correspond to an observable condition, and cleanup is clear. Keep appropriately isolated synthetic data in the plan.
4. **Findings.** Rank by risk of a missed failure or an incorrect verdict. Give the rule or case ID, a concise finding, the consequence, and a focused correction. For example, `AC-A02 / ATT_004` checks only `422`. It would miss a write on rejection. Add a fresh read that compares the stored attachment to the original fixture.
5. **Revision.** Keep a case ID when the verification objective still applies. Update the inputs and source revision together. Record additions, splits, or retirements when a rule or objective changes, and link successor IDs as applicable. For a cap changed from `10` to `20`, the maximum-accepted case moves to `20` and the just-over case to `21`. Cover previous values separately when their compatibility matters. Keep prior evidence associated with its original case revision and build.

When exporting, verify stable IDs, hierarchy or row order, ordered actions, assertions, and pending status against the baseline. Record any representation gaps for metadata in the target format.

[Structured case plan](input-format.md) · [Offline coverage format](coverage-format.md)
