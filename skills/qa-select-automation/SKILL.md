---
name: qa-select-automation
description: Help a tester choose a UI framework, API harness, load tool, or test layer for a new project, competing stacks, or a requested migration. Compare viable options and obtain the tester's choice before implementation.
---

# Choose an automation approach

Use this for “Which framework should we use?”, greenfield automation or conflicting stacks. A direct skill invocation for UI, API or load testing can reuse this procedure inline. Business-rule clarification belongs to planning.

1. **Find the existing decision.** Read the request, lockfiles, runner configuration, neighboring tests and CI invocation. The evidence is an actual suite used for the relevant target. A transitive dependency, an abandoned sample or this plugin's Playwright example does not pick a framework. Honor a named choice. If the request conflicts with the maintained suite, ask whether this is a migration, a parallel experiment or an extension.
2. **Establish the deciding constraint.** Determine target (browser, native app, API or load), language/CI, supported browsers or devices, real versus simulated dependencies, existing accounts and desired deliverable. Ask only for facts that distinguish viable options. A browser choice alone does not select TypeScript or Python.
3. **Present options and ask.** In a new UI project with no framework, give two or three viable candidates, the reason each fits, any material trade-off, and a direct question asking the tester to pick. Always offer this choice for greenfield UI unless the user already selected a tool or explicitly delegated the decision. Use the host's question control when available and plain chat otherwise. A recommendation or a preselected option is not an answer.
4. **Work on independent items.** While awaiting a decision, produce framework-neutral scenarios, fixtures and the checks both implementations would need. Hold framework-specific code, installs and scaffolding until the tester chooses. If they request only a comparison, deliver the comparison. If they delegate, select a justified option and record the deciding fact.
5. **Act on the answer.** Capture the selected runner and language, target, scope (author only or run), observation point, open decisions and evidence path. Route to the [UI](../qa-ui-automation/SKILL.md), [API](../qa-api-automation/SKILL.md), [performance](../qa-performance/SKILL.md) or [pytest](../qa-pytest/SKILL.md) owner. If the choice is established, continue without requesting it again.

## Example decisions

| Evidence | Next action |
| --- | --- |
| Greenfield web product, Node and Python both supported | “Playwright Test/TypeScript gives a Node team browser projects and traces. Playwright with pytest reuses your Python fixtures and reporting. Which stack should I implement? If your team has a Selenium Grid requirement, I can compare that route.” |
| React component mounts are the objective; team uses Cypress | Explain the fit of Cypress component testing and ask only about the missing behavior or fixture. A request to extend the existing suite already selects it. |
| Native iOS/Android journey | Confirm real device versus simulator and platform support. Compare Appium cross-platform with the team's native UI test framework. Mobile browser emulation cannot prove native interactions. |
| Greenfield API regression | Compare the existing language's HTTP client/test runner with a maintained team collection runner. Ask which artifact the team will run in CI. |
| Throughput test with an unspecified workload | Compare k6 scenarios with Locust when custom Python user behavior matters. Ask about the workload and SLO independently of the harness. |
| User says “choose for me, do not ask” | Record a reversible implementation choice and rationale. Missing product verdicts remain explicit. |

[Playwright runners](https://playwright.dev/docs/library) · [Python test runner](https://playwright.dev/python/docs/test-runners) · [Cypress testing types](https://docs.cypress.io/app/core-concepts/testing-types) · [Selenium Grid](https://www.selenium.dev/documentation/grid/) · [Appium](https://appium.io/docs/en/latest/)
