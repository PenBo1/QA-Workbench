---
name: qa-specialist-testing
description: Expand coverage using risk-triggered accessibility, mobile compatibility, localization, data migration, resilience, integration, privacy, observability and exploratory checks. Turn selected risks into executable charters.
---

# Risk-driven specialist testing

## Select the governing risk

Ask for the supported devices, accessibility target, migration window or reconciliation authority only when the affected risk needs it. If the baseline is unavailable, deliver a scoped exploratory charter and the observations needed to set a verdict. Delegate an implemented check to its UI, API, performance or pytest owner. See [decision prompts](../qa-select-automation/references/interview.md).

Identify the change, affected users and data, previous escapes, constraints and governing contract. Choose the techniques that could expose different failures. For each selected test, record the failure hypothesis, exact setup and action, observable invariant, evidence and any remaining gap. Use the [coverage matrix](references/coverage-matrix.md) to select and adapt a charter.

For a customer-facing form, follow the journey using keyboard and supported device configurations. For amounts and time windows, test units, representation and the decision instant. For durable records, check upgrades on historical data. For distributed changes, check final state, repeated events and reconciliation under the actual contract. Route implementation to the relevant UI, API, performance or pytest skill.

For a plan upgrade, a targeted set could include keyboard submission, a clock boundary, quote-to-settlement reconciliation, or a sanitized event check when telemetry changed. Ask who owns the expiry rule before judging a zero-minute case. Prioritize by impact, frequency and likelihood; name omitted high-risk environments and what coverage would add.

## Exploratory and release use

Time-box an exploratory session around a specific question. Start at a known-good state, vary a condition, log the first discrepancy, build, data, sequence and evidence. Convert repeatable observations to regression tests after the expected behavior is established. For a release, select core smoke, retest the original defect and include shared components or consumers affected by the fix.

**Prompt:** “Expand this story beyond its happy path. For each new technique, explain the distinct defect it could expose, how to observe it and the decision it supports.”

## Executable teaching examples

Run `python -m pytest -q skills/qa-specialist-testing/examples`. The [SQLite exercises](examples/test_migration_and_replay.py) test an old null/zero/positive data mix plus an existing new record across two migrations, and two replay sequences with exact IDs and a reconciled total. These local contracts illustrate the technique. Choose approved semantics and a realistic data snapshot before adapting them to a service.
