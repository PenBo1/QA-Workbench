# Writing XMind test cases

This is the QA Workbench convention for a human-executable map. A team's approved template takes precedence. A test-management importer has its own contract.

## Choose the reader and destination

| Reader | Question the map must answer | Form |
| --- | --- | --- |
| Product reviewer | Which rules are changing? Which outcomes still need a decision? | Requirement, risks, selected test points and open questions |
| Tester | With which account and data, what do I do, where do I look, and what result counts as a pass? | Identifiable cases, reproducible setup, ordered actions paired with observable outcomes |
| Test-management system | Which nodes become the case, preconditions, steps, expected results and priority? | Target product/version template, field mapping and an import trial when available |

For a request for cases, default to a human execution map. For a coverage brainstorm or review, match that depth. If the user wants an import and the platform is unclear, ask which product, version or example template governs parsing.

## Design and write

1. Read the source clause or product decision. Identify the actor, initial state, event, result, and where the result can be observed. Give open questions IDs. A provisional interpretation belongs on a visibly pending branch.
2. Select inputs by behavior. For ordered thresholds, establish the unit, resolution, comparison and evaluation instant before choosing values at and adjacent to a cutoff. Add an interior value that distinguishes the intended algorithm from a plausible defect. Apply permission, rejection, retry and recovery coverage where there is a relevant rule or risk. Traceability and boundary analysis are grounded in CTFL sections 1.4.4 and 4.2. [ISTQB CTFL syllabus](https://istqb.org/wp-content/uploads/2024/11/ISTQB_CTFL_Syllabus_v4.0.1.pdf)
3. Group by business capability and scenario. Give each independently judged case or parameter row a stable ID and priority. Keep the precise input, ordered action and its observation together under the case, or reference a named shared procedure. Write the observation point, time and exact value. Use notes for source and derivation. Keep the decisive pass/fail check visible.
4. Share a procedure when only its data changes. Each variant retains its ID, input, individual expected value and result. Split materially different action sequences or terminal states. Microsoft's manual case model pairs actions with expected results and supports shared steps and parameters. [Microsoft manual test case guide](https://learn.microsoft.com/en-us/azure/devops/test/create-test-cases?view=azure-devops)
5. Re-query the saved object when persistence matters. Compare the final line on the same order when checking settlement. For a required rejection, verify any specified retained state. A design stays marked Not run. Record actual values, evidence and verdict after execution.

## Compact four-level design

Use module → scenario group → case → action and result. The case title identifies the distinguishing condition. Write a short action and one observable result as sibling leaves. Add another checkpoint only when a separate failure could otherwise pass. For cases that use an existing baseline, say which field and baseline to compare.

```text
Plan change
  Old-plan credit
    PKG_002 | Two hours remaining
      1. Submit upgrade and open its order.
      Expect: Old-plan credit is 12.00.
```

Keep the exact value, unit and observation point where the tester can see them. Move calculations, setup times, evidence instructions and shared reset steps into notes. Reuse the user's language. Use the [starter map](../assets/case-template.xmind) for the visual treatment.

### Native markers

- Put one native priority marker on each case. Use 1 for P0, 2 for P1 and 3 for P2 by default. Show the mapping once in the legend when available, or in the module notes.
- Put a native yellow flag and the question ID on an unresolved expectation. Keep a short outcome or pending label readable in grayscale. A required rejection records expected behavior. Use execution markers only for observed run status.
- [Apply and verify the markers](xmind-export.md#apply-and-verify-native-markers) on the saved file.
- Keep written content free of emoji. Use a restrained theme with readable contrast. Native stickers or illustrations can identify a screen or state.
- In a machine-reconciled English map, use the literal prefixes `Expect:`, `Reject:`, and `Pending:` and the typed notes in the exchange guide. Human maps can use concise equivalent labels in the target language.

## Import profiles

- Yunxiao Testhub uses case-node prefixes. Its text and table modes map fields differently. In table mode, an expected result is a child of its numbered action. Match the selected mode. [Yunxiao import guide](https://www.alibabacloud.com/help/zh/yunxiao/user-guide/test-case)
- MeterSphere v3 provides a downloadable XMind template. For an authorized import, try a representative case with two actions and two expectations first. Inspect the resulting folder, priority and action/result pairing. State when only local structure and template mapping were verified. [MeterSphere case manual](https://metersphere.io/docs/v3.x/user_manual/test_case/test_case/)
- Xmind provides native structures, subtopics and labels. Use these to express priority or design state in a human map. Check whether the selected importer understands them. [Xmind structures](https://xmind.com/user-guide/structure-new) and [labels](https://xmind.com/user-guide/label-new)

## Review the result

Ask a tester unfamiliar with the story to locate setup, input, action, observable result and source for one case. Challenge a likely faulty implementation and name the checkpoint it would fail. Read the generated map back by ID, including pending decisions. Record platform import verification separately. ISO/IEC/IEEE 29119-3:2021 describes test documentation templates; the node conventions in this guide are a project choice. [ISO public abstract](https://www.iso.org/standard/79429.html)
