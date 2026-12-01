#!/usr/bin/env python3
"""Validate case plan data and exchange it via Markdown, Excel, and YAML."""

import argparse
import json
import subprocess
import sys
import zipfile
from pathlib import Path

from case_plan import PlanError, design_status, read_plan, unique_key, validate_plan


SCHEMA = "qa-workbench-cases-v1"
HEADERS = ("Case ID", "Module", "Scenario", "Priority", "Title", "Requirement source",
           "Preconditions", "Test data", "Steps", "Expected", "Cleanup", "Labels", "Design status")
TEXT_FIELDS = ("id", "module", "scenario", "priority", "title", "source")
MAX_ROWS = 50_000
MAX_CELL_CHARS = 32_767


def require(test, message):
    if not test:
        raise PlanError(message)


def ordered_values(record, keys):
    return [record[key] for key in keys]


def case_records(plan):
    records = []
    for module in plan["modules"]:
        for scenario in module["scenarios"]:
            for case in scenario["cases"]:
                expected = [{"kind": value["kind"].strip(), "text": value["text"].strip()}
                            for value in case["expected"]]
                record = {field: case[field].strip() for field in ("id", "title", "priority", "source")}
                record.update(module=module["name"].strip(), scenario=scenario["name"].strip(),
                              expected=expected, design_status=design_status(expected))
                for field in ("preconditions", "data", "steps", "cleanup", "labels"):
                    record[field] = [item.strip() for item in case.get(field, [])]
                records.append(record)
    return records


def encode_row(record):
    def lines(key):
        return "\n".join(record[key])

    result_lines = [f"{entry['kind']} | {entry['text']}" for entry in record["expected"]]
    return ordered_values(record, TEXT_FIELDS) + [
        lines("preconditions"), lines("data"), lines("steps"), "\n".join(result_lines),
        lines("cleanup"), lines("labels"), record["design_status"],
    ]


def as_table(records, *, excel_limits=True):
    if excel_limits:
        require(len(records) <= MAX_ROWS, f"The Excel exchange supports at most {MAX_ROWS} cases")
    rows = [encode_row(record) for record in records]
    # The spreadsheet interchange counts UTF-16 units. Markdown has no Excel cell limit.
    if excel_limits:
        for row in rows:
            for heading, cell in zip(HEADERS, row):
                require(len(cell.encode("utf-16-le")) // 2 <= MAX_CELL_CHARS,
                        f"{row[0]}: {heading} exceeds the Excel cell limit")
    return {"schema": SCHEMA, "columns": list(HEADERS), "rows": rows}


def decode_row(values, number):
    for heading, cell in zip(HEADERS, values):
        require(isinstance(cell, str), f"Row {number}: {heading} must be text")
    record = dict(zip(TEXT_FIELDS, values[:6]))
    for key, field in zip(TEXT_FIELDS, values[:6]):
        require(bool(field.strip()) and field.strip() == field and len(field.splitlines()) == 1,
                f"Row {number}: {key} must be nonblank single-line text")
    require(record["priority"] in ("P0", "P1", "P2"), f"Row {number}: unsupported priority")
    for key, index in (("preconditions", 6), ("data", 7), ("steps", 8), ("cleanup", 10), ("labels", 11)):
        record[key] = values[index].splitlines()
        require(all(line and line.strip() == line for line in record[key]), f"Row {number}: {key} contains a blank item")
    require(record["steps"], f"Row {number}: missing steps")
    record["expected"] = []
    for line in values[9].splitlines():
        kind, separator, text = line.partition(" | ")
        require(separator and kind in ("normal", "error", "risk") and text and text.strip() == text,
                f"Row {number}: invalid expected result")
        record["expected"].append({"kind": kind, "text": text})
    require(record["expected"], f"Row {number}: missing expected results")
    record["design_status"] = design_status(record["expected"])
    require(values[12] == record["design_status"], f"Row {number}: design status contradicts expected results")
    return record


def excel_records(excel):
    if excel.suffix.lower() != ".xlsx":
        raise PlanError("Use a macro-free .xlsx case workbook")
    try:
        from openpyxl import load_workbook
        from openpyxl.utils.exceptions import InvalidFileException
    except ImportError as exc:
        raise PlanError("Reading .xlsx requires openpyxl in the selected Python environment") from exc

    try:
        book = load_workbook(excel, read_only=True, data_only=False, keep_links=False)
    except (InvalidFileException, KeyError, zipfile.BadZipFile) as exc:
        raise PlanError(f"Cannot open Excel workbook: {exc}") from exc
    try:
        require("Cases" in book.sheetnames, "Missing Cases sheet")
        sheet = book["Cases"]
        if sheet.max_row is not None:
            require(sheet.max_row <= MAX_ROWS + 1, "Too many rows in Cases sheet")
        if sheet.max_column is not None:
            require(sheet.max_column == len(HEADERS), "Cases sheet must have the exact exchange columns")
        rows = sheet.iter_rows(max_col=len(HEADERS))
        headings = next(rows, ())
        require(tuple(cell.value for cell in headings) == HEADERS, "Unexpected Cases sheet headings")
        records, seen = [], {}
        for number, row in enumerate(rows, start=2):
            require(number <= MAX_ROWS + 1, "Too many rows in Cases sheet")
            for cell in row:
                require(cell.data_type != "f", f"Row {number}: formulas are outside the exchange format")
            values = ["" if cell.value is None else cell.value for cell in row]
            if not any(value != "" for value in values):
                continue
            record = decode_row(values, number)
            unique_key(record["id"], seen, f"Row {number}")
            records.append(record)
        require(records, "The Cases sheet is empty")
        return records
    finally:
        book.close()


def markdown_table(table):
    def escape(cell):
        return (cell.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
                .replace("\\", "\\\\").replace("|", "\\|").replace("\n", "<br>"))

    def row(values):
        return "| " + " | ".join(escape(cell) for cell in values) + " |"

    lines = ["# Test case inventory", "", row(table["columns"]), row(["---"] * len(HEADERS))]
    lines.extend(row(values) for values in table["rows"])
    return "\n".join(lines) + "\n"


def write_new(path, contents):
    require(path.suffix.lower() != ".xmind", "For a local .xmind file, use the xmind-file skill or the official Xmind CLI.")
    with path.open("x", encoding="utf-8", newline="\n") as output:
        output.write(contents)


def export_yaml(output, records):
    try:
        import yaml
    except ImportError as exc:
        raise PlanError("Writing YAML requires PyYAML in the selected Python environment") from exc
    contents = yaml.safe_dump({"schema": SCHEMA, "cases": records}, sort_keys=False,
                              allow_unicode=True, width=120)
    write_new(output, contents)
    return sum(record["design_status"] == "review_required" for record in records)


RESULT_LABEL = {"normal": "Expect:", "error": "Reject:", "risk": "Pending:"}
# Old reviewed maps used pictographic prefixes. They are accepted on read only.
LEGACY_PREFIX = {"normal": "\u2705", "error": "\u274c", "risk": "\u26a0\ufe0f"}
PRIORITY_MARKER = {"P0": "priority-1", "P1": "priority-2", "P2": "priority-3"}


def children(topic):
    return topic.get("children", {}).get("attached", [])


def case_notes(case):
    sections = [f"Source: {case['source']}", "Run status: Not run"]
    for name, label in (("preconditions", "Setup"), ("data", "Data"),
                        ("cleanup", "Reset"), ("labels", "Tags")):
        sections.extend(f"{label}: {value}" for value in case.get(name, []))
    return sections


def expected_leaves(case, prefixes=RESULT_LABEL):
    actions = [f"{n}. {action}" for n, action in enumerate(case["steps"], 1)]
    observations = [f"{prefixes[item['kind']]} {item['text']}" for item in case["expected"]]
    return actions + observations


def verify_map(path, plan):
    """Reject drift before sending reviewed data to a spreadsheet or executable adapter."""
    if path.suffix.lower() != ".xmind":
        raise PlanError("Expected a native .xmind input")
    # The official CLI is the authority on the native file. This reader only compares
    # the reviewed case fields, including markers that CLI Markdown does not expose per node.
    result = subprocess.run(["xmind", "validate", str(path.resolve()), "--quiet"],
                            capture_output=True, text=True, timeout=60)
    if result.returncode:
        raise PlanError("XMind structural validation failed: " + (result.stderr or result.stdout).strip())
    with zipfile.ZipFile(path) as book:
        sheets = json.loads(book.read("content.json"))
    if not isinstance(sheets, list) or len(sheets) != len(plan["modules"]):
        raise PlanError("Sheet count differs from the approved case plan")
    for module, sheet in zip(plan["modules"], sheets):
        root = sheet["rootTopic"]
        scenarios = children(root)
        notes = root.get("notes", {}).get("plain", {}).get("content", "")
        if " ".join(notes.split()) != " ".join(module.get("notes", "").split()):
            raise PlanError(f"Module acceptance notes changed: {module['name']}")
        if root["title"] != module["name"] or len(scenarios) != len(module["scenarios"]):
            raise PlanError(f"Module or scenario count differs: {module['name']}")
        for group, scenario in zip(scenarios, module["scenarios"]):
            cases = children(group)
            if group["title"] != scenario["name"] or len(cases) != len(scenario["cases"]):
                raise PlanError(f"Scenario or case count differs: {scenario['name']}")
            for node, case in zip(cases, scenario["cases"]):
                identifier = case["id"]
                leaves = children(node)
                notes = node.get("notes", {}).get("plain", {}).get("content", "").splitlines()
                markers = {m["markerId"] for m in node.get("markers", [])}
                # Extra prose in these notes could change an oracle. Reject unreviewed additions too.
                titles = [leaf["title"] for leaf in leaves]
                native_profile = titles == expected_leaves(case)
                legacy_profile = titles == expected_leaves(case, LEGACY_PREFIX)
                priority = case["priority"]
                visible_priorities = set(node.get("labels", [])) & PRIORITY_MARKER.keys()
                outcome_nodes = leaves[len(case["steps"]):]
                flagged_questions = all(
                    any(marker["markerId"] == "flag-yellow" for marker in leaf.get("markers", []))
                    for leaf, result in zip(outcome_nodes, case["expected"]) if result["kind"] == "risk"
                )
                if (node["title"] != f"{case['id']} | {case['title']}"
                        or not (native_profile or legacy_profile)
                        or any(children(n) for n in leaves)
                        or [line for line in notes if line.strip()] != case_notes(case)
                        or (visible_priorities and visible_priorities != {priority})
                        or (legacy_profile and not native_profile and priority not in visible_priorities)
                        or (native_profile and not flagged_questions)
                        or (markers & set(PRIORITY_MARKER.values())) != {PRIORITY_MARKER[priority]}):
                    raise PlanError(f"{identifier}: map differs in data, actions, results, notes or priority")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    plan_commands = ("validate-plan", "plan-to-table", "plan-to-markdown", "plan-to-yaml")
    for name in plan_commands:
        cmd = sub.add_parser(name)
        cmd.add_argument("plan", type=Path)
        if name != "validate-plan":
            cmd.add_argument("output", type=Path, help="New table, Markdown, or YAML file")
    reviewed = sub.add_parser("xmind-to-table", help="Read and reconcile a four-level native map with its reviewed case plan")
    reviewed.add_argument("map", type=Path)
    reviewed.add_argument("plan", type=Path)
    reviewed.add_argument("output", type=Path)
    cmd = sub.add_parser("excel-to-yaml")
    cmd.add_argument("excel", type=Path)
    cmd.add_argument("baseline", type=Path, help="Canonical JSON table from plan-to-table")
    cmd.add_argument("output", type=Path, help="New YAML case file")
    args = parser.parse_args()
    try:
        if args.command == "xmind-to-table":
            plan = validate_plan(read_plan(args.plan))
            verify_map(args.map, plan)
            records = case_records(plan)
            write_new(args.output, json.dumps(as_table(records), ensure_ascii=False, indent=2) + "\n")
            print(f"Reconciled {len(records)} reviewed XMind case(s) with the approved plan")
        elif args.command in plan_commands:
            plan = validate_plan(read_plan(args.plan))
            records = case_records(plan)
            if args.command == "plan-to-table":
                write_new(args.output, json.dumps(as_table(records), ensure_ascii=False, indent=2) + "\n")
            elif args.command == "plan-to-markdown":
                write_new(args.output, markdown_table(as_table(records, excel_limits=False)))
            elif args.command == "plan-to-yaml":
                review = export_yaml(args.output, records)
                print(f"Exported {len(records)} case(s) to YAML ({review} require review)")
                return
            print(f"Validated case plan: {len(records)} case(s)")
        else:
            records = excel_records(args.excel)
            require(as_table(records) == read_plan(args.baseline), "Excel content differs from the canonical case plan")
            review = export_yaml(args.output, records)
            print(f"Verified Excel baseline and exported {len(records)} case(s) to YAML ({review} require review)")
    except (OSError, ValueError, KeyError, TypeError, subprocess.TimeoutExpired, zipfile.BadZipFile) as exc:
        parser.exit(1, f"case-exchange: {exc}\n")


if __name__ == "__main__":
    sys.exit(main())
