# Offline rule-to-case checks

From the `qa-generate-test-cases` skill folder, compare the coverage ledger against the reviewed case JSON. The helper uses the Python 3.9+ standard library.

```sh
python -X utf8 scripts/check_coverage.py coverage.json cases.json
```

Provide nonempty `rules` and a `points` array. Rule IDs, point IDs, and case IDs each form their own unique set. Each confirmed point supplies an `expected` and each pending rule or point supplies an exact `question`. Use `case_ids` for trace links. The effective status of a point under a pending rule remains pending. For a complete example, see the [quantity matrix](../../qa-plan-testing/references/quantity/coverage.json).

```json
{
  "rules": [{"id":"AC-01","status":"confirmed","source":"Quantity contract §1","rule":"Quantity is an integer between 1 and 3 inclusive."}],
  "points": [{"id":"BND-01","rule_id":"AC-01","status":"confirmed","scenario":"Enter lower bound 1","expected":"On reopen, the saved quantity is 1.","case_ids":["QTY_001"]}]
}
```

The checker uses the case `id`, `title`, `source`, and `expected` entries. Put the exact rule ID in `source` with clear delimiters, as in `AC-01 · Inclusive lower bound / AC-03 · Persistence`. A case qualifies structurally for a confirmed point when its source contains the rule ID, it has a `normal` or `error` assertion, and it has no pending `risk` entry. Any `risk` entry sets the exported case to `review_required` and adds `case_requires_review` to the weak-link findings for a confirmed point. Split independent confirmed and pending objectives so the confirmed design can qualify. Link the pending outline to its question ID.

| Exit code | Interpretation |
| --- | --- |
| `0` | All stated rules and points have structurally adequate trace links and the supplied cases are linked. |
| `2` | Inspect the JSON for partial/unlinked coverage or pending scope. |
| `1` | Repair invalid input structure, collisions or nonexistent references. |

Check actual values, action order, side effects and requirement completeness with semantic review. The checker reads design records and its report can serve as a trace evidence locator.
