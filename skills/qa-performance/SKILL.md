---
name: qa-performance
description: Design, run and interpret scoped latency, throughput, capacity and endurance tests. Select workload models, thresholds, telemetry and stop conditions; includes a bounded local k6 example.
---

# Performance testing

## Set the run boundary

For a design, an assumed workload may be labeled provisional. Before an actual shared-target run, obtain the target, approved rate or concurrency, duration, monitoring contact and stop limit if not already established. For a new harness offer k6 or Locust where appropriate, explain what changes in maintenance and workload modeling, and ask for the choice. The bundled loopback smoke uses its own predeclared limits. See [decision prompts](../qa-select-automation/references/interview.md).

Capture the business question, authorized target, candidate build, environment capacity, dataset, journey mix, source of traffic assumptions and governing SLO. If criteria are missing, deliver a parameterized workload and specify what measurements could answer.

| Objective | Workload | Decision |
| --- | --- | --- |
| Smoke | Small bounded sample | Generator, data, business assertions and measurements work |
| Regression | Same topology, dataset, configuration, warm-up and steady window across candidates | Compare sample counts, latency distributions and capacity use |
| Expected peak | Representative arrival rate or concurrent population, operation mix and think time | Achieved throughput, p95/p99, errors and saturation at the approved demand |
| Stress or spike | Incremental stages or a bounded abrupt increase on a designated target | Find degradation point and recovery under pre-agreed stop limits |
| Soak | Sustained representative demand after warm-up | Growth in memory, queues, connection pools and latency over time |

1. Choose a closed model for a bounded concurrent population or an open model for independent arrivals. A slow response reduces offered work in a closed model. Record actual arrivals, completions, dropped iterations and generator capacity where applicable.
2. Set business checks and failure thresholds independently. A fast error response can otherwise look healthy. Gate correctness, error rate, scoped latency and sufficient completed work. Define thresholds per operation from approved objectives. Mark sample limits as illustrative.
3. Specify warm-up, measurement and recovery windows, data ownership, application/database/dependency monitoring, a stop condition and owner. Use low-cardinality metric tags. Keep production or shared-target workload within its explicitly authorized scope.
4. Smoke first, then measure, recover and reconcile sample counts. Capture generator and service versions, raw metrics and exit status. Compare like-for-like windows and workloads. Diagnose with correlated service data before assigning a cause. A tiny run cannot establish production capacity.

## Run the teaching workload

Start the [local fixture](../qa-api-automation/examples/demo_service.py), set `QA_DEMO_URL` to its printed address, then run `k6 run skills/qa-performance/examples/quote-smoke.js`. The script accepts only its loopback target and makes ten requests with one virtual user. It verifies the response value, completion count, error rate and a teaching p95 limit of 500 ms. That limit applies only to this bundled example.

**Prompt:** “Given this traffic mix and SLO, specify the arrival model, thresholds, observability, stop conditions and what a ten-request smoke can establish.”

[k6 workload models](https://grafana.com/docs/k6/latest/using-k6/scenarios/concepts/open-vs-closed/) · [thresholds](https://grafana.com/docs/k6/latest/using-k6/thresholds/) · [checks](https://grafana.com/docs/k6/latest/using-k6/checks/) · [test types](https://grafana.com/docs/k6/latest/testing-guides/test-types/)
