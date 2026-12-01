---
name: qa-file-defect
description: Turn a reported anomaly or failed test into a reproducible defect draft, propose evidence-based severity and fix priority, or prepare verification and closure. Use when a tester needs a ticket or triage-ready report.
---

# Draft and track a defect

Use for a ticket or triage handoff. If the requester first needs to isolate what failed, use [failure diagnosis](../qa-diagnose-failure/SKILL.md). A confirmed technical cause is helpful but is not a prerequisite to record a real observation.

1. Gather the affected module or customer journey, build, environment, starting state, trigger, actual observation, expected result and its source. Reuse evidence already available. Ask for the one missing detail that would let the developer distinguish this issue from a neighboring failure. For intermittent cases give attempts/occurrences, time and data; report observed behavior even when not yet reproducible on demand.
2. Write the title as **[Module] [Feature or condition] Observable failure**. Include a version only if it narrows the issue. Put short, ordered reproduction actions or a link to a stable executable case and fixture in the body. Record a reproduction rate such as 2/5 only when actually observed. Include sanitized logs, images or traces when they identify the affected record or step.
3. Separate the impact from the scheduling decision. Use the destination tracker's approved scale; otherwise use the [research-backed default profile](references/triage.md). Explain the impact, affected group, workaround and release timing. Mark the priority provisional if the responsible owner has not confirmed it.
4. Use the [draft template](references/template.md) in the tester's language. Include source case/run and proposed routing component when known. Preserve unknown owner, iteration or environment explicitly instead of guessing. A QA blocker caused by a missing fixture belongs in run readiness until there is a product discrepancy.
5. Draft locally by default. Sending a ticket or changing tracker state requires the user's requested destination and action. Preserve first failure and later retest separately; after a fix, verify the original observation and relevant regression on the target candidate. Record close, reopen or defer with the decision owner, reason and evidence.

**Example:** [Billing] [Upgrade with two hours remaining] Final order credits 1.00 instead of 12.00. A success notification establishes submission; the credit line on the same order establishes the discrepancy. Scope is the observed build and one tested account until further evidence is available.
