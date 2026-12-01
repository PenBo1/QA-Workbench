# Release verification scope

This record describes verification performed during development. The sample cases use disposable teaching data.

| Area | Evidence on the release host |
| --- | --- |
| Codex | Plugin installation and forced skill-list refresh from the local marketplace cache. |
| Claude Code | Native strict plugin validation and enumeration of the shared skills. |
| Gemini CLI | Extension linked in an isolated profile; each shared skill listed as enabled. |
| GitHub Copilot CLI | Loaded the local directory and enumerated plugin-provided skills with source paths. |
| Qoder CLI | Native plugin validator loaded the complete skill set. Project discovery was checked separately from package validation. |
| WorkBuddy | Matched the installed desktop product's bundled multi-skill format and passed Tencent's plugin validator. Interactive WorkBuddy desktop execution was not tested. |
| TRAE / TRAE CN, Kiro, VS Code Copilot, Cursor, OpenCode | Verified the applicable project discovery layouts in disposable directories. Desktop or remote sessions on those products were not exercised. |
| UI framework decision | A fresh Codex trial on a project without a runner produced options, reasons and a direct choice question. A maintained Cypress project received a Cypress plan. |
| Browser, API, pytest and data examples | 20 passing tests, including real Chrome and isolated HTTP/SQLite checks. The environment emitted a LibreSSL compatibility warning. |
| k6 | Local smoke completed 10 iterations, 20 checks succeeded and no HTTP requests failed. No shared-environment capacity assessment was performed. |
| Native design handoff | Official CLI created and validated the login and quantity maps. The sign-in map has 13 cases. The quantity map passed through a real XLSX workbook and verified YAML to its demo adapter: five passes and one blocked case. A changed oracle is rejected before table creation. |
| Packaging and exchange | Tested idempotent project installation, edited-copy conflict, managed update, English package text, host versions and MIT notices. Checked spreadsheet text beginning with an equals sign or apostrophe survives read-back literally. |

Reproduce the choice trials in [behavior checks](../evals/README.md); run individual teaching suites using the commands in their respective skills. These results do not establish that a customer product, third-party tracker, or remote marketplace has been tested or published.
