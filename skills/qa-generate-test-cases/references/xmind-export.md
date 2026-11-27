# Xmind export

Start from the same reviewed [case plan](input-format.md) used for all other exports. Use a local `.xmind` when the user accepts or delegates the default format.

## Pick the route

| Output | Preferred route when available | Fallback |
| --- | --- | --- |
| Editable local `.xmind` file | Existing official Xmind CLI with the required features | Use the bundled `plan-to-xmind` script |
| Editable cloud map | Existing Xmind MCP with supported tools and an authorized destination | Deliver a local `.xmind` if acceptable and report that the cloud export is pending |

Check the installed CLI and its command help. Use the offline exporter if the integration is absent, blocked by authentication, fails, or cannot produce a verified file. Send case data to a service only within the user's approved scope.

## Generate a local file offline

Run from the `qa-generate-test-cases` skill directory with Python 3.9 or later. Choose a new output path in the user's workspace. The exporter validates the case plan, writes an editable `.xmind` archive using the Python standard library, and reads back the topics, notes, and manifest.

```sh
python -X utf8 scripts/case_exchange.py plan-to-xmind references/login-example.json login.xmind
python -X utf8 scripts/case_exchange.py plan-to-xmind path/to/plan.json path/to/test-cases.xmind --language zh
```

Set `--language zh` for Chinese step, expectation, and note labels. English labels are the default. Module names and case content retain their input language. If an external exporter left a file at the intended path, choose a fresh path for the fallback.

## Project and verify the cases

- Use one sheet and central topic per module. The topic hierarchy is module → scenario → case → ordered actions and expectations. Give each case a topic with its stable ID, priority, and three-part title. Keep the source, preconditions, data, cleanup, labels, and design status in case notes. Keep the question ID in `risk` expectations and label them as awaiting clarification. Record design-only cases as `Not run`.
- Use the installed help for the official CLI. Creation commands include `xmind create --from-markdown` and `xmind generate --spec`. Run `xmind validate`, inspect each sheet, and compare it to the reviewed inventory. Use the offline script if the CLI output drops required content.
- For a cloud map, check the result and provide the observed link. A preview may require the account holder to select **Edit in Xmind** to save it. When the user also needs a native file, verify the download or generate it locally from the plan.
- Compare module, scenario, and case counts, case IDs, ordered steps and results, notes, and pending questions. If the local exporter also fails after troubleshooting, report the cause and deliver the reviewed inventory and four-level outline.

## Setup on request

The [official CLI installation guide](https://github.com/xmindltd/xmind-cli#getting-started) covers `@xmindltd/xmind-cli`. Check `xmind --version` and `xmind auth status`. For cloud integration, use the [Xmind MCP guide](https://xmind.com/user-guide/xmind-mcp) and the client's MCP settings. In Codex CLI the registration command is `codex mcp add xmind --url https://app.xmind.com/api/mcp`. The account holder completes any sign-in, then the client reloads its tool catalog.
