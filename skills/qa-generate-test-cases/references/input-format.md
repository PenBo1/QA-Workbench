# Structured case plan

Use this format when cases need a shared baseline for review, traceability, or export. The [fictional login example](login-example.json) shows how to represent a feature with several scenario groups. UTF-8 arrays preserve module, scenario, case, action, and expectation order. Use the vocabulary and language requested for the deliverable.

| Object | Required fields | Optional fields |
| --- | --- | --- |
| Plan | `modules`, a nonempty array | |
| Module | `name` and `scenarios` | `notes` for shared context |
| Scenario | `name` and `cases` | |
| Case | `id`, `title`, `priority`, `source`, `steps`, and `expected` | `preconditions`, `data`, `cleanup`, `labels` |
| Expectation | `kind` and `text` | |

Keep module names unique, scenario names unique within a module, and case IDs unique across the plan. Use stable case IDs such as `LOGIN_001` and a short, nonblank title that distinguishes the case. Cite the approved rule and requirement revision in `source`, for example `AC-L02 · Fictional Sign-in contract, revision 1`. The exchange schema uses `P0`, `P1`, and `P2`. If a project uses another scale, retain the original in a label and document the mapping.

Write each action and observation as one text entry. Use `normal` for ordinary outcomes, `error` for required rejection, and `risk` when a decision is still needed to judge an outcome. Link pending drafts to their question ID. Any `risk` entry marks the whole case `review_required` in exports. Record uncertainty that leaves an otherwise judgeable case intact in its labels or the coverage ledger. Evidence-backed execution verdicts belong in the run ledger.

Run the shape validator from the skill folder with Python 3.9 or later.

```sh
python -X utf8 scripts/case_exchange.py validate-plan references/login-example.json
```

Check the meaning of each case against the [case standard](case-standard.md). Deliver requested formats from the same baseline with the [case exchange guide](exchange.md) and, when applicable, the [Xmind export guide](xmind-export.md).
