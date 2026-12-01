# Assisting a tester with browser automation

## Start with the help they need

| What the tester brings | First useful action | Ask only for the missing decision |
| --- | --- | --- |
| One sentence or an unlabelled screenshot | Describe the observed controls and draft a neutral journey with a possible checkpoint. Mark unobserved states as hypotheses. | “After you click Save, where can you see the saved change again?” |
| A new web project | Identify user role, start state, trigger and visible outcome. Present viable frameworks with reasons. | “Would you prefer Playwright Test in TypeScript, Playwright with pytest for Python fixtures, or another team runner? Which should I implement?” |
| An existing suite needing one flow | Inspect a neighboring test, fixtures, config and CI selector. Follow the maintained convention. | Ask about the acceptance oracle or test account only if missing. |
| A nontechnical tester who knows the workflow | Ask them to describe the starting screen, one action, and how they know it worked. Convert those observations into stable selectors and assertions. | “For this order, what distinguishes a completed purchase from a submitted request?” |
| An existing failing test | Read the first failed assertion, trace and candidate. Separate readiness, wrong locator, bad fixture and a product regression. | “Can you supply the failed test ID and first trace from that run?” |
| A request to learn rather than implement | Walk through one representative test; explain what each selector and assertion proves. Let the learner choose a contrasting variant. | “Would you like a guided explanation, a runnable first case, or a review of your attempt?” |

## Walk through one case

Example: a test account on plan A may upgrade to B. The test should establish both visible feedback and the business outcome.

1. **Prepare together.** Identify a disposable account and environment, initial plan, known input, and a reset. If authentication is required, use the project's test session or a secret reference. A screenshot can establish a label, but cannot establish saved state or a network contract.
2. **Observe before recording.** Inspect the rendered accessibility tree or DOM. Identify a named control, region and expected status. A recording tool can capture a candidate journey; review its locators, remove incidental clicks, and add an independent assertion.
3. **Execute a thin slice in the chosen runner.** Fill the documented input, submit and wait for the user-visible result. If persistence is required, reload or revisit the specific record through a supported UI. Re-query the same order for eventual completion if the contract calls for it. Explain why waiting a fixed number of seconds gives a weak verdict.
4. **Show the tester what failed.** Provide the exact test name/command, build, browser and first failed checkpoint. For a locator matching multiple buttons, scope to the row or form. For a success message with a wrong total, preserve the order ID and compare against final settlement. For an intercepted failure-response test, identify the mocked boundary.
5. **Add variants with the tester.** Ask which browsers, viewports and input modes are supported only when the answer changes coverage. A narrow viewport or emulated device is not proof of native behavior. For keyboard flow check focus and activation, then read observable feedback; for validation verify the business state stayed unchanged if the contract requires it.
6. **Hand over a repeatable run.** State runtime/dependencies, how to start the test service, how to supply sanctioned test data, the single command or runner selection, evidence location and cleanup. Describe what actually ran and what remains blocked. Keep unexecuted cross-browser checks visible.

## Recovery choices

- **No reachable test environment:** provide manual steps, fixtures and executable code if the framework was chosen. Specify the URL/build or test account required for a real run.
- **User cannot provide the DOM:** draft role/label suggestions explicitly as provisional, then verify them against the running page before claiming an automated pass.
- **Flaky test:** retain the first attempt. Compare the transition before the first failed assertion with the declared readiness condition. Repeat one controlled variable at a time.
- **CI-only failure:** compare browser build, viewport, locale, storage state and fixture lifetime; capture a sanitized first-failure trace. A retry that passes does not erase the initial failure.
- **Persistent misunderstanding:** give the tester a small contradictory example and ask which observable result should count as a pass; then update the same case ID.

[Playwright code generation](https://playwright.dev/docs/codegen) · [locator guidance](https://playwright.dev/docs/locators) · [trace viewer](https://playwright.dev/docs/trace-viewer) · [Cypress retry behavior](https://docs.cypress.io/app/core-concepts/retry-ability)
