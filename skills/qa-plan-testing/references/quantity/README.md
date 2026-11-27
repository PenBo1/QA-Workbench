# Worked QA handoff for item quantity

The fictional quantity editor accepts integers `1..3` inclusive. After a valid save, reopening shows the submitted quantity. Rejection retains the previous quantity. The owner confirmed `AC-01` for these outcomes. `Q-01` asks what should happen if Save is triggered again before the first save completes. `QTY_006` stays pending under that question while the confirmed range coverage proceeds.

- [Coverage](coverage.json) records the threshold pairs `0/1` and `3/4`, representative value `2`, and the pending duplicate-save test point.
- [Fixtures](fixtures.json) identify independent records, exact inputs, initial quantities, expected observations, and cleanup.
- [Cases](cases.json) carry six stable IDs and link to the governing rule or question.

## Check the design and run the demo

Run these commands from the plugin root with Python 3.9 or later. Use a separate output directory for exported artifacts.

```sh
python -X utf8 skills/qa-generate-test-cases/scripts/case_exchange.py validate-plan skills/qa-plan-testing/references/quantity/cases.json
python -X utf8 skills/qa-generate-test-cases/scripts/check_coverage.py skills/qa-plan-testing/references/quantity/coverage.json skills/qa-plan-testing/references/quantity/cases.json
python -X utf8 skills/qa-plan-testing/scripts/run_quantity_example.py
```

Case plan validation reports one module, three scenario groups, and six cases. The coverage checker returns `2` for the pending rule. The offline model runs each confirmed synthetic fixture in memory, attempts the save, and compares both result and retained quantity. It returns `2` with five passes and one blocked case. It returns `1` on an actual assertion failure and `0` when all selected cases are judged and pass.

For a YAML handoff, export `cases.json` to `quantity.yaml` with the [case exchange guide](../../../qa-generate-test-cases/references/exchange.md) and use `--cases-yaml` with its path. The runner dispatches only recognized, unchanged case IDs. For an Xmind deliverable, use the [Xmind export guide](../../../qa-generate-test-cases/references/xmind-export.md).

The [worked completion report](../../../qa-report-test-results/references/quantity-completion-report.md) reconciles five judged cases out of six planned and documents the pending duplicate-save decision. These results describe the included model and fixtures. Assess a real candidate using evidence for the authorized build and environment.
