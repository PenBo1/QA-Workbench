# pytest and Allure Report

## Local generation

`allure-pytest` is the Python adapter. It writes result JSON, fixture containers and attachments. The Allure CLI renders those files as HTML. Add the adapter to the project's test dependencies and update its lock. Use the project's supported CLI version. The commands below use Allure Report 3.33.0, which requires Node.js 22.18.0 or newer. [Allure Report 3 installation](https://allurereport.org/docs/v3/install/)

From a copied [pytest project template](../../qa-pytest/assets/pytest-project/README.md), use the `allure` extra and select the optional reporting example.

```sh
uv sync --locked --extra test --extra allure
mkdir -p reports
run_dir=$(mktemp -d reports/allure.XXXXXX)
pytest_status=0
uv run --no-sync pytest tests/reporting --alluredir "$run_dir/allure-results" \
  --allure-no-capture --junitxml "$run_dir/junit.xml" || pytest_status=$?
printf 'pytest exit code: %s\n' "$pytest_status"
npx --yes allure@3.33.0 generate "$run_dir/allure-results" --output "$run_dir/allure-report" &&
  npx --yes allure@3.33.0 open --host 127.0.0.1 "$run_dir/allure-report"
```

In PowerShell, create a fresh path with `$runDir = "reports/allure-$([guid]::NewGuid())"` and use `$runDir` in each path. Run pytest and read `$LASTEXITCODE` immediately afterward before generating. For an existing project, substitute its pytest invocation and test selection. If the raw directory already exists and represents the requested run, start with `generate`. Use `--config` to select a project configuration. Keep the full report directory together when sharing it, including assets and attachments.

For a project pinned to Allure Report 2, use its installed Java-based CLI with `allure generate RESULTS -o REPORT` and `allure open REPORT`. Use the project version to manage history and configuration.

### Share a single HTML file

When the recipient needs one file, configure the Allure 3 Awesome plugin in an `allurerc.json`:

```json
{"plugins": {"awesome": {"options": {"singleFile": true}}}}
```

Run `npx --yes allure@3.33.0 generate "$run_dir/allure-results" --config allurerc.json --output "$run_dir/standalone"`. Open the generated `index.html` and inspect a case and its attachment before sharing. Keep the original results with the run for future regeneration.

## Steps, labels and attachments

- Use `@allure.title("Old plan credit [{param_id}]")` with stable `pytest.param(..., id="CREDIT-01")` IDs. Apply `@allure.epic`, `@allure.feature`, and `@allure.story` to match product navigation. Use `@allure.severity` for test impact and `@allure.issue` for a verified issue link.
- Use `with allure.step("Check settled credit"):` and keep the decisive assertion inside the step. Use `allure.attach` for small strings or bytes and `allure.attach.file` for a vetted file. Use the correct MIME type so viewers can render the evidence.
- Prefer an allowlisted API result such as `{"status": "settled", "credit_minor": 1200}` over a full HTTP exchange. For UI failures, capture an appropriate viewport image before browser teardown in the project's supported failure hook. Keep attachment failures secondary to the original test failure. For Appium, capture while the session is still alive. Include a trace or log only when it helps diagnose the result and is appropriate for that report's audience.
- Use `--allure-no-capture` when stdout, stderr or log attachments may contain sensitive values. The flag disables those automatic attachments. Review explicit attachments, raw parameters and tracebacks separately. Allure parameter display modes affect presentation, and values may still exist in the raw result files.
- Keep run-wide metadata in `environment.properties` when every test shares that metadata. Record only shareable build, environment and browser identifiers. Use per-test labels or parameters for values that vary within a run. Read the [pytest adapter reference](https://allurereport.org/docs/pytest-reference/) and [adapter configuration](https://allurereport.org/docs/pytest-configuration/).

## History, retries, and matrix runs

Generate each attempt or CI job into its own raw directory. For an intentional retry view, retain the original and retry attempts for the same comparable target and stable test identity. Distinct environment variants need separate reports or explicit Allure environment mapping. Before combining shards, confirm the same candidate, scope and configuration. Keep attempt artifacts available for triage.

Allure Report 3 uses a JSONL history file when configured. Use a file scoped to a comparable suite and environment, serialize writers, and restore it using the project's CI retention policy. Generate once per completed run when retaining history to avoid duplicate entries.

```json
{
  "historyPath": "./allure-history.jsonl",
  "historyLimit": 30
}
```

Save this as `allurerc.json` for a project that needs a local history. Pass it with `--config` and keep it in the project working directory. Allure 2 retains its generated `history/` directory across reports. Follow the [Allure history and retries guide](https://allurereport.org/docs/history-and-retries/) and [Allure 3 configuration](https://allurereport.org/docs/v3/configure/).

## CI and inspection

1. Set up the adapter and the locked CLI in the runner. Give each job and matrix target its own result directory. Archive raw JSON and all attachment files with the report directory and JUnit.
2. Run report generation and artifact upload after failures using the CI host's conditions. Check for meaningful raw results before rendering. A collection failure or unsuccessful fixture can leave partial or empty results. Keep the original pytest exit code for the test gate and record generation failures separately.
3. Review the report overview and open an expected pass and any failure. Confirm that titles, parameters, nested steps, status details and attachments match the recorded attempt. Allure statuses include Passed, Failed, Broken, Skipped and Unknown. Inspect broken results for fixture or infrastructure errors. Confirm coverage against the selected and collected pytest node IDs.
4. Share through the project's artifact viewer or authorized host. Use a loopback server to preview locally. The [Allure 3 generation guide](https://allurereport.org/docs/v3/generate-report/), [report viewer guide](https://allurereport.org/docs/v3/view-report/) and [test statuses](https://allurereport.org/docs/test-statuses/) describe the CLI and report views.
