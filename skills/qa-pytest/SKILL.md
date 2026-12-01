---
name: qa-pytest
description: Author, review, run, or diagnose Python pytest tests, fixtures, parametrization, failures and JUnit evidence. Scaffold portable pytest projects across unit, API, integration, desktop/mobile web and native apps, or extend existing suites.
---

# QA with pytest

## Confirm the Python test scope

An explicit pytest request selects the runner. Ask only for unresolved choices that affect the tests: which existing Python environment or supported version, whether a service should be real, or whether the user requested code versus execution. For a new generic UI request, route to [tool selection and tester confirmation](../qa-select-automation/SKILL.md) before assuming pytest-playwright. For a failing run with competing causes, use [failure diagnosis](../qa-diagnose-failure/SKILL.md).

Start with the requested outcome: authoring, code review, diagnosis, execution, or CI evidence. Use the existing project interpreter, runner, dependency manager, configuration and fixtures. Locate the code under test and a neighboring test before adding anything. For a manual-only test plan, use case design.

1. **Map verdicts to tests.** Carry over case IDs, rule sources, data, open questions and the observable result. If two interpretations change the expected behavior, ask for the smallest deciding example. Automate the confirmed slice. Keep unanswered product questions in the case inventory. A guaranteed skip or expected failure is not a substitute for the decision.
2. **Choose the observation.** Prefer a public interface that exposes the required state. Use concrete expected values derived independently from the implementation. For amounts, match the contract's decimal or minor-unit representation. Select a value on which a plausible faulty implementation gives a different result. If reviewing a bug fix, run the new check on a known faulty baseline or controlled isolated variant when feasible and record the intended failure.
3. **Structure the test.** One behavioral objective per test or named parameter row. Use pytest.param IDs that survive collection and appear in reports. Use separate tests for different actions or failure modes. Prefer function-scoped mutable data, explicit setup, temporary paths, and reliable teardown. Replace the external boundary that prevents determinism. Keep the behavior under test real. See [patterns and optional plugins](references/pytest-practice.md).
4. **Select and run.** From the project environment, inspect collection for the target, then execute the narrowest matching node IDs. Expand along the changed production path when the task calls for regression. Preserve the first failure. On review-only requests, report findings first and identify the commands actually run. A host without a Python runner can return test code and the exact command with execution pending.
5. **Report verifiable evidence.** Capture interpreter/pytest version, target, selected node IDs, command, exit status, counts, first unexpected outcome and a JUnit report path when requested. Distinguish setup/teardown errors, assertion failures, skipped items, expected failures, unexpected passes and empty collection. For release reporting, pass these records to the reporting skill. For a manual design, return missing observations or fixture requirements to the case owner.

For an Allure request, hand off the selected pytest command, test scope, run identity and evidence paths to [Allure reporting](../qa-allure-report/SKILL.md). The standalone template includes an optional Allure integration.

## Scaffold an engineering project

For a new project, copy the **contents** of the [project template](assets/pytest-project/README.md) into a new target directory, including dotfiles, lockfile and CI workflow. See [project architecture and research](references/project-architecture.md) for the layer matrix and adaptation decisions. The core default uses unit, API and client/service integration with a disposable in-memory HTTP service. Web and native dependencies are optional. For an existing checkout, inspect its runner, layout, lock and CI first; apply only the relevant pieces.

Choose the integration fixture from the behavior being tested. For an HTTP order workflow, submit an order and read it back by ID. When a requirement concerns rollback, a schema migration or data surviving a restart, exercise the project's actual storage engine in an isolated environment.

Use the supplied sample stack when the user asks for this template. For implementation against a real UI, retain the team's chosen runner or follow [framework selection](../qa-select-automation/SKILL.md) if the choice is open. Ask for the target application, supported platforms and decisive observation when they are needed. A request to scaffold every platform can be completed before device profiles are supplied.

From the plugin root:

```sh
python -c "import shutil; shutil.copytree('skills/qa-pytest/assets/pytest-project', 'my-qa-suite')"
cd my-qa-suite
uv sync --locked --extra test
uv run --no-sync pytest --junitxml=reports/core.xml
```

Use a fresh destination; the copy command refuses an existing directory. Verify collection and start with the layers chosen by the tester. Preserve JUnit and first-failure evidence, and state whether native results came from a real application, simulator or a protocol fixture.

## Try the offline example

From the plugin root, using an environment with pytest installed:

```sh
python -m pytest --collect-only -q skills/qa-pytest/examples
python -m pytest -q skills/qa-pytest/examples --junitxml=pytest-demo.xml
```

Each test starts with a fresh in-memory account. The [tests](examples/test_plan_credit.py) check the active plan and credit on the returned order, and verify that rejected input leaves the account intact. Amounts come from the fictional [teaching contract](examples/plan_credit.py).

## Useful prompts

- “Convert cases PKG-01 to PKG-05 into pytest parameter rows. Preserve IDs and show which row detects incorrect rounding.”
- “Review these fixtures for state leakage and cleanup after setup failure. Explain the smallest reproducible observation.”
- “Explain this CI failure using the JUnit report and the first failed node. Tell me whether a test body ran and what remains unverified.”

See the [source notes](references/testing-workflows.md) for the official pytest guidance and published testing workflows behind these choices.
