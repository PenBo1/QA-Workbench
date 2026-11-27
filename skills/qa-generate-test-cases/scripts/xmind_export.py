"""Write and verify an editable Xmind workbook from a validated QA case plan."""

import json
import os
import tempfile
from pathlib import Path
from uuid import uuid4
from zipfile import ZIP_DEFLATED, ZipFile

from case_plan import PlanError, design_status


LABELS = {
    "en": {
        "step": "Step",
        "normal": "Expected",
        "error": "Expected rejection",
        "risk": "Awaiting clarification",
        "source": "Requirement source",
        "preconditions": "Preconditions",
        "data": "Test data",
        "cleanup": "Cleanup",
        "labels": "Labels",
        "design_status": "Design status",
        "designed": "Designed",
        "review_required": "Review required",
        "execution_status": "Execution status",
        "not_run": "Not run",
    },
    "zh": {
        "step": "步骤",
        "normal": "预期结果",
        "error": "预期拒绝",
        "risk": "待确认",
        "source": "需求来源",
        "preconditions": "前置条件",
        "data": "测试数据",
        "cleanup": "清理",
        "labels": "标签",
        "design_status": "设计状态",
        "designed": "已设计",
        "review_required": "待评审",
        "execution_status": "执行状态",
        "not_run": "未执行",
    },
}


def topic(title, children=(), notes=None):
    node = {"id": uuid4().hex, "class": "topic", "title": title}
    if children:
        node["children"] = {"attached": children}
    if notes:
        node["notes"] = {"plain": {"content": notes}}
    return node


def case_topic(case, labels):
    status = design_status(case["expected"])
    sections = [
        f"{labels['source']}\n{case['source'].strip()}",
        f"{labels['design_status']} · {labels[status]}",
        f"{labels['execution_status']} · {labels['not_run']}",
    ]
    for field in ("preconditions", "data", "cleanup", "labels"):
        items = case.get(field)
        if items:
            lines = [f"{index}. {item.strip()}" for index, item in enumerate(items, start=1)]
            sections.append("\n".join([labels[field], *lines]))

    leaves = [
        topic(f"{labels['step']} {index}. {step.strip()}")
        for index, step in enumerate(case["steps"], start=1)
    ]
    for index, expected in enumerate(case["expected"], start=1):
        label = labels[expected["kind"].strip()]
        leaves.append(topic(f"{label} {index}. {expected['text'].strip()}"))
    title = " · ".join(case[field].strip() for field in ("id", "priority", "title"))
    return topic(title, leaves, "\n\n".join(sections))


def module_sheet(module, labels):
    name = module["name"].strip()
    scenarios = [
        topic(scenario["name"].strip(), [case_topic(case, labels) for case in scenario["cases"]])
        for scenario in module["scenarios"]
    ]
    root = topic(name, scenarios, module.get("notes", "").strip())
    root["structureClass"] = "org.xmind.ui.logic.right"
    return {"id": uuid4().hex, "class": "sheet", "title": name, "rootTopic": root}


def export_xmind(output, plan, *, language="en"):
    """Publish a verified ZIP package at a fresh .xmind path."""
    if output.suffix.lower() != ".xmind":
        raise PlanError("The Xmind output path must end in .xmind")

    sheets = [module_sheet(module, LABELS[language]) for module in plan["modules"]]
    entries = {
        "content.json": sheets,
        "metadata.json": {
            "creator": {"name": "QA Workbench"},
            "dataStructureVersion": "2",
            "activeSheetId": sheets[0]["id"],
        },
        "manifest.json": {"file-entries": {"content.json": {}, "metadata.json": {}}},
    }

    descriptor, temp_name = tempfile.mkstemp(prefix=".qa-xmind-", suffix=".tmp", dir=output.parent)
    staged = Path(temp_name)
    try:
        with os.fdopen(descriptor, "w+b") as file:
            with ZipFile(file, "w", compression=ZIP_DEFLATED) as archive:
                for name, value in entries.items():
                    archive.writestr(name, json.dumps(value, ensure_ascii=False).encode("utf-8"))
            file.seek(0)
            with ZipFile(file) as archive:
                if sorted(archive.namelist()) != sorted(entries):
                    raise PlanError("Xmind archive contains unexpected entries")
                for name, expected in entries.items():
                    if json.loads(archive.read(name)) != expected:
                        raise PlanError(f"Xmind archive read-back differs in {name}")

        # Publish in the same directory after verification, without replacing an existing file.
        try:
            if os.name == "nt":
                staged.rename(output)
            else:
                os.link(staged, output)
        except FileExistsError as exc:
            raise PlanError(f"Xmind output file already exists: {output}") from exc
    finally:
        staged.unlink(missing_ok=True)
