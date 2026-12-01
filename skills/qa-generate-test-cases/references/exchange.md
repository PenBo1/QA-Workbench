# Xmind, Markdown, Excel, and YAML handoff

Use the reviewed [case JSON](input-format.md) as the baseline. Use the project format when one exists. Compare case IDs, order, source, setup, data, steps, outcomes, and pending status across outputs that are part of the same delivery. Apply approved changes to the baseline before regenerating an artifact.

| Deliverable | Route |
| --- | --- |
| Readable case inventory | JSON to Markdown |
| Case review workbook | JSON to the canonical table, then the `Cases` worksheet |
| YAML for an automation runner | JSON directly to YAML, or a verified workbook to YAML when Excel is part of the review workflow |
| Editable Xmind map (default) | [Xmind export](xmind-export.md) with the Xmind file skill and official CLI for local files, or configured Xmind MCP for a cloud destination |

## Export Markdown or YAML

Run the command for the requested output from the `qa-generate-test-cases` skill folder. Choose a new output path.

```sh
python -X utf8 scripts/case_exchange.py validate-plan references/login-example.json
python -X utf8 scripts/case_exchange.py plan-to-markdown references/login-example.json login.md
python -X utf8 scripts/case_exchange.py plan-to-yaml references/login-example.json login.yaml
```

Validation and Markdown export use Python 3.9+ standard library. YAML writing uses `PyYAML`.

## Use Excel when requested

Use the installed spreadsheet-authoring skill if available and applicable. Pass the canonical case table, requested workbook template, and pending design statuses. Reopen the resulting workbook and verify the data before delivery.

```sh
python -X utf8 scripts/case_exchange.py plan-to-table references/login-example.json login-table.json
node scripts/export_excel.mjs login-table.json login.xlsx
python -X utf8 scripts/case_exchange.py excel-to-yaml login.xlsx login-table.json login-reviewed.yaml
```

Excel authoring uses `@oai/artifact-tool`. In Codex, use the bundled workspace dependencies and set `QA_WORKBENCH_NODE_MODULES` to their Node package directory when needed. The workbook read-back uses `openpyxl`. An alternative authoring tool can use the same exact heading order and text cells on the `Cases` sheet.

```text
Case ID | Module | Scenario | Priority | Title | Requirement source | Preconditions | Test data | Steps | Expected | Cleanup | Labels | Design status
```

Use one row per case or stable named variant. Use one line per item in multi-item cells and `normal | text`, `error | text`, or `risk | text` in the Expected column. The converter checks headings, rows, and their order against the canonical JSON table. For approved workbook edits, update the case JSON and regenerate the baseline. For imported Xmind rows, reconcile case IDs and missing metadata before using them as runner inputs.

## Connect to automation

Both YAML routes use `qa-workbench-cases-v1`. They preserve each case's module, scenario, ID, priority, rule source, ordered data and steps, typed expected results, cleanup, labels, and `design_status`. A case with a `risk` entry is `review_required`. The remaining structurally valid cases are `designed`. For automatic adjudication, select cases with confirmed expectations and bind known case and fixture IDs to approved project adapters. Capture the selected IDs, actual run results, and evidence in the execution ledger.

[Offline quantity example](../../qa-plan-testing/references/quantity/README.md) · [Execution and automation](../../qa-execute-tests/SKILL.md)

Excel row and text-cell limits apply to the canonical spreadsheet table. Longer narrative fields may still be exported as Markdown or YAML. Formula-looking text and leading apostrophes are preserved literally when round-tripping the workbook.

## Reviewed design to an executable adapter

For a native map following the four-level profile, first validate and read it with the official Xmind CLI. The exchange command reconciles case order, titles, action and expectation leaves, labels, markers, and case and module notes against the reviewed JSON. A mismatch returns an error before creating the table. For other map conventions, first map their fields to an approved inventory with the tester. The reader never creates or edits a native file.

From the plugin root, choose unused output paths. These commands use an existing Python environment with PyYAML and openpyxl, Node with the documented spreadsheet dependency, and the official Xmind CLI:

```sh
exchange=skills/qa-generate-test-cases/scripts/case_exchange.py
quantity=skills/qa-plan-testing
python "$exchange" xmind-to-table "$quantity/assets/quantity-design.xmind" "$quantity/references/quantity/cases.json" quantity-table.json
node skills/qa-generate-test-cases/scripts/export_excel.mjs quantity-table.json quantity.xlsx
python "$exchange" excel-to-yaml quantity.xlsx quantity-table.json quantity.yaml
python "$quantity/scripts/run_quantity_example.py" --cases-yaml quantity.yaml
```

The quantity teaching adapter returns 2 for its five judged passes and one blocked case. YAML is data. Execute only explicitly bound case IDs on the authorized target. A generated workbook or an unbound YAML record is not an executed check. For a sign-in design with all six scenario classes, see the [native example](../assets/sign-in-design.xmind) and [reviewed plan](login-example.json).

Current native maps use short case titles, plain result prefixes and native priority markers. Yellow flags identify pending results. The reader also accepts previously reviewed maps with the original prefixes and priority labels when compared with their original approved plan.
