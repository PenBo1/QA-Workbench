---
name: qa-allure-report
description: Instrument pytest with allure-pytest and generate or inspect Allure HTML reports. Use for Allure test steps, labels, redacted evidence attachments, retries, history, or CI report artifacts.
---

# QA · Allure Reports

## Identify the output and inputs

Use the project's Python environment, dependency lock, Allure CLI major version and CI conventions. If the user provides an Allure results directory, render and inspect it directly. If they provide a rendered report, inspect it. Ask for the pytest test selection, candidate or environment only when a missing choice changes which run the report represents. Route release and completion summaries to the [test results reporting skill](../qa-report-test-results/SKILL.md).

The pytest project template includes an optional Allure extra and an executable example. [Pytest project template](../qa-pytest/assets/pytest-project/README.md)

Follow the setup, instrumentation and CI instructions for the selected workflow. [Allure workflow and examples](references/pytest-allure.md)

## Produce and verify the report

1. **Instrument useful checkpoints.** Name each step after a meaningful test action or assertion. Apply the project's existing feature, story and severity labels. Keep pytest parameter IDs stable and attach targeted evidence with its media type. Attach allowlisted fields or synthetic data. Filter secrets and personal data from parameters, captured logs, screenshots and failure messages before the adapter writes them.
2. **Run into a fresh destination.** Use the normal pytest command with `--alluredir` under a unique run directory. Keep the original command, pytest exit code, JUnit and first failed attempt. Record the build or commit, environment and selected test layers. For browser or device runs, identify the browser or physical target and distinguish emulation from physical tests.
3. **Generate and inspect.** Use the official Allure CLI and check that the report opens, counts match the recorded selection, and test details show the expected steps and attachments. Where pytest has a collection or setup error, compare JUnit and the terminal before making a coverage claim. Look for stale results, inputs from mismatched runs, and missing attachment files.
4. **Deliver traceable artifacts.** Provide the rendered report directory or the CI artifact link with the matching raw results and JUnit. Render completed test evidence even when the run failed, and preserve the pytest job outcome. Inspect failed and broken test details before presenting a result. Follow the project's artifact access and retention conventions.

For persistent history, retries, and status transitions, use the matching Allure CLI version and the [history guidance](references/pytest-allure.md#history-retries-and-matrix-runs).
