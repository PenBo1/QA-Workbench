# Pytest engineering starter

A standalone QA project with unit, API-contract, service-integration, desktop web, mobile web and native application tests. The local target is a small HTTP order service with per-test in-memory state. The core suite needs Python 3.11+ and the test extra. Browser, native and Allure integrations have their own optional dependencies.

## First run

From this project directory, use a clean environment:

```sh
uv sync --locked --extra test
uv run --no-sync pytest --collect-only -q
uv run --no-sync pytest --junitxml=reports/core.xml --cov --cov-report=term-missing --cov-report=xml:reports/coverage.xml
```

Alternatively, create a virtual environment, activate it, and install the test extra:

```sh
python -m venv .venv
# POSIX: source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -e ".[test]"
python -m pytest
```

The uv route uses the checked-in lock. The pip route resolves the compatible dependency ranges in pyproject.toml. Choose one environment management route per checkout. When modifying dependencies, update pyproject.toml and uv.lock together and rerun the selected layers.

## What runs and where

| Layer | Starting command after setup | What the example proves |
| --- | --- | --- |
| Unit | `python -m pytest -m unit` | Whole-minute boundaries and rejected input with independently specified expected values |
| API | `python -m pytest -m api` | Actual HTTP status, content type, JSON fields, business value and documented error |
| Integration | `python -m pytest -m integration` | A real client submits two orders, then reads both IDs back from the local service with the correct individual amounts |
| Smoke | `python -m pytest -m smoke` | One unit, HTTP contract and client/service journey |
| Allure example | `python -m pytest tests/reporting --alluredir=reports/local-001/allure-results --allure-no-capture` | An HTTP order with Allure labels, business steps and a synthetic JSON attachment |
| Desktop web | `python -m pytest tests/web -k desktop --browser chromium` | Keyboard submission, focus and the visible final credit |
| Mobile web | `python -m pytest tests/web -k mobile --browser chromium` | Emulated touch, mobile viewport, reflow and the visible final credit |
| Native application | `python -m pytest tests/native --junitxml=reports/native.xml` | On the selected device/desktop, an accessible control changes the observed result from the specified initial value to the expected value |

Bare `python -m pytest` collects unit, API and integration tests. Select the web, native or reporting directory explicitly to include its examples. Supply multiple paths to combine runs. Missing optional packages or an unconfigured native target should surface as setup/collection errors when that layer is selected.

## Layout and conventions

- `src/qa_suite/` contains the installed Python package: a fictional pricing contract, disposable HTTP fixture and order client.
- `tests/unit/`, `tests/api/` and `tests/integration/` own distinct verdicts. Shared fixtures live in `tests/conftest.py`. Each service fixture binds an ephemeral loopback port and releases it after the test.
- `tests/web/` and `tests/native/` own user-visible observations. Keep locators close to their workflow; introduce a page/screen object when multiple scenarios reuse it.
- `config/` supplies sample native target and scenario profiles. Keep local overrides and run reports out of version control.
- `pyproject.toml` holds build metadata, extras, pytest paths, registered markers and coverage settings. Strict markers catch errors such as a misspelled `integration`. `--import-mode=importlib` and the installed package avoid path manipulation.
- `.github/workflows/tests.yml` runs core tests at the ends of the chosen Python matrix, runs Chromium separately, and adds an Allure job to manually dispatched runs. Native runs need an appropriate device host.

Keep one primary objective per test. Use stable IDs for meaningful parameter rows, a fresh fixture for mutable state and a documented independent oracle. A case with an undecided business outcome belongs in the design inventory until it can be judged. Add a real database fixture only for a contract that depends on that storage or a transaction.

## Allure report

Enable the optional adapter and use Node.js 22.18+ to render HTML with this pinned Allure Report 3 CLI. Use a new run directory such as `reports/local-002` on the next attempt. Each command below uses the directory for the same run.

```sh
uv sync --locked --extra test --extra allure
uv run --no-sync pytest tests/unit tests/api tests/integration tests/reporting --junitxml=reports/local-001/pytest.xml --alluredir=reports/local-001/allure-results --allure-no-capture
npx --yes allure@3.33.0 generate reports/local-001/allure-results --output reports/local-001/allure-report
npx --yes allure@3.33.0 open --host 127.0.0.1 reports/local-001/allure-report
```

If you use the pip virtual environment, install with `python -m pip install -e ".[test,allure]"` and run the same pytest arguments with `python -m pytest`.

Follow the Billing / Plan changes label to the example. Its steps show the order submission and read-back assertion. The Order summary attachment contains only the synthetic plan and credit. The pytest adapter can also collect existing unit, API, web or native tests without adding Allure-specific imports to each test. Include the optional dependencies and target setup for any selected web or native layer.

Keep the pytest exit status and JUnit output as run evidence. Generate HTML from any available results after a failed test run so the failing step and attachments are available. The workflow's manual Allure job uploads these three outputs as the `allure-evidence` artifact. Before sharing evidence, review test names, parameter values, exceptions and attachments for sensitive content. [Allure Pytest configuration](https://allurereport.org/docs/pytest-configuration/) · [Allure Report 3 installation](https://allurereport.org/docs/v3/install/)

## Web setup

```sh
uv sync --locked --extra test --extra web
uv run --no-sync playwright install chromium
uv run --no-sync pytest tests/web --browser chromium --tracing retain-on-failure --output=reports/browser --junitxml=reports/web.xml
```

To use installed Google Chrome, add `--browser-channel chrome` with Chromium. For WebKit, install that engine and select `--browser webkit`; the mobile case uses an iPhone profile for WebKit. In Chromium it uses Pixel 7. Emulation exercises a web browser; use the native layer for OS controls, application lifecycle and actual hardware behavior.

## Native mobile and desktop setup

1. Run `uv sync --locked --extra test --extra native` in this project. On the host controlling the device, start an Appium server with a driver compatible with its version and an accessible test application.
2. Copy the matching `config/*.example.json` to an ignored `*.local.json`. Set the actual app/application ID, device and real accessibility IDs for the button and result element. Inspect the target to confirm which attribute exposes the result text. Select a repeatable start state; externally reset it before another attempt if the app persists the result.
3. Set `QA_NATIVE_PROFILE` to the local file and `QA_APPIUM_URL` to the server (default `http://127.0.0.1:4723`). A remote app path refers to the server host. Keep credentials in the team's secret store and out of profiles or shared artifacts.
4. Run the native command from the table. For each target, use a separate profile and report file. The fixture quits the created session even on an assertion failure. The test synchronizes on an observable before/action/after state.

| Profile | Driver / host | Replace |
| --- | --- | --- |
| `config/android.example.json` | UiAutomator2, Android SDK and connected Android device/emulator | Device ID, APK path, accessibility IDs and text |
| `config/ios.example.json` | XCUITest, macOS with Xcode and an iOS simulator or provisioned device | Device ID, installed bundle ID, accessibility IDs and label |
| `config/windows.example.json` | WinCore driver on a Windows host | Installed application path or application ID, AutomationIds and readable attribute |
| `config/macos.example.json` | Mac2 driver on a compatible Mac/Xcode host | Installed bundle ID, Accessibility identifiers and rendered attribute |

```sh
# POSIX example, from the project root
export QA_NATIVE_PROFILE=config/android.local.json
export QA_APPIUM_URL=http://127.0.0.1:4723
uv run --no-sync pytest tests/native --junitxml=reports/android.xml
```

In PowerShell, set `$env:QA_NATIVE_PROFILE = "config/windows.local.json"` and use the same pytest command. An app's published accessible identifiers and actual device are needed to establish a product verdict.

## Adapting and diagnosing

Replace the teaching contract and target with approved product rules. Use the appropriate layer to check the outcome: the API response for a contract, a fresh read through the client for integration, or visible feedback for a UI. Reuse a team's existing package manager, CI and browser suite when integrating into an established repo. New UI stacks should be chosen by the tester or explicitly delegated before installation.

Use `python -m pytest -ra --tb=short` for the first failure and run its node ID in isolation. For example, run `python -m pytest 'tests/unit/test_pricing.py::test_old_plan_credit[CREDIT-02-two-hours]'`. Exit 5 indicates empty selection. JUnit reports describe collected attempts; unselected layers have no run evidence. Review traces and reports for sensitive data before sharing them.
