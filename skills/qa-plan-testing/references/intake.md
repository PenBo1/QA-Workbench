# Project intake and requirements clarification

Use this gate at the start of any QA stage, including a stand-alone case review, retest, mock design, and report. Establish working knowledge of the complete requested scope and the dependencies that can change its behavior. Determine which facts are necessary to make the requested deliverable correct. Apply deeper inspection to high-risk state changes, shared rules, and inconsistent sources.

## Build a testable baseline

| Area | Evidence to establish | A decision to ask about when unknown |
| --- | --- | --- |
| Product and task | Product purpose, users and roles, requested work and deliverable, release or target baseline, affected modules, included/excluded entry points | Which product and version? Is this a design, evidence review, or a live run? Where do permissions differ? |
| Business model | Entry and exit states, data ownership, action and rules, condition order, user-visible differences and side effects | What can a valid actor do? Which outcome proves it? What must stay unchanged on rejection? |
| Limits and timing | Inclusive/exclusive bounds, units, time basis, clocks, retry, counter scope, expiry, concurrency, state reset | Does a timeout count? Is the window per user, tenant, or device? What happens when two events race? |
| Interfaces and supported environments | Contracts and dependencies, feature flags, client/platform versions, localization, target accounts and data reset | Which dependency must be real? Which exact build and OS range are in scope? |
| Authority and evidence | Source title, revision, clause, API path, design frame, issue ID, observed build and channel | Which source wins when the design and API contract differ? Which evidence establishes completion? |
| Delivery and sign-off | Audience, required formats, test or report depth, environment permissions and decision owner | Which outputs and risks require approval? Which actual actions are in scope? |

Start with the records already available in the conversation, attachments, repository, or permitted project sources. Read the applicable product docs and conventions and trace the affected behavior into contracts, data/state, and tests when the repo is available. Link statements to concrete sources or to user decisions. Record observed implementation and observed runtime with their baseline. Record expected behavior with the approved requirements or owner's answer. A prototype, current behavior, a common industry value, and a sample in this plugin each have limited authority.

## Route by the source

| Input | Extract before designing | Typical unresolved decisions |
| --- | --- | --- |
| PRD, story, or acceptance notes | Business goal, actor, start state, main and alternative flows, limits, states after errors, impacted surfaces, explicit exclusions | What happens when the object already exists or the actor lacks permission? Who owns the state change? Which rules are authoritative? |
| OpenAPI or Swagger | Resolve referenced schemas and operation-level overrides. Inspect required vs. optional vs. nullable, values and formats, success and error schemas, role/scope rules, idempotency if defined, pagination, and side effects | Which responses are promised for particular invalid classes? Which business rules live outside the schema? How are eventual writes observed? |
| Design files, screenshots, or prototypes | Page/frame/version, component states, visible controls, empty/loading/disabled/error/success, copy, keyboard/focus, platform or responsive variants | What action triggers each state? Which text must match exactly? Which backend behaviors, devices, and screen widths are required? |
| Issue, defect, or diff | Build/environment, steps and data, actual vs. intended outcome, dependency and regression footprint, decision owner | Has the expected behavior been approved? Does the issue generalize to shared entry points? Which older build may be used for comparison? |
| Existing cases, map, or run | Revisions, IDs, run scope and status, observation channel, missing or stale evidence, task boundary | Do these records describe the intended version? Which counts are the reporting baseline? Are artifacts from mocks, offline checks, or the product? |

## Ask and wait

1. List every **material unresolved** issue after reading the sources. An issue is material when an answer could change the scope, expected behavior, scenarios, fixtures, execution, evidence, or decision. Include questions about the task itself as well as about the product. Avoid asking for facts already established in an authoritative source.
2. Ask the requester directly. Refer to the exact conflicting or incomplete source. Group related decisions into a small number of readable questions while retaining all material gaps. For a stakeholder decision, ask who owns it and request the answer through the requester. Record what the question controls and its ID.
3. Wait for the user's answer or explicit scope decision before the affected testing work. If product identity, overall deliverable, or governing acceptance scope is unclear, hold the full QA deliverable at intake. Continue independently confirmed work within the requested scope. Ask the requester if a material decision would change the deliverable or acceptance scope. Discovery, evidence gathering, and organizing the clarification ledger are intake work.
4. Apply each answer to the baseline, note the source and date, and identify impacted rules, cases, scripts, and reports. Reopen the gate when a change revises the governing input. When a user wants an exploratory or provisional design, agree on that scope and mark unresolved outcomes `Awaiting clarification` with a question ID. Treat those items as unadjudicated.

## Handoff record

```markdown
## Confirmed context
- Product and purpose
- Task and audience
- Acceptance authority and revision
- Included/excluded modules, actors, entry points, and platforms
- Workflow, important states, data, and dependencies
- Target build/environment and safe test data for execution, if applicable
- Agreed format, intended work, and approval authority

## Clarification ledger
| ID | Evidence locator | Exact question | Decision affected | Answer, source, and date | Status |
| --- | --- | --- | --- | --- | --- |
| Q-01 | Authentication PRD §4.2 | Do timeouts contribute to consecutive password failures? | Counter cases and weak-network setup | Pending | Open |

## Readiness
Awaiting clarification for the counter and weak-network scope.
```

For a request that asks “Generate test cases from these screens” with no product background, ask about joining the business flow, entry roles, supported platforms, and the authoritative expected responses. For “Review this existing English Xmind file for typography,” the map and audience typically provide the required scope. A verified formatting task can proceed from that baseline.
