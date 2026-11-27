#!/usr/bin/env python3
"""Check structural readiness and links between coverage and case plan JSON."""

import argparse
from collections import Counter, defaultdict
import json
from pathlib import Path
import re
import sys

from case_plan import design_status


class InputError(ValueError):
    """The coverage files have incompatible structure or broken references."""


def unique_fields(pairs):
    fields = {}
    for key, value in pairs:
        if key in fields:
            raise InputError(f"Duplicate JSON field: {key}")
        fields[key] = value
    return fields


def read_object(path):
    document = json.loads(path.read_text(encoding="utf-8-sig"), object_pairs_hook=unique_fields)
    if not isinstance(document, dict):
        raise InputError(f"{path}: expected a JSON object")
    return document


def array_at(record, key, location):
    value = record.get(key)
    if not isinstance(value, list):
        raise InputError(f"{location}.{key}: expected an array")
    return value


def objects_at(record, key, location):
    for index, item in enumerate(array_at(record, key, location)):
        path = f"{location}.{key}[{index}]"
        if not isinstance(item, dict):
            raise InputError(f"{path}: expected an object")
        yield item, path


def text_at(record, key, location):
    value = record.get(key)
    if not isinstance(value, str) or not value.strip():
        raise InputError(f"{location}.{key}: expected nonblank text")
    return value.strip()


def insert_unique(identifier, value, index, seen, location):
    folded = identifier.casefold()
    if folded in seen:
        raise InputError(f"{location}: duplicate ID {identifier!r}, first used at {seen[folded]}")
    seen[folded] = location
    index[identifier] = value


def state_at(record, location):
    state = text_at(record, "status", location)
    if state not in ("confirmed", "pending"):
        raise InputError(f"{location}.status: expected confirmed or pending")
    question = text_at(record, "question", location) if state == "pending" else None
    return state, question


def load_cases(document):
    cases, seen, unlinked = {}, {}, []
    for module, module_path in objects_at(document, "modules", "cases"):
        for scenario, scenario_path in objects_at(module, "scenarios", module_path):
            for case, path in objects_at(scenario, "cases", scenario_path):
                title = text_at(case, "title", path)
                source = text_at(case, "source", path) if "source" in case else ""
                has_business_assertion = False
                for expectation, entry in objects_at(case, "expected", path):
                    kind = text_at(expectation, "kind", entry)
                    if kind not in ("normal", "error", "risk"):
                        raise InputError(f"{entry}.kind: expected normal, error, or risk")
                    text_at(expectation, "text", entry)
                    has_business_assertion |= kind in ("normal", "error")
                if "id" not in case:
                    unlinked.append({"title": title, "location": path, "reason": "missing_id"})
                    continue
                identifier = text_at(case, "id", path)
                item = {
                    "title": title,
                    "source": source,
                    "has_business_assertion": has_business_assertion,
                    "design_status": design_status(case["expected"]),
                }
                insert_unique(identifier, item, cases, seen, path)
    return cases, unlinked


def load_rules(document):
    rules, seen = {}, {}
    for record, path in objects_at(document, "rules", "coverage"):
        identifier = text_at(record, "id", path)
        state, question = state_at(record, path)
        item = {
            "status": state,
            "question": question,
            "source": text_at(record, "source", path),
            "rule": text_at(record, "rule", path),
        }
        insert_unique(identifier, item, rules, seen, path)
    if not rules:
        raise InputError("coverage.rules: expected at least one rule")
    return rules


def review_points(document, rules, cases):
    points, seen, referenced_cases = {}, {}, set()
    for record, path in objects_at(document, "points", "coverage"):
        identifier = text_at(record, "id", path)
        rule_id = text_at(record, "rule_id", path)
        if rule_id not in rules:
            raise InputError(f"{path}.rule_id: unknown rule {rule_id!r}")
        state, question = state_at(record, path)
        scenario = text_at(record, "scenario", path)
        expected = text_at(record, "expected", path) if state == "confirmed" else None
        rule = rules[rule_id]
        pending = state == "pending" or rule["status"] == "pending"
        token = re.compile(r"(?<![\w.-])" + re.escape(rule_id) + r"(?![\w.-])")
        declared, qualified, weak = [], [], []
        for index, value in enumerate(array_at(record, "case_ids", path)):
            entry = f"{path}.case_ids[{index}]"
            if not isinstance(value, str) or not value.strip():
                raise InputError(f"{entry}: expected a case ID")
            case_id = value.strip()
            if case_id not in cases:
                raise InputError(f"{entry}: unknown case {case_id!r}")
            if case_id in declared:
                raise InputError(f"{entry}: duplicate case reference {case_id!r}")
            declared.append(case_id)
            referenced_cases.add(case_id)
            if pending:
                continue
            case = cases[case_id]
            reasons = []
            if not token.search(case["source"]):
                reasons.append("source_missing_rule_id")
            if not case["has_business_assertion"]:
                reasons.append("no_business_assertion")
            if case["design_status"] == "review_required":
                reasons.append("case_requires_review")
            if reasons:
                weak.append({"id": case_id, "reasons": reasons})
            else:
                qualified.append(case_id)
        if pending:
            status = "pending"
        elif qualified:
            status = "partial" if weak else "linked"
        else:
            status = "unlinked"
        item = {
            "id": identifier,
            "rule_id": rule_id,
            "status": status,
            "scenario": scenario,
            "declared_case_ids": declared,
            "qualified_case_ids": qualified,
            "weak_cases": weak,
        }
        if expected is not None:
            item["expected"] = expected
        if pending:
            item["question"] = question or rule["question"]
        insert_unique(identifier, item, points, seen, path)
    return points, referenced_cases


def review_rules(rules, points):
    by_rule = defaultdict(list)
    for point in points.values():
        by_rule[point["rule_id"]].append(point)
    result = []
    for identifier, rule in rules.items():
        associated = by_rule[identifier]
        states = {point["status"] for point in associated}
        if rule["status"] == "pending":
            status = "pending"
        elif states == {"linked"}:
            status = "linked"
        elif states & {"linked", "partial"}:
            status = "partial"
        elif states == {"pending"}:
            status = "pending"
        else:
            status = "unlinked"
        item = {
            "id": identifier,
            "status": status,
            "source": rule["source"],
            "rule": rule["rule"],
            "point_ids": [point["id"] for point in associated],
        }
        if rule["question"]:
            item["question"] = rule["question"]
        result.append(item)
    return result


def review(coverage, plan):
    rules = load_rules(coverage)
    cases, unlinked = load_cases(plan)
    points, referenced_cases = review_points(coverage, rules, cases)
    rule_report = review_rules(rules, points)
    unlinked.extend({"id": identifier, "title": case["title"], "reason": "no_point_reference"}
                    for identifier, case in cases.items() if identifier not in referenced_cases)
    rule_counts = Counter(item["status"] for item in rule_report)
    point_counts = Counter(item["status"] for item in points.values())
    linked = rule_counts["linked"] == len(rules) and point_counts["linked"] == len(points) and not unlinked
    return {
        "result": "linked" if linked else "needs_review",
        "summary": {
            "rules": dict(rule_counts), "points": dict(point_counts), "unlinked_cases": len(unlinked),
        },
        "rules": rule_report,
        "points": list(points.values()),
        "unlinked_cases": unlinked,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("coverage", type=Path, help="UTF-8 coverage matrix JSON")
    parser.add_argument("cases", type=Path, help="UTF-8 test case plan JSON")
    args = parser.parse_args()
    try:
        report = review(read_object(args.coverage), read_object(args.cases))
    except (OSError, ValueError) as error:
        print(f"check_coverage: {error}", file=sys.stderr)
        return 1
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0 if report["result"] == "linked" else 2


if __name__ == "__main__":
    sys.exit(main())
