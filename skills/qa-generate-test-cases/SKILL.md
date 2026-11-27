---
name: qa-generate-test-cases
description: Design, review, or revise traceable test cases from requirements, API contracts, UI designs, or defects. Derive boundary values, verify coverage and expected outcomes, and export cases in the requested format.
---

# QA · Generate Test Cases

Generate cases from the confirmed scope. Review supplied cases with findings ranked by impact. For a revision, compare the previous requirements and inventory with the requested change, then show the resulting case changes. A small feature can use one table for cases, source links, and gaps.

## Confirm the delivery format

- For a new or revised case deliverable, honor any format already requested, agreed, or required by the project. Skip the format question for review-only work.
- When the format is open, ask once near the start in the user's language. For example, “你希望用什么格式交付测试用例？默认是 Xmind（`.xmind`），也可以选 Excel、Markdown 或 YAML。” Use the host's question control if available or ask in a normal reply. Work on the cases while the format decision is pending when the host allows it.
- Use a local `.xmind` when the user accepts the default, delegates the choice, or the workflow is non-interactive. When an interactive question is pending, use the user's answer before format-specific export. Treat a cloud Xmind map as a separate destination the user can request.

## Design the cases

1. **Find the acceptance basis.** Identify the changed behavior, supported surfaces, actors, and source revision. Record each independently checkable rule with its precondition, trigger, predicate, observable result, and required side effects. Use a PRD for approved business behavior, the contract for API details, and approved designs for UI states and interaction. Record disagreements and material missing decisions as `Q-xx` with the affected test points. Ask for the specific result that changes the verdict and continue with independent confirmed rules. Capture missing fixtures or access as execution prerequisites when the expected result is known. Use [test planning](../qa-plan-testing/SKILL.md) when the scope itself needs work.
2. **Brainstorm from a known-good path.** Change one condition first to isolate the rule. Consider data and thresholds, roles and ownership, starting state, event order, retry and recovery, dependency failures, and supported environment differences relevant to the change. Select tests by the behavior or risk they distinguish. Add targeted combinations when interacting conditions can change the outcome. For a boundary, write down the unit, representable increment, inclusivity, normalization, and expected result on each side. The [test design guide](references/test-design.md) includes a worked example and selection techniques.
3. **Write a repeatable case.** Give it a stable ID, priority, and title in `Scenario → Action → Observable result` form. Include the rule reference, setup, exact values or fixture IDs, ordered steps, and an observation with the expected value or state and where and when to check it. For a rejection, check any contractually required retention or absence of side effects. A save confirmation can verify feedback. Reopening the record can verify what was saved. Include reset or cleanup when the case changes shared state. Keep a separate identifiable variant for each input or environment that requires its own verdict.
4. **Review in both directions.** Trace every selected rule and test point to an adequate case or a named gap, and every case to its governing rule or risk. Check whether a broken implementation could pass the stated assertions. Compare alternatives that differ only in data, and retain variants that exercise a distinct partition, transition, or documented risk. Keep unresolved expectations in the question list or an explicitly pending outline. Use the [case standard](references/case-standard.md) for findings and revision decisions and the [coverage checker](references/coverage-format.md) for structured links.

## Deliver the requested format

- For a case design, return a readable case inventory with scope, material gaps, and `Not run` execution status. For a review, name the affected rule and case, what the case would miss, and the smallest useful correction. Mention execution results only when the request includes that work and there is evidence for it.
- For exports, keep the [structured case plan](references/input-format.md) as the baseline. Use [case exchange](references/exchange.md) for Markdown, Excel, or direct YAML. Check case IDs, order, inputs, assertions, and pending status in the chosen output.

## Export Xmind

Follow the [Xmind export guide](references/xmind-export.md). Use an existing suitable CLI for a local file or MCP for an authorized cloud map. If the integration is missing, unconfigured, fails, or cannot produce a verified file, run `scripts/case_exchange.py plan-to-xmind` on the reviewed case plan and deliver the resulting local `.xmind`. This fallback only needs Python 3.9+ and runs offline. If the user requested a cloud map, report its status separately and respect any cloud-only requirement. Provide setup instructions when the user requests setup.
