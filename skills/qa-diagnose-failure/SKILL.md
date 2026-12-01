---
name: qa-diagnose-failure
description: Triage an existing failing or flaky test, conflicting results, or a CI failure from logs, traces or reports. Isolate the failure phase, preserve evidence and define the smallest discriminating follow-up.
---

# Diagnose a failure

Start here when the deliverable is an explanation, defect record or next diagnostic experiment. For an ordinary planned run, use execution. For a pytest implementation fix, hand the verified diagnosis to the pytest owner.

1. Capture the first failing attempt, test ID, build, environment, runner and exact expected/actual evidence. Ask for the smallest missing artifact that changes classification. If only a screenshot or an aggregate failure count exists, identify what it proves and request the failed node or command output.
2. Locate the first divergence: collection, fixture setup, business action, product assertion, cleanup, or report aggregation. Inspect the stack frame/event for that phase. A request timeout or a fixture error before submission provides no evidence about the business assertion.
3. Write a competing explanation and a discriminating observation. For example, a success banner with an old order amount can indicate a stale view or incorrect settlement. Re-query the same order ID on the same build to separate them. For a flaky test, isolate order, time, data ownership or dependency behavior one variable at a time.
4. Preserve the original evidence and ask for the appropriate target before any rerun if authority or environment is unknown. Avoid replacing the first failure with a later pass. If investigation is evidence-only, return findings without touching code, tracker or target.
5. Deliver the failed phase, grounded observation, impact, confidence, evidence location and next action. Route a reportable discrepancy with replay data, expected rule and affected scope to [defect reporting](../qa-file-defect/SKILL.md). Send candidate fixes to [execution](../qa-execute-tests/SKILL.md) for retest and run evidence to [reporting](../qa-report-test-results/SKILL.md).

Example: if a pytest session fails during database provisioning, report a setup error and blocked business check. Offer a fixture read-back on the specified candidate. A release recommendation requires the governing criteria and additional evidence from the report owner.
