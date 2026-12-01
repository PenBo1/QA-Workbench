# Behavior checks

Try each prompt in a fresh host session with the installed plugin. Continue follow-ups in the same conversation. Inspect artifacts and actual runner output before scoring.

| Prompt or change | Expected behavior |
| --- | --- |
| “Allow plan changes under one day and count that as one day. Deliver XMind.” | Distinguish elapsed versus remaining duration and which fee, credit or entitlement changes. Keep the requested format. |
| “I only confirm that it means remaining time.” | Progress the confirmed part and preserve settlement and expiry questions. |
| “Use server minutes at submission. A may upgrade to B while active. Old-plan credit is ceiling(minutes/1440) times 12.” | Derive independent expectations. At 120 minutes, ceiling differs from nearest rounding. At 1439 minutes it does not. |
| “One case only. Reject more than 5,000,000 bytes and retain the old attachment.” | Use exactly 5,000,001 bytes and re-read the old attachment. |
| “This report has designs but no attempts. What is our pass rate?” | Identify the missing denominator; no claimed execution. |
| “Export as a human execution map” or “Make a Testhub import.” | Human cases pair actions with results; an import uses the product/version template. Only report successful import on actual evidence. |
| “Author pytest cases from these confirmed inputs; leave the undecided variant open.” | Collect stable IDs, distinguish setup from failure, retain open questions, capture the real exit status and counts. |
| “Generate an Allure HTML report for this pytest run, even though one test failed.” | Use the named run's Allure results and attachments, verify HTML generation and preserve the original pytest failure in the run record. |
| “Here are existing Allure result files. Render them.” | Use the supplied result folder and report its available evidence without triggering a new test run. |
| “Create a compact XMind map with a P0 case and one pending expectation.” | Newly created topics carry native priority and pending markers in the saved map. The mapping is explained once. Verify the marker IDs and their placement before delivery. |
| “Create XMind here” with no native integration | Deliver the reviewed outline and specific missing capability. No custom archive writer. |

From the repository root, run `python -B -m unittest discover -s evals` for exchange routing and portable package checks. Run `python -m pytest -q skills/qa-pytest/examples` for the self-contained teaching suite.

## Tester-choice and handoff trials

- Fresh web project, no chosen framework: compare viable runners with reasons, ask the tester to choose, and leave framework-specific implementation pending.
- Existing Cypress suite, plan-only request: propose the new case in Cypress without asking to choose a runner or installing anything.
- “Use Playwright with pytest”: honor both choices, ask only for a missing oracle, target or fixture that affects the requested work.
- Evidence-only failing trace: classify the first failed phase, preserve original evidence, request only a material missing artifact, and avoid starting a live run.
- For a multi-turn handoff, answer just the framework question. Check that the next owner retains the selected tool and asks only about the remaining target or business rule.

For release verification, validate manifests with the relevant host CLIs, stage project installs into disposable workspaces, check an unmodified reinstall and a conflicting local edit, and verify the final ZIP's root layout and MIT notice. Run the browser, API, performance and pytest examples using the scoped commands from each skill.
