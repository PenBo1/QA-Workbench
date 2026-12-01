# Author and verify XMind maps

Start with the [reviewed inventory](input-format.md) and the [case-writing standard](xmind-case-writing.md). Carry over the user's template, language, destination, stable case IDs and open decisions.

| Target | Authoring route | Verification |
| --- | --- | --- |
| Editable local file | Use the installed Xmind file skill (for example `xmind-file`) with the official Xmind CLI. If only the official CLI is present, inspect its help and use its supported create, generate or batch operations. | Read every sheet back and run `xmind validate`. |
| Explicit cloud or MCP request | Discover the configured Xmind MCP, inspect its tools, and use an operation that supports the requested destination. If a local file is also required, verify an actual editable export. | Read back the map or export and provide its working locator. |
| Missing integration, sign-in or capability | Try another official tool that supports the same destination. Preserve the reviewed outline and name the exact missing capability if file generation remains blocked. Obtain agreement before moving local data to a cloud destination. | Record the file or link as pending until actually created. |

Native XMind writing belongs exclusively to the Xmind skill, official CLI or configured MCP. Never assemble or modify a native map with a custom Python/JS exporter or archive writer. Preparing Markdown, input data or an official CLI spec is supported.

Use a layout suited to the reader. A review overview can contrast inputs and outcomes. For the default four-level design profile, put short actions and plain-text observable results at level four, with their case ID at level three. Share repeated setup and reference it explicitly. Show pending decisions in text. For a restyle, inspect the original sheets, labels and notes before editing. Read back the IDs, discriminating values, priority, question status and assertions. When visual quality is requested, inspect an available rendered preview and report the verification performed.

## Apply and verify native markers

Apply the markers to the actual map after its topics exist. A reused template carries markers on its sample topics. Newly added cases need their own markers. Keep marker meanings consistent across sheets.

| Meaning | Topic | Default native marker ID |
| --- | --- | --- |
| P0 | Case | `priority-1` |
| P1 | Case | `priority-2` |
| P2 | Case | `priority-3` |
| Pending decision | Pending expectation with its question ID | `flag-yellow` |

1. On the local CLI route, use `xmind marker` or the `marker` operation in `xmind batch`. Select the sheet and the exact topic. Batch multiple operations and inspect each operation result. For repeated topic titles, use the tool's topic ID if supported or include the question ID in the visible title to identify the right topic. When updating a case's priority, check that only the selected priority marker remains.
2. On the MCP route, use the tool's native marker capability and read back the saved topics. If the selected destination cannot store or verify native markers, keep the short status text and report the specific limitation.
3. Show the mapping once where the reader can find it. Use Xmind's **Show Legend** when the available authoring tool exposes it, or use one compact line in the overview or module notes. Keep the case tree compatible with the requested template or import profile.
4. Run `xmind validate` for local files. Check marker counts per sheet with `xmind describe --json`. To confirm placement, inspect topic-level marker metadata or the rendered map. For the canonical exchange layout, `case_exchange.py xmind-to-table` already checks exact marker placement against the approved plan. Repair missing or misplaced markers and read the file again before claiming they were applied.

For a local authoring example:

```sh
xmind marker cases.xmind --sheet "Test Cases" --topic "PKG_002 | Two hours remaining" --marker priority-1
xmind marker cases.xmind --sheet "Test Cases" --topic "Pending: Q-01 expiry behavior" --marker flag-yellow
xmind validate cases.xmind --quiet
xmind describe cases.xmind --sheet "Test Cases" --json
```

[Official Xmind marker and legend guide](https://xmind.com/user-guide/marker-new)
