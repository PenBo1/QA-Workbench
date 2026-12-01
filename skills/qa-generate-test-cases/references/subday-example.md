# From a one-line request to executable cases

Initial request: “Allow plan changes even under one day. Count it as one day for the customer.” The first sentence is source input; all prices and product decisions below are fictional.

## Ask a discriminating question

The request mentions change eligibility and a calculation. Which account triggers the rule: one purchased two hours ago with 28 days remaining, or one purchased 28 days ago with two hours remaining? Which result receives the rounded day: old-plan credit, an upgrade fee, or the new entitlement period? A single worked transaction helps establish that result.

Keep the chosen output format. If the customer answers only that the original plan's remaining time governs eligibility, progress the eligibility case. Keep the settlement expectation open under Q-02. If exactly one case was requested, select one judgeable scenario and name the unresolved part.

## Example decisions

D-01: evaluate remaining whole minutes at server submission time. One day is 1440 minutes. An active A account may upgrade to B even under one day; a fresh read must show B. D-02: multiply the ceiling of remaining minutes divided by 1440 by an old-plan daily credit of 12.00. The final order shows the old-plan credit. Q-03: change eligibility at the exact expiry instant remains open.

| Remaining | Final credit | Objective |
| --- | --- | --- |
| 120 minutes | 12.00 | Nearest rounding would yield 0.00; hourly proration would yield 1.00. |
| 1 minute | 12.00 | The active account must still be able to change. |
| 1439 minutes | 12.00 | Lower neighbor of one day. Nearest rounding also gives 12.00 here. |
| 1440 minutes | 12.00 | An exact day must not gain a second credit day. |
| 1441 minutes | 24.00 | The upper neighbor distinguishes a one-day cap. |
| 0 minutes | Q-03 pending | Confirm eligibility before judging state or money. |

Only the fictional complete D-02 formula establishes the above-one-day expectation. For the first case, freeze the server at 2026-11-27 10:00 Asia/Shanghai; A expires at 12:00. Submit the upgrade, keep its order ID, re-query the account for B, and read the 12.00 old-plan credit on that particular final order. Restore the isolated account and clock. All cases are design-only. [Structured case plan](subday-cases.json) · [XMind example tree](xmind-case-writing.md)
