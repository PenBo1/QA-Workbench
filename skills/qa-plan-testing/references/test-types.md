# Test types and risk checklists

Pick areas relevant to the confirmed product, change and risk. Identify which observation channel is available before assigning an assertion. Keep the test level, quality attribute and design technique independently traceable.

| Test level | Typical question | Direct evidence |
| --- | --- | --- |
| Unit | Does one rule or pure state transition implement the contract? | Runner assertions for concrete values and effects |
| Component | Does a widget or service behave correctly with controlled inputs? | A rendered state, component output or controlled dependency interaction |
| Integration or contract | Do the parties exchange and handle the agreed data and errors? | Matched requests, validated responses, representative state or event observations |
| System or end-to-end | Does a critical journey work across its intended real boundaries? | User-visible completion and the relevant persisted or downstream result |
| Acceptance | Does the approved requirement hold in the agreed delivery context? | Source-linked evidence on the applicable build and environment |

## Select a strategy by change type

Classify the change by how failure could reach the user. Combine rows for changes that cross several layers. Record the risk, selected checks, authoritative observation point and units held by missing evidence in the plan.

| Change | Start with | Expand for material risks | Useful direct evidence |
| --- | --- | --- | --- |
| New feature or changed business rule | Core journey, actor and ownership, source-linked rule partitions and state transitions | Alternate and rejected paths, existing data, permissions, duplicate actions, and impacted upstream or downstream journeys | Observable business result and applicable read-back or events |
| UI or interaction change | Design states, controls, copy, keyboard flow and supported viewports | Existing navigation, back/refresh, accessibility criteria, localization, and relevant platform behavior | Rendered state and event, with a service or data assertion where the behavior crosses layers |
| API or shared service change | Contract diff, allow/deny policy, representative consumers, old and new request shapes | Compatibility, optional/null fields, ordering, deprecation, timeout, replay or idempotency where contracted | Status, error and schema checks, persisted effects and observed consumer behavior |
| Defect fix or refactor | Original affected condition and one unaffected control on a comparable target | Shared implementation, adjacent inputs, old records, flags and changed consumers | Comparable before/after runs tied to the issue, plus targeted regression |
| Schema migration or data change | Pre/post invariants, legacy fixtures, field mapping and repeat execution | Mixed-version reads/writes, interrupted migration, data integrity, and rehearsed recovery | Counts or scoped reconciliation, read-back, migration evidence and recovery observations |
| Integration or asynchronous change | Producer/consumer contract, completion event, correlation and timeout policy | Real sandbox integration, deterministic delayed or duplicate events, rejected replies, reconciliation and recovery windows | Matched events and final authoritative state, with real and simulated dependencies identified |
| Config, feature flag or rollout | Effective target config, default path, enabled and disabled cohorts | Upgrade order, older clients, staggered rollout, monitoring and recovery triggers | Deployment identity, scoped smoke results and monitored signals across the approved window |

For small changes, write down the selected row and its evidence in the test plan. For a complex journey such as a refund, map the consumer action, authoritative state, payment-provider response, order and ledger records, and recovery path. Prioritize independent value checks and reconciliation. Confirm the product's duplicate-handling rules before treating a repeated event as an approved verdict.

## UI, compatibility, localization, and accessibility

- For the actual page and role, inventory default, disabled, loading, empty, normal, validation, error, and recovery states. Check entry and exit route, retained state after back/refresh where in scope, order of actions, correct success/error feedback, and the downstream result. Use the approved design version and copy rules.
- Select platforms/versions, rendering engines, device classes, viewport sizes, input methods, and locale from the support matrix. Cover native and responsive changes where relevant. Parameterize cases when their expected behavior matches and identify any supported override as its own oracle.
- For accessibility criteria in scope, examine keyboard progression, visible focus, accessible names, screen-reader state changes, zoom and reflow, and color-independent meaning. Cite the team's target conformance level and version when making a compliance claim.
- For localized flows, check translated messages, missing locale fallback, date/time and decimal formatting, string expansion, and persistence of the chosen language. Confirm which output fields preserve the source value regardless of display.

## API, data, and asynchronous behavior

- Use the exact operation, method, request schema and response contract. Include accepted payloads, each relevant rejected class, pagination or sorting ties, empty responses, and dependency errors. Check status, schema, requested operation result, and persistence/effects when relevant. Cover approved behavior with allowed and denied roles using synthetic objects.
- For writes, confirm atomicity, duplicate handling, idempotency, retry semantics, and retained values based on the contract. For reads, verify identity/ownership, filtering, ordering, pagination, and consistency. Changes which apply across batches need explicit success/partial failure handling.
- For queued or event-driven features, name the observable milestones, wait window, correlation ID, and way to detect completion. Test important duplicate, late, out-of-order or recovery behavior with controlled timing and an approved oracle.
- For imports and exports, choose data shape, field mapping, encoding, count and size boundaries, empty data, mixed valid/invalid rows and repeated runs. Assert what applied, what stayed unchanged, how failed rows can be understood and whether the authorized export is complete.

## Permissions, privacy, and files

Use named, authorized roles and segregated test objects. Verify access policy through supported product actions and observation channels. Confirm both allowed activity and the specified rejection or data visibility. For features with redaction, retention and export policies, choose representative records with synthetic sensitive values and inspect permitted UI/API/log surfaces. Cover size, file type, naming, cancellation and reset in ordinary file workflows. Record blocked surface access as an evidence gap.

## Performance, reliability, and release changes

- Establish workload, baseline, environment, warmup, traffic/data profile, duration and evaluation windows. Use only approved latency percentiles, throughput, error rate, capacity, and resource budgets. Compare equivalent baselines, state sample counts, and retain representative evidence. Configure approved thresholds explicitly where the runner supports it.
- For weak networking, define latency or timeout state, when a disconnect occurs, and what the user should observe after reconnect. Verify success, expected retry/recovery or failure with the appropriate state-retention checks. Use approved failure injection and record substituted boundaries.
- For release changes, cover candidate versions and compatibility windows, feature flags, migrations, interrupted deployment, and rollback where in scope. Verify representative state before and after across the intended versions. Keep lower-environment observations labeled with their precise scope.

[Test planning and risk](lifecycle.md) · [Data, mocks, and evidence](../../qa-prepare-test-data/references/data-and-evidence.md)
