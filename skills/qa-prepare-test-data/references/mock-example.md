# Controlled dependency retry example

This fixture models a fictional order summary contract. The approved example rule `AC-ORDER-06` says the consumer offers retry once after a documented temporary response. The consumer displays the current order summary after a user retry. The example fixes identity and makes release of each mocked response explicit.

```yaml
id: MOCK-01
source: Example order summary contract, revision 1, AC-ORDER-06
replaces: GET /api/demo/orders/demo-order-01
case_ids: [ORDER_006]
fixture_id: DATA-06
precondition: Use an independent test namespace with one visible synthetic order.
request_match:
  method: GET
  path: /api/demo/orders/demo-order-01
sequence:
  - after: Initial summary request matched
    status: 503
    json: {code: TEMPORARY_UNAVAILABLE}
  - after: User activates the enabled Retry control
    status: 200
    json: {id: demo-order-01, status: open}
extra_matches: Record as an unexpected test event.
other_requests: Follow the fixture's explicit unmatched-request policy.
cleanup: Remove the handler, release outstanding events, and delete the synthetic namespace.
```

Test evidence ties the initial request and retry request to the same synthetic order, checks the expected matching count and order, then observes the displayed current summary. The mock tests the consumer's behavior under a specific service contract. Live service recovery and service latency require their own evidence when in scope. Keep telemetry and credentials outside fixture files.
