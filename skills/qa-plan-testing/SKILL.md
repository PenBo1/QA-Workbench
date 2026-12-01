---
name: qa-plan-testing
description: Clarify requirements, extract acceptance rules, plan risk-based coverage, or coordinate a multi-stage QA request.
---

# QA · Plan Testing

## Ask about acceptance authority

When two sources conflict, name the rule and give an input that would get opposite verdicts. Ask which source and revision govern the release, keep the competing outcome pending, and continue the independent coverage. Use [decision prompts](../qa-select-automation/references/interview.md) when the decision involves a tool or execution destination.

Use the requested deliverable and the available source material to size the work. For a small change, capture the scope, rules, risks, and open questions together. Use the [QA lifecycle](references/lifecycle.md) and [templates](references/templates.md) when the work spans several stages or a release decision.

## Start from the user's decision

For a short request, distinguish the requested artifact from the business rules that govern it. Read the material already supplied. Repeat the independently testable promises in the user's language, and identify the smallest example on which plausible readings disagree. Use the [clarification workflow](references/intake.md) for unresolved decisions and partial answers. When requirements and outcomes are already explicit, produce the requested plan directly. When the user also requested cases, carry the findings into case design during the same task.

## Understand and decompose the change

1. Identify the business outcome, affected actors, starting state, main journey, failure and recovery paths, scope exclusions, and affected consumers or dependencies. Record the governing requirement, approved revision, and exact source locators. Compare conflicting sources and identify who can resolve them. Use observed behavior as evidence of what happened in its environment.
2. For each independently checkable outcome, write a rule with a stable ID, such as `AC-01`. Record the actor, starting state, trigger, guards and precedence, observable outcome, and relevant side effects or invariants. Preserve units, precision, normalization, time windows, and inclusive/exclusive thresholds. For an API, check the documented response and write effects. For a UI, identify the state transition and the source governing copy or interaction when those are in scope. For a fix, connect the failure condition and approved correction to the impacted surfaces.
3. When a missing answer changes scope, a test outcome, the data setup, or a gate, record a `Q-xx` with source, impact, and decision owner if known. Ask for the decisions needed to proceed with those checks. Continue with independent confirmed rules. When the expected behavior is established and access is missing, carry the gap into execution readiness.
4. Give each rule candidate test points such as the main journey, accepted and rejected partitions, state transitions, acting role, expected state after rejection, integration failures, recovery, or impact on older data. Report confirmed rules and unresolved scenarios in the handoff. See [source and clarification checks](references/intake.md).

## Plan coverage and readiness

- Prioritize by customer impact, blast radius, uncertainty, and likelihood. Tie each major risk to an approved rule or change, the chosen test layer, data and environment, a way to observe the result, and any remaining gap. Use the project's scoring and gate conventions when available.
- Choose the lightest layer that can prove each result. Select smoke, core flows, regression on shared components and consumers, and any applicable accessibility, platform, performance, migration, recovery, or dependency checks. For non-functional coverage, identify the approved workload, measurement, and threshold. Use the [test-type matrix](references/test-types.md) when the change spans several targets.
- For execution or release, record the candidate and environment, fixture and dependency readiness, responsible owners, required checks, evidence, and agreed exit criteria. Clarify rollout and recovery decisions when requested. If coverage is reduced, state the omission, consequence, and decision owner.

## Handoff

For multi-stage work, route by the requested deliverable using the [skill decision table](../qa-select-automation/references/routing.md). Pass the current rule and case IDs, confirmed choices, unresolved questions and intended output. A known runner or format is part of that handoff.

## Deliver

Return the confirmed scope and acceptance rules, risk-ranked test points or strategy, and open decisions. Add target, data needs, owners, and measurable entry/exit checks where relevant to the request. Use `requirement → rule → test point → case → run` to retain traceability as the work progresses. Hand confirmed rules to [case design](../qa-generate-test-cases/SKILL.md).

For example, a confirmed quantity range of `1..3` supports valid quantities, rejection on both sides of the range, and a check that rejection retains the previous quantity. If the expected duplicate-save outcome is unsourced, record the question against the duplicate-save test point. See the [worked quantity example](references/quantity/README.md).
