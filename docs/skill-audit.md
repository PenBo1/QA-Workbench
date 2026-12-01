# Skill audit and ownership

This audit covers all fourteen skills in QA Workbench. Use the [decision table](../skills/qa-select-automation/references/routing.md) to select a skill at runtime.

| Original entry | Decision | Change and the failure it addresses |
| --- | --- | --- |
| Plan testing | Keep and narrow | Removed repeated implementation routing; now owns acceptance authority and coverage only. |
| Generate test cases | Keep | Added reader versus importer choice and linked pending rule decisions; a format alone does not determine a platform schema. |
| Prepare test data | Keep | Added tenant, isolation, real/stub and reset prompts before provision. Specification-only work remains useful immediately. |
| Execute tests | Keep and narrow | Removed duplicated tool-selection and implementation instructions. Preserve planned-run, retest and release verification responsibilities. |
| Report test results | Keep | Clarify candidate and denominator before metrics; hand diagnosis to its own owner. |
| Pytest | Keep | Separate an explicit runner request from an unselected greenfield browser stack. Preserve the confirmed runner at handoff. |
| UI automation | Keep | Make candidate comparison and tester choice explicit before scaffolding. The bundled Playwright example no longer implicitly decides. |
| API automation | Keep | Resolve contract version, consumer and team execution format before designing a new harness. |
| Performance | Keep | Ask which workload, thresholds, target and stop limits govern a real run; retain a bounded loopback-only teaching example. |
| Specialist testing | Keep | Ask only about the authority behind the selected risk. Use a charter while judgments remain open. |
| Select automation | Add | Greenfield selection or migration is a genuine deliverable independent of implementing an existing suite. |
| Diagnose failure | Add | An existing failure, trace or inconsistent retry calls for a first-divergence analysis and discriminating experiment independent of a new execution run. |
| File defect | Add | A tracker-ready report, severity, urgency and closure decision need distinct fields and ownership beyond diagnosing an attempt. |
| [Allure reporting](../skills/qa-allure-report/SKILL.md) | Add | Owns pytest adapter setup, result collection, HTML generation and artifact retention. The general reporting skill owns conclusions about coverage and release readiness. |

XMind continues as a case-design output through official tooling. Browser libraries are options within the tool-selection workflow.
