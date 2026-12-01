"""Validate shared skill discovery, host versions and packaged reference links."""

import json
import os
from pathlib import Path
import re
import unittest
from zipfile import ZipFile


ROOT = Path(__file__).resolve().parents[1]
HAN = re.compile(r"[\u3400-\u4dbf\u4e00-\u9fff\uf900-\ufaff\U00020000-\U000323af]")
EXPECTED = {
    "qa-allure-report", "qa-api-automation", "qa-execute-tests", "qa-generate-test-cases", "qa-performance",
    "qa-plan-testing", "qa-prepare-test-data", "qa-pytest", "qa-report-test-results",
    "qa-specialist-testing", "qa-ui-automation", "qa-select-automation", "qa-diagnose-failure", "qa-file-defect",
}


class PortableSkillsTest(unittest.TestCase):
    def test_manifests_describe_the_same_release(self):
        paths = ("plugin.json", ".codex-plugin/plugin.json", ".claude-plugin/plugin.json",
                 ".cursor-plugin/plugin.json", ".github/plugin/plugin.json",
                 ".codebuddy-plugin/plugin.json", ".qoder-plugin/plugin.json", "gemini-extension.json")
        manifests = [json.loads((ROOT / name).read_text()) for name in paths]
        self.assertEqual({d["name"] for d in manifests}, {"qa-workbench"})
        self.assertEqual(len({d["version"] for d in manifests}), 1)
        for d in manifests[:-1]:
            self.assertEqual(d["license"], "MIT")
        self.assertIn("Permission is hereby granted", (ROOT / "LICENSE").read_text())

    def test_frontmatter_and_relative_references(self):
        entries = sorted((ROOT / "skills").glob("*/SKILL.md"))
        self.assertEqual({p.parent.name for p in entries}, EXPECTED)
        for entry in entries:
            with self.subTest(skill=entry.parent.name):
                header = entry.read_text().split("---", 2)[1]
                self.assertIn("name: " + entry.parent.name + "\n", header)
                self.assertRegex(header, r"(?m)^description: .+")
        for doc in [*sorted(ROOT.glob("README*.md")), ROOT / "AGENTS.md",
                    *sorted((ROOT / "docs").glob("*.md")),
                    *sorted((ROOT / "skills").rglob("*.md"))]:
            for link in re.findall(r"\]\(([^()\s]+)\)", doc.read_text()):
                if not ("://" in link or link.startswith("#")):
                    self.assertTrue((doc.parent / link.split("#")[0]).exists(), (doc, link))

    def test_packaged_text_is_english(self):
        ignored_dirs = {".git", ".venv", "__pycache__", ".pytest_cache"}
        for directory, subdirs, files in os.walk(ROOT):
            subdirs[:] = sorted(set(subdirs) - ignored_dirs)
            for name in sorted(files):
                file = Path(directory) / name
                relative = file.relative_to(ROOT).as_posix()
                if relative == "README.zh-CN.md" or name == ".DS_Store" or file.suffix == ".pyc":
                    continue
                with self.subTest(file=relative):
                    self.assertNotRegex(relative, HAN)
                    if file.suffix == ".xmind":
                        with ZipFile(file) as archive:
                            for member in archive.namelist():
                                self.assertNotRegex(member, HAN)
                                if member.endswith(".json"):
                                    self.assertNotRegex(
                                        json.dumps(json.loads(archive.read(member)), ensure_ascii=False),
                                        HAN, f"{relative}:{member}",
                                    )
                        continue
                    try:
                        content = file.read_text(encoding="utf-8")
                    except UnicodeDecodeError:
                        continue
                    if file.suffix == ".json":
                        content = json.dumps(json.loads(content), ensure_ascii=False)
                    self.assertNotRegex(content, HAN)
