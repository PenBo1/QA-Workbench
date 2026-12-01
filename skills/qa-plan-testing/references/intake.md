# From a request to a testable requirement

Use this when planning or when case design uncovers a decision that could reverse a verdict. Work in the requester's language. A short rule can fit in a few lines. A release with conflicting sources may need a decision log.

## Read what the tester already knows

Start with the exact clause and any supplied product documents, contract, design, examples, conversation and existing cases. Cite a location a reviewer can find. Keep the business terms the requester used. A build can show today's behavior. An acceptance criterion or an explicit product decision can establish the expected behavior.

| Source | Extract | Resolve when it changes the result |
| --- | --- | --- |
| Story / PRD | Actor, object, previous and new rule, trigger, eligible state, outcome, side effects | Which object or state does a qualifier describe? What changed relative to the old rule? |
| UI / prototype | Entry point, visible states, submitted action, confirmation and subsequent observation | Does the shown value govern settlement, or is it a preview? |
| API contract | Operation, field semantics, units, precision, allowed inputs, documented responses and durable effects | Which business outcomes are promised beyond the schema? |
| Issue / diff / old case | Observed defect, reproduction context, intended correction, shared paths, baseline IDs | Which behavior is intentional? Which source governs a conflict? |

For each distinct rule, extract `given → when → observable result`. Mark its source as quoted, confirmed in a reply, or open. Treat a proposed interpretation as a hypothesis. A synthetic value can make a fixture reproducible. A synthetic product policy cannot make a verdict authoritative. Keep missing environment access under setup when the expected result is already known.

## Ask a question that changes the design

1. Look for a pair of plausible readings that would produce **different verdicts on the same action**. Choose the most consequential unresolved decision first. Usually one question or a short batch of two or three is enough. Ask about a project detail only when it affects this deliverable.
2. Quote the ambiguous words. Give concrete alternatives or a miniature input that distinguishes them, allow another answer, and state which test depends on it. A person should be able to reply without knowing QA terminology. When the user already picked Xmind, a language, a case count, or a template, carry that choice forward.
3. Use the host's question control when available and appropriate, otherwise ask in the conversation. Continue writing whatever can already be judged. If nobody can answer, deliver an explicitly conditional draft with each affected outcome tied to `Q-xx`. Even when the user asks for immediate output, keep uncertainty visible in the artifact. A default selection or silence supplies no business decision.
4. When an answer arrives, capture the decision, its source, and affected IDs. Update the existing rules, cases, and export. Keep unrelated IDs stable. If the answer settles the question, carry on without asking for a second generic sign-off. When the requester explicitly wants to approve the design before export, show the scope and unresolved decisions for that review.

### Example exchange

> “Allow a plan change under one day and count it as one day for the customer.”

**Confirmed so far.** The request mentions eligibility and a calculation. Keep the XMind choice already made.

**Ask about the interval.** Is this time remaining or time used since purchase? Would an account bought two hours ago with 28 days left qualify?

**Ask about the result.** Does the day change old-plan credit, the upgrade charge, or entitlement duration? Can the owner provide one expected transaction?

Keep the measured interval, the unit used to measure it, and the destination of the calculated result distinct. For example, “remaining time or calendar day?” mixes two independent choices. First anchor the interval's endpoints, then collect its unit and measurement instant when testing a precise cutoff. For example, first verify whether the rule uses elapsed time or calendar dates. Ask about quote vs submit time only if a change between the two would affect the requested case. For a confirmation that only answers the first question, design the now-confirmed eligibility coverage and leave the settlement calculation linked to the second.

## Handoff

Pass the relevant rule ID and source, decision or question ID, scope and output already selected, exact inputs, expected observation, and missing setup to the next skill. A short example is `AC-01: owner confirmed remaining duration; Q-02: credit calculation pending; output: XMind in the requested language`. Omit fields with no bearing on the task. See the [case design example](../../qa-generate-test-cases/references/subday-example.md) for follow-up cases after a fictional answer.
