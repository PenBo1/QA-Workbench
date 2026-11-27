# Xmind, Markdown, Excel, and YAML handoff

Use the reviewed [case JSON](input-format.md) as the baseline. Use the project format when one exists. Compare case IDs, order, source, setup, data, steps, outcomes, and pending status across outputs that are part of the same delivery. Apply approved changes to the baseline before regenerating an artifact.

| Deliverable | Route |
| --- | --- |
| Readable case inventory | JSON to Markdown |
| Case review workbook | JSON to the canonical table, then the `Cases` worksheet |
| YAML for an automation runner | JSON directly to YAML, or a verified workbook to YAML when Excel is part of the review workflow |
| Editable Xmind map (default) | [Xmind export](xmind-export.md) through the configured integration or the bundled offline exporter |

## Export Markdown or YAML

Run the command for the requested output from the `qa-generate-test-cases` skill folder. Choose a new output path.

```sh
python -X utf8 scripts/case_exchange.py validate-plan references/login-example.json
python -X utf8 scripts/case_exchange.py plan-to-markdown references/login-example.json login.md
python -X utf8 scripts/case_exchange.py plan-to-yaml references/login-example.json login.yaml
```

Validation and Markdown export use Python 3.9+ standard library. YAML writing uses `PyYAML`.

## Use Excel when requested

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
