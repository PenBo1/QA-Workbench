"""Validate QA case plan data for review and table exchange."""

import json
import re


PRIORITIES = ("P0", "P1", "P2")
EXPECTATION_KINDS = ("normal", "error", "risk")
EXPECTED_PREFIX = re.compile(r"^(?:[✅❌⚠]\ufe0f?\s*|(?:Expected|\u9884\u671f)\s*[:\uff1a])", re.IGNORECASE)
STEP_PREFIX = re.compile(r"^[0-9]+(?:[.\uff0e]\s+|\u3001\s*)")


class PlanError(ValueError):
    """An invalid or ambiguous test plan."""


def design_status(expected):
    return "review_required" if any(item["kind"].strip() == "risk" for item in expected) else "designed"


def object_at(value, path, required, optional=()):
    if not isinstance(value, dict):
        raise PlanError(f"{path} must be an object")
    missing = sorted(set(required) - value.keys())
    unknown = sorted(value.keys() - set(required) - set(optional))
    if missing:
        raise PlanError(f"{path} is missing fields: {', '.join(missing)}")
    if unknown:
        raise PlanError(f"{path} has unknown fields: {', '.join(unknown)}")
    return value


def array_at(value, path, *, nonempty=True):
    if not isinstance(value, list) or (nonempty and not value):
        requirement = "a nonempty array" if nonempty else "an array"
        raise PlanError(f"{path} must be {requirement}")
    return value


def text_at(value, path, *, multiline=False):
    if not isinstance(value, str) or not value.strip():
        raise PlanError(f"{path} must be a nonblank string")
    value = value.strip()
    if not multiline and len(value.splitlines()) > 1:
        raise PlanError(f"{path} must be a single line")
    return value


def unique_key(value, seen, path):
    key = value.casefold()
    if key in seen:
        raise PlanError(f"{path} duplicates {seen[key]}: {value}")
    seen[key] = path


def unique_fields(pairs):
    fields = {}
    for key, value in pairs:
        if key in fields:
            raise PlanError(f"duplicate JSON field: {key}")
        fields[key] = value
    return fields


def read_plan(path):
    return json.loads(path.read_text(encoding="utf-8-sig"), object_pairs_hook=unique_fields)


def validate_plan(plan):
    """Check the traceable case format without producing any map representation."""
    plan = object_at(plan, "$", ("modules",))
    seen_modules = {}
    seen_ids = {}
    for module_index, module in enumerate(array_at(plan["modules"], "$.modules")):
        module_path = f"$.modules[{module_index}]"
        module = object_at(module, module_path, ("name", "scenarios"), ("notes",))
        name = text_at(module["name"], f"{module_path}.name")
        unique_key(name, seen_modules, f"{module_path}.name")
        if "notes" in module:
            text_at(module["notes"], f"{module_path}.notes", multiline=True)
        seen_scenarios = {}
        for scenario_index, scenario in enumerate(array_at(module["scenarios"], f"{module_path}.scenarios")):
            scenario_path = f"{module_path}.scenarios[{scenario_index}]"
            scenario = object_at(scenario, scenario_path, ("name", "cases"))
            name = text_at(scenario["name"], f"{scenario_path}.name")
            unique_key(name, seen_scenarios, f"{scenario_path}.name")
            for case_index, case in enumerate(array_at(scenario["cases"], f"{scenario_path}.cases")):
                validate_case(case, f"{scenario_path}.cases[{case_index}]", seen_ids)
    return plan


def validate_case(case, path, seen_ids):
    required = ("id", "title", "priority", "steps", "expected", "source")
    case = object_at(case, path, required, ("preconditions", "data", "cleanup", "labels"))
    identifier = text_at(case["id"], f"{path}.id")
    unique_key(identifier, seen_ids, f"{path}.id")
    title = text_at(case["title"], f"{path}.title")
    title_parts = title.split("→")
    if len(title_parts) != 3 or any(not part.strip() for part in title_parts):
        raise PlanError(f"{path}.title must use Scenario → Action → Observable result")
    text_at(case["source"], f"{path}.source")
    if text_at(case["priority"], f"{path}.priority") not in PRIORITIES:
        raise PlanError(f"{path}.priority must be P0, P1, or P2")

    seen_labels = {}
    for field in ("preconditions", "data", "cleanup", "labels"):
        for index, item in enumerate(array_at(case.get(field, []), f"{path}.{field}", nonempty=False)):
            item_path = f"{path}.{field}[{index}]"
            item = text_at(item, item_path)
            if field == "labels":
                unique_key(item, seen_labels, item_path)
    for index, step in enumerate(array_at(case["steps"], f"{path}.steps")):
        step_path = f"{path}.steps[{index}]"
        step = text_at(step, step_path)
        if STEP_PREFIX.match(step) or EXPECTED_PREFIX.match(step):
            raise PlanError(f"{step_path} must contain action text without a step or expected prefix")
    for index, expected in enumerate(array_at(case["expected"], f"{path}.expected")):
        result_path = f"{path}.expected[{index}]"
        expected = object_at(expected, result_path, ("kind", "text"))
        if text_at(expected["kind"], f"{result_path}.kind") not in EXPECTATION_KINDS:
            raise PlanError(f"{result_path}.kind must be normal, error, or risk")
        if EXPECTED_PREFIX.match(text_at(expected["text"], f"{result_path}.text")):
            raise PlanError(f"{result_path}.text must omit the expected prefix")
