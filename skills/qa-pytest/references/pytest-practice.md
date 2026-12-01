# pytest practice and runbook

## Discover the project

Read the lockfile, test configuration, CI invocation and adjacent tests. Use the project wrapper if it sets up settings, services or environment variables. Select a package layout and import mode consistent with existing callers. Put project-wide fixtures in the nearest appropriate conftest.py. Avoid sys.path edits that hide a packaging error. [pytest integration practices](https://docs.pytest.org/en/stable/explanation/goodpractices.html)

## Fixtures and data

Give mutable records a fresh instance per test. Use tmp_path for isolated files, monkeypatch for a scoped external lookup, and injected time for boundaries. Patch the name looked up by the consumer. Put resource ownership, setup and teardown together. If setup can fail before yield, register cleanup immediately after acquisition or compose smaller fixtures. Reserve session scope for a deliberately shared resource with an isolation plan. [Fixtures](https://docs.pytest.org/en/stable/how-to/fixtures.html) and [monkeypatch](https://docs.pytest.org/en/stable/how-to/monkeypatch.html)

Use pytest.param with stable case IDs for independent input/expected rows. Keep inputs immutable or construct fresh mutable values in a fixture. Use pytest.raises for the documented exception and assert any promised retained state. Match exception text only when it is part of the contract. Include independently calculated outputs; calling the production formula again cannot reveal a formula error. [Parametrization](https://docs.pytest.org/en/stable/how-to/parametrize.html) and [assertions](https://docs.pytest.org/en/stable/how-to/assert.html)

## Execute and diagnose

| Task | Command pattern | What to record |
| --- | --- | --- |
| Verify discovery | `python -m pytest --collect-only -q path/to/tests` | Selected node IDs, count and collection errors |
| Run one variant | `python -m pytest -q 'tests/test_credit.py::test_credit[PKG-01]'` | Exact node ID and first failure |
| Explain exceptional outcomes | `python -m pytest -ra --tb=short path/to/tests` | Distinguish test-body failure from setup or teardown error |
| Feed CI or a report | `python -m pytest path/to/tests --junitxml=results.xml` | Process status, report path, case-level counts and environment |

Exit 1 normally indicates test failures; 2, 3 and 4 represent interruption, internal error and usage error. Exit 5 means no tests collected. Check the installed version for any additional codes. Record the process status before shell pipelines transform it. Skip with a real applicability reason. Track a confirmed known defect with a documented xfail condition and strict handling when an unexpected pass should fail the run. Preserve the initial result before trying a rerun. [Exit codes](https://docs.pytest.org/en/stable/reference/exit-codes.html) and [skip/xfail](https://docs.pytest.org/en/stable/how-to/skipping.html)

## Optional plugins

| Existing need | Integration | Decision before use |
| --- | --- | --- |
| Parallelize independent tests | [pytest-xdist](https://pytest-xdist.readthedocs.io/en/stable/how-to.html) | Isolate records and ports per run and worker. A session fixture may run once in each worker. Reproduce an ordering issue serially as well. |
| Exercise asyncio code | [pytest-asyncio](https://pytest-asyncio.readthedocs.io/en/stable/concepts.html) | Honor the project's strict or auto mode and loop scope. Await completion using a deterministic observable event. |
| Measure executed lines or branches | [pytest-cov](https://pytest-cov.readthedocs.io/en/latest/readme.html) | Use the project's source scope and agreed threshold. Review the assertions on changed behavior separately. |
| Browser journey under pytest | [Playwright pytest plugin](https://playwright.dev/python/docs/test-runners) | Use the requested browser environment, observable locators and business assertions. Keep the final order/state check when it matters. |

These integrations are optional and outside the offline teaching suite. Check the installed plugin list and project lockfile before proposing a dependency change.
