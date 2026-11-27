# Reporting and release rules

## Adopt a counting baseline

A report names the report type, date window/timezone, requirement revision, build, environment set, planned inventory, scope changes, and current policy for counting final attempts. Use one comparable unit, for example case × data variant × required environment for the selected build. Preserve prior attempts in the ledger. Track cases removed by a confirmed decision separately from the denominator and give unplanned runs separate credit. When planned scope is unavailable, report observed counts and ask for the baseline before presenting related percentages.

| Status | Use when |
| --- | --- |
| `passed` | An authorized run tested the relevant condition and observed its confirmed oracle |
| `failed` | An authorized run observed a discrepancy for a confirmed oracle |
| `blocked` | The case could not be judged because an identified prerequisite or oracle was unavailable |
| `skipped` | A known unit was deliberately omitted or excluded from the run under the stated policy and remains in the stated plan |
| `not_run` | A planned unit has no run record in the report scope |

Conflicting or duplicate evidence must resolve through the reporting baseline and final-status policy. Label observations from mocked services, offline runs, and integration separately by their scope.

## Metrics and reconciliation

| Metric | Default calculation and rule |
| --- | --- |
| Planned units | Count distinct in-scope units after confirmed scope change. Reconcile `planned = passed + failed + blocked + skipped + not_run`. |
| Judged completion | `(passed + failed) / planned` |
| Pass rate | `passed / (passed + failed)` |
| Designed rule coverage | Rules with adequate design coverage / confirmed in-scope rule population. Show partial, open and excluded separately. |
| Execution coverage | Counting unit could be rule, risk, transition, platform, case or chosen variant. Include only units whose required evidence was observed. State the numerator, denominator, and how a unit qualifies. |
| Defects | Count unique defect IDs, grouped by selected severity/state. Retain severity, priority, scope and disposition. |

Show fractions with percentages. A zero or unknown denominator yields `N/A` with the reason. Include counts for the selected window, build and environment, split dissimilar scopes, and report uncovered high-risk conditions. Pair aggregate indicators with evidence and actual observation limits.

## Defect and retest evidence

A defect record captures issue ID, affected scope/build/environment, title, preconditions and input reference, reproduction, expected vs. actual, impact and severity, priority, evidence, workaround and owner. Confirm source authority before labeling observed behavior a defect. Separate high-confidence symptoms, environment issues and requirements ambiguity. Include reproducibility details where available.

A retest references the original issue and case, earlier and candidate builds, comparative evidence, observed outcome, affected regression, and exclusions. Preserve initial failure history. Report confirmed fixes separately from new issues and related behavior that could not be observed.

## Release assessment

List each approved exit criterion and its `Met`, `Unmet` or `Unknown` state with evidence and owner. Follow the project's vocabulary and criteria. A useful default is `Ready`, `Conditional`, `Recommend delaying`, or `Insufficient evidence`. Conditional advice names acceptance authority, risk, restrictions, mitigation, deadline and the trigger for further checks or rollback. Record who decided and when when that evidence is provided. If only design artifacts exist, describe readiness and planned coverage and categorize all in-scope run units accordingly.

[Report templates](report-templates.md) · [Worked completion report](quantity-completion-report.md)
