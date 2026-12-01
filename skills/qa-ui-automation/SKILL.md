---
name: qa-ui-automation
description: Help testers plan, author and troubleshoot browser UI journeys. For greenfield projects, present feasible frameworks with reasons and ask the tester to choose before writing or installing anything.
---

# Browser UI automation

## Choose the browser stack before authoring

For a new web project with no selected suite, the first reply must present feasible alternatives and end with an actual choice question, for example: “Playwright Test with TypeScript fits a Node CI pipeline; Playwright with pytest reuses Python fixtures. Which runner should I use?” Where appropriate offer a different framework, such as Cypress for component-heavy testing or Selenium for a required Grid. Do not select Playwright, even if the teaching example uses it. Wait for the answer before framework-specific code or installation. If the user named or delegated a tool, act on that decision. If the repository has a maintained suite, use its evidence; if several suites apply, ask which observation matters. See [stack selection](../qa-select-automation/SKILL.md).

Read the acceptance rule, intended user, starting session, supported browsers, existing suite and observable completion signal. Map each check to a stable case ID. Choose the few journeys whose customer interaction, layout, or client/server integration warrants a real browser.

| Stage | Practice | Evidence |
| --- | --- | --- |
| Setup | Use an isolated browser context, unique mutable record, known starting route and supported fixture. Reuse the project's runner and authentication setup. | Build, browser version, viewport and initial state |
| Interaction | Inspect the rendered UI. Prefer role with accessible name, label or an agreed test ID. Scope repeated controls to a row or region. | A user could perform the action using the specified input |
| Synchronization | Await the expected state using retrying assertions. For async work, wait for the terminal business result. | Changed visible text, enabled control, persisted item or documented error |
| Durability | Reopen the same record when persistence is promised. Use the transaction's identifier to distinguish stale data. | Saved state and the visible business value match |
| Failure | Capture the first trace, relevant screenshot, assertion and event. Investigate locator, fixture, dependency and product behavior separately. | Reproducible observation and scoped diagnosis |

Select an actual risk-changing browser, viewport, locale or input method. Check keyboard focus, reachable controls, error identification, loading and recovery where applicable. Separate a real service path from an explicitly intercepted dependency. A narrow viewport supplies responsive evidence; identify physical-device behavior still outstanding. Redact account and session information before sharing artifacts.

## Guide the tester

Use the [tester assistance playbook](references/tester-assistance.md) for guided authoring, intake from a screenshot, data setup, locator troubleshooting, CI handoff or review. Match the help to the requested outcome and the tester’s experience.

## Run the example

Start the [loopback service](../qa-api-automation/examples/demo_service.py). Set `QA_DEMO_URL` in the test shell to its printed URL. With pytest-playwright and a supported installed browser, run from the plugin root:

```sh
python -m pytest -q skills/qa-ui-automation/examples --browser chromium --tracing retain-on-failure
```

The [three cases](examples/test_plan_ui.py) cover keyboard submission, a narrow viewport with a distinct amount, and an intercepted 503. The first two hit the fixture server. The third establishes UI failure feedback. Stop the service after use.

**Prompt:** “Automate the supported upgrade journey. Pick a breakpoint and an error state that change the outcome. Show the business assertion and evidence for each.”

[Playwright locators](https://playwright.dev/python/docs/locators) · [assertions](https://playwright.dev/python/docs/test-assertions) · [isolation](https://playwright.dev/python/docs/browser-contexts) · [traces](https://playwright.dev/python/docs/trace-viewer)
