---
name: qa-api-automation
description: Design and automate API contract, lifecycle and integration checks, including response semantics, persisted effects, documented errors and asynchronous completion.
---

# API automation

## Choose the contract and harness

When a request spans API versions, ask which contract and consumer govern the verdict. For authoring, reuse the maintained runner. If the project has none, offer choices the team can actually maintain (e.g. a Python HTTP suite or an existing collection in CI) and ask which artifact they need before choosing one. For a live write, confirm the target and fixture if unknown. Use [tool selection and tester confirmation](../qa-select-automation/SKILL.md).

Read the approved contract, consumer use case, environment, supported version and expected business result. Define what is real: handler, service plus test database, consumer stub, provider sandbox, or full integration. Track operation and case IDs.

| Contract surface | Test data | Observable result |
| --- | --- | --- |
| Request boundary | Missing, null, malformed, minimum, exact limit and adjacent valid or invalid inputs, as specified | Exact status and documented domain error, plus retained state when promised |
| Response | Required properties, documented types and units, multiple supported representations | Validate schema and independently calculated business values |
| Write lifecycle | Create or change a uniquely identifiable record | Read via the returned ID and compare saved state and monetary or entitlement side effects |
| Collection | Seed empty and multi-page results with known ordering | Reconcile IDs across pages, filters and cursor boundaries |
| Repeat or conflict | Execute ordinary supported repeat requests or controlled writes to a disposable record | Compare record count, state and version to the documented idempotency or concurrency rule |
| Async workflow | Capture accepted request, correlation ID and terminal event | Verify final state within the documented window; report timeouts separately |

Keep unrelated fields valid when isolating one condition. Use bounded client timeouts and check status before parsing a success payload. Keep credentials out of payload recordings. If error precedence, time windows or retry semantics are unspecified, preserve the question and test the confirmed cases. Reuse approved fixture/cleanup surfaces and scoped data. Report exact request class, candidate, observed response and durable effects.

## Run the example

Start `python skills/qa-api-automation/examples/demo_service.py`. Set `QA_DEMO_URL` to its printed address, then run `python -m pytest -q skills/qa-api-automation/examples/test_orders_api.py` with requests installed. The isolated fixture accepts whole minutes from 1 through 10080. Three scenarios check creation and independent GET; three rejected payloads verify the specific error. A separate request checks that a duplicate blank query parameter is rejected. Stop the process to discard its in-memory orders.

**Prompt:** “Turn this operation into a create/read test. Select an input that exposes wrong rounding and a negative input with a specified error.”

[OpenAPI](https://spec.openapis.org/oas/latest.html) · [RFC 9110 HTTP semantics](https://www.rfc-editor.org/rfc/rfc9110) · [Requests timeouts](https://requests.readthedocs.io/en/latest/user/quickstart/#timeouts)
