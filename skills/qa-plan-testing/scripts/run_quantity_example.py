#!/usr/bin/env python3
"""Run the bundled quantity example against a small in-memory demo model."""

import argparse
from collections import Counter
import json
from pathlib import Path
import platform
import sys


REFERENCES = Path(__file__).resolve().parent.parent / "references" / "quantity"
CASE_SCRIPTS = Path(__file__).resolve().parents[2] / "qa-generate-test-cases" / "scripts"


def save_quantity(records, record_id, value):
    if type(value) is not int or not 1 <= value <= 3:
        return "rejected"
    records[record_id]["quantity"] = value
    return "saved"


def run_point(fixture, point):
    row = {
        "id": f"RUN-{fixture['id'].split('-')[-1]}",
        "case_ids": fixture["case_ids"],
        "rule_id": point["rule_id"],
        "point_id": point["id"],
        "data_id": fixture["id"],
        "initial_quantity": fixture["initial_record"]["quantity"],
        "input": fixture["input"],
    }
    # An unresolved oracle is blocked before the demo model is invoked.
    if point["status"] == "pending":
        return {**row, "status": "blocked", "reason": point["question"]}

    initial = fixture["initial_record"]
    record_id = initial["id"]
    records = {record_id: initial.copy()}
    save_result = save_quantity(records, record_id, fixture["input"]["quantity"])
    reopened_quantity = records[record_id].copy()["quantity"]
    actual = {"save": save_result, "quantity_on_reopen": reopened_quantity}
    expected = fixture["verification"]
    status = "passed" if actual == expected else "failed"
    return {**row, "status": status, "expected": expected, "actual": actual,
            "cleanup": "The independent in-memory record was discarded."}


def load_yaml_selection(path, fixtures):
    try:
        import yaml
    except ImportError as error:
        raise ValueError("Reading the case exchange requires PyYAML") from error
    if path.stat().st_size > 1024 * 1024:
        raise ValueError("The quantity demo supports at most 1 MiB of YAML")
    sys.path.insert(0, str(CASE_SCRIPTS))
    from case_plan import read_plan, validate_plan
    from case_exchange import SCHEMA, case_records

    plan = validate_plan(read_plan(REFERENCES / "cases.json"))
    approved = {case["id"]: case for case in case_records(plan)}
    if any(len(fixture["case_ids"]) != 1 for fixture in fixtures.values()):
        raise ValueError("Expected one approved case per demo fixture")
    by_id = {fixture["case_ids"][0]: point_id for point_id, fixture in fixtures.items()}
    if len(by_id) != len(fixtures) or set(by_id) != set(approved):
        raise ValueError("The demo case-to-fixture mapping is inconsistent")
    try:
        document = yaml.safe_load(path.read_text(encoding="utf-8-sig"))
    except yaml.YAMLError as error:
        raise ValueError(f"Invalid case YAML: {error}") from error
    if (not isinstance(document, dict) or set(document) != {"schema", "cases"}
            or document["schema"] != SCHEMA or not isinstance(document["cases"], list) or not document["cases"]):
        raise ValueError(f"Expected schema {SCHEMA!r} with a nonempty cases list")
    # Accept an exact previously approved export after the display-copy revision.
    # Comparing whole records still rejects altered steps, data or expected outcomes.
    previous = validate_plan(read_plan(REFERENCES / "cases-v1.json"))
    previous_by_id = {case["id"]: case for case in case_records(previous)}
    selection, seen = [], set()
    for case in document["cases"]:
        case_id = case.get("id") if isinstance(case, dict) else None
        if not isinstance(case_id, str) or case_id not in approved or case not in (approved[case_id], previous_by_id.get(case_id)):
            raise ValueError(f"YAML case {case_id!r} differs from the approved demo case or has no demo adapter")
        if case_id in seen:
            raise ValueError(f"Duplicate demo case in YAML: {case_id}")
        seen.add(case_id)
        selection.append(by_id[case_id])
    return selection


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cases-yaml", type=Path, help="Select unchanged demo cases from a verified exchange file")
    args = parser.parse_args()
    coverage = json.loads((REFERENCES / "coverage.json").read_text(encoding="utf-8"))
    data = json.loads((REFERENCES / "fixtures.json").read_text(encoding="utf-8"))
    points = {point["id"]: point for point in coverage["points"]}
    fixtures = {}
    for fixture in data["fixtures"]:
        for point_id in fixture["point_ids"]:
            if point_id not in points or point_id in fixtures:
                raise ValueError(f"Expected exactly one fixture for declared point {point_id}")
            fixtures[point_id] = fixture
    if points.keys() != fixtures.keys():
        missing = ", ".join(sorted(points.keys() - fixtures.keys()))
        raise ValueError(f"Missing fixtures for declared points: {missing}")
    try:
        selection = load_yaml_selection(args.cases_yaml, fixtures) if args.cases_yaml else list(points)
    except (ValueError, OSError) as error:
        parser.exit(1, f"quantity-demo: {error}\n")
    rows = [run_point(fixtures[point_id], points[point_id]) for point_id in selection]
    counts = Counter(row["status"] for row in rows)
    report = {
        "target": "Quantity edit demo in-memory model",
        "environment": {"mode": "offline", "runtime": f"Python {platform.python_version()}"},
        "summary": {"planned": len(rows), "adjudicated": counts["passed"] + counts["failed"],
                    "passed": counts["passed"], "failed": counts["failed"], "blocked": counts["blocked"]},
        "runs": rows,
    }
    if args.cases_yaml:
        report["case_inventory"] = {"mode": "verified_yaml", "path": str(args.cases_yaml.resolve())}
    print(json.dumps(report, ensure_ascii=False, indent=2))
    if counts["failed"]:
        return 1
    return 2 if counts["blocked"] else 0


if __name__ == "__main__":
    sys.exit(main())
