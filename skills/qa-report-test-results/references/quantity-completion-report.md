# Quantity edit example — test completion report

## Summary

The local Python demo model met the five confirmed quantity assertions. One of the six planned cases was blocked because the expected concurrent-save outcome awaits a product decision. The demo exit criterion of six judged cases is unmet.

## Scope and results

The basis is the fictional quantity-edit brief and [coverage ledger](../../qa-plan-testing/references/quantity/coverage.json). The verification target is the bundled `save_quantity` in-memory function. Each planned unit is one case in one offline model environment. Each unit has one attempt in this example. Run the command in the [worked handoff](../../qa-plan-testing/references/quantity/README.md) for your actual Python version and corresponding JSON evidence. UI, API, server persistence, and live dependency behavior are outside this fixture's evidence scope.

| Planned | Passed | Failed | Blocked | Skipped | Not run | Judged completion | Pass rate |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 6 | 5 | 0 | 1 | 0 | 0 | 5/6 (83.3%) | 5/5 (100%) |

| Case | Point | Run | Input and observable result | Status |
| --- | --- | --- | --- | --- |
| `QTY_001` | `BND-01` | `RUN-01` | Rejected 0 and retained 2 | Passed |
| `QTY_002` | `BND-02` | `RUN-02` | Saved 1 and read 1 back | Passed |
| `QTY_003` | `BND-03` | `RUN-03` | Saved 2 and read 2 back | Passed |
| `QTY_004` | `BND-04` | `RUN-04` | Saved 3 and read 3 back | Passed |
| `QTY_005` | `BND-05` | `RUN-05` | Rejected 4 and retained 2 | Passed |
| `QTY_006` | `SCN-01` | `RUN-06` | Duplicate-save outcome unresolved under `Q-01`. No pass/fail verdict. | Blocked |

Design coverage includes `AC-01` with five explicit points. `AC-02` is pending. There were zero failed assertions and no defect records in the demo evidence. The unanswered duplicate-save rule is a readiness blocker.

## Exit criteria

| Demo criterion | Status | Basis |
| --- | --- | --- |
| All five selected points of the approved quantity rule are judged | Met | `RUN-01` through `RUN-05` |
| All six planned units are judged | Unmet | `RUN-06` is blocked |

Obtain the approved duplicate-save behavior, update `AC-02` and `SCN-01`, and decide the proper execution level before judging `QTY_006`. A real release decision requires the actual build, environment, agreed exit criteria and observed product results.
