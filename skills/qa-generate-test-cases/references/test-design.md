# Test design techniques

## Extract test points from the source

| Input | Extract | Ask when the outcome is unclear |
| --- | --- | --- |
| PRD or user story | Actors, trigger, business result, affected states, constraints, and side effects | Which path is in scope? What should the user see and what state should persist? |
| OpenAPI or Swagger | Operation, request and response shapes, optional fields, error contract, and permissions | Which status and error body are contractual? Which rules are outside the schema? |
| UI design | Approved frame, user interaction, initial and terminal states, and variants in scope | What triggers each state? Which labels, transitions, and devices are agreed? |
| Defect or rule change | Original failure or previous rule, corrected behavior, observable effect, and impacted surfaces | Which revision governs the correction? Which old conditions still need regression coverage? |

Start with a valid actor, data set, and starting state. Brainstorm what could change the result as each differs. For every candidate point, write `rule or risk | changed condition | observation and expected outcome | include or defer with reason`. Group questions by the decision they need. Features with a clear single rule can record these details next to the cases.

## Choose a technique that fits the behavior

| What changes the result | Technique | Coverage item |
| --- | --- | --- |
| The product treats input classes differently | Equivalence partitioning | Representative from each meaningful class |
| Ordered values cross a cutoff | Boundary value analysis | Values that exercise the crossing at the supported precision |
| Multiple conditions affect one outcome | Decision table | A feasible combination with a distinct result or side effect |
| Prior state or event order matters | State transition testing | Starting state, event, guard, next state, and observable action |
| Many parameters interact | Constrained pairwise or higher-strength selection | The required feasible tuples plus separately selected high-risk combinations |
| The contract leaves relevant behavior open | Exploratory charter or clarification | Scoped probe with a known invariant, or a question linked to the unknown result |

## Select input partitions and boundaries

- Partition by behavior at the requested interface. Consider omitted, `null`, empty, whitespace, malformed, and valid values where their handling may differ. Keep unrelated inputs valid so the result can be attributed to the chosen dimension.
- Record the comparison operator, unit, resolution, normalization or rounding order, and the layer applying the rule. Distinguish UTF-8 byte count from character count, raw file bytes from encoded payload size, and the local date from the instant and time zone used by the system.
- For two-value BVA, use the adjacent pair across each partition crossing. For three-value BVA, cover each identified partition endpoint and its nearest representable neighbors on both sides where they exist. Take the union and retain the mapping to the boundaries. Label a selected cutoff-neighbor check according to what it covers.
- For integer quantities accepted from `1` through `3`, the crossing pairs are `0/1` and `3/4`. Checking one neighbor on either side of each accepted cutoff gives `0, 1, 2, 3, 4`. Three-value BVA over the four partition endpoints `0, 1, 3, 4` adds `-1` and `5` if both are representable at the test interface.
- For a decimal step of `0.01` at an inclusive upper cutoff of `0.20`, try `0.19`, `0.20`, and `0.21` as cutoff checks. Check excess precision separately if rejection or rounding is specified. For expiry, use just before, exactly at, and just after at the approved clock resolution. Confirm the time reference and comparison before setting a verdict.

## Select interactions and state sequences

- In a decision table, mark a condition irrelevant only when varying it leaves every material outcome the same. Record infeasible combinations and why. If two rejection conditions can hold and precedence determines the response, include the combination and link any missing precedence rule to a question.
- For a stateful limit or retry, record the current state, event that increments or commits, triggering threshold, terminal state, and reset conditions. For a lock-on-fifth policy, derive the pre-trigger, fifth event, and post-lock cases from the documented counter scope and starting value. For cancellation or concurrent writes, use a controlled event to establish the order and assert the observable terminal state.
- For environment, role, locale, and dependency combinations, model constraints before selecting pairs or tuples. Confirm the actual tuple coverage before claiming it. Retain important multi-factor cases even when they are not selected by the generic combination set.
- Use defect history or an approved invariant to target exploratory checks. Record the input and starting state that makes an observed failure repeatable. Link newly discovered behavior to a source or clarification before setting a regression verdict.

## Worked example for attachment replacement

The fictional Attachment API contract §2 allows an Editor to replace an existing attachment with an ASCII `.txt` file of `1` through `8,388,608` raw bytes inclusive. `AC-A01` specifies `200` and the new bytes through the read endpoint. `AC-A02` specifies `422 / INVALID_SIZE` for an Editor with a zero-byte or oversized file and retention of the old attachment. `AC-A03` permits a Viewer to read and specifies `403` and retention for the Viewer submitting a valid file. The original and replacement fixture contents are distinct.

| Point and rule | Actor and exact input | Expected observation |
| --- | --- | --- |
| `BND-A01` · `AC-A02` | Editor, `0` bytes | `422 / INVALID_SIZE` and a fresh read returns the original bytes |
| `BND-A02` · `AC-A01` | Editor, `1` byte | `200` and a fresh read returns the replacement bytes |
| `BND-A03` · `AC-A01` | Editor, `8,388,608` bytes | `200` and a fresh read returns the replacement bytes |
| `BND-A04` · `AC-A02` | Editor, `8,388,609` bytes | `422 / INVALID_SIZE` and a fresh read returns the original bytes |
| `SCN-A05` · `AC-A03` | Viewer, `1` byte | `403` and a fresh read returns the original bytes |

Add `Q-01` for Viewer plus oversize when error precedence matters to the caller. Add `Q-02` for a lost response after commit if retry is in scope. Ask whether repeat replacement is supported and how its effect is observed. The five confirmed points can proceed while these questions are open. If the request is UI-only, use the approved user-facing feedback and read-back through the UI. Record any API-level outcome that the chosen test cannot judge.

For `ATT_004`, start with an independent fixture document containing known original bytes. Submit the `8,388,609`-byte file as Editor, check the API status and error code, then fetch the current attachment and compare the content to the original fixture. Restore the fixture after the test. A status-only case leaves the retention rule uncovered.

## Minimize and maintain the inventory

Map cases to selected points before merging them. Share setup or parameterize when each useful input keeps its own identity, expected outcome, and evidence. Keep cases separate when the primary result, transition, or required observation differs. Use a second UI or API case for the same rule only when it verifies a separate user interaction, interface obligation, or integration risk.

[Test case standard](case-standard.md) · [Quantity boundary matrix](../../qa-plan-testing/references/quantity/coverage.json) · [Testing sources](../../qa-plan-testing/references/research.md)
