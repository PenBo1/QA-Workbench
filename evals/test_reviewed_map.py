"""Verify the native teaching artifact and refuse changed design data before export."""

import json
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
from zipfile import ZipFile


ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "qa-generate-test-cases"


@unittest.skipUnless(shutil.which("xmind"), "official Xmind CLI required")
class ReviewedMapTests(unittest.TestCase):
    def test_native_map_matches_approved_cases_and_rejects_an_oracle_change(self):
        with TemporaryDirectory() as temp:
            work = Path(temp)
            plan = work / "plan.json"
            document = json.loads((SKILL / "references/login-example.json").read_text())
            plan.write_text(json.dumps(document))
            table = work / "verified.json"
            command = [sys.executable, "-B", str(SKILL / "scripts/case_exchange.py"),
                       "xmind-to-table", str(SKILL / "assets/sign-in-design.xmind"), str(plan)]
            subprocess.run(command + [str(table)], check=True, capture_output=True)
            self.assertEqual(len(json.loads(table.read_text())["rows"]), 13)
            document["modules"][0]["scenarios"][0]["cases"][0]["expected"][0]["text"] = "Changed result"
            plan.write_text(json.dumps(document))
            stale = work / "stale.json"
            result = subprocess.run(command + [str(stale)], capture_output=True, text=True)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("LOGIN_001", result.stderr)
            self.assertFalse(stale.exists())

    def test_packaged_maps_use_native_markers_and_short_titles(self):
        for relative in ("skills/qa-generate-test-cases/assets/case-template.xmind",
                         "skills/qa-generate-test-cases/assets/sign-in-design.xmind",
                         "skills/qa-plan-testing/assets/quantity-design.xmind"):
            with self.subTest(asset=relative), ZipFile(ROOT / relative) as archive:
                sheets = json.loads(archive.read("content.json"))
                root = sheets[0]["rootTopic"]
                cases = [case for group in root["children"]["attached"]
                         for case in group["children"]["attached"]]
                self.assertTrue(cases)
                for case in cases:
                    self.assertNotIn("→", case["title"])
                    self.assertTrue(any(m["markerId"].startswith("priority-")
                                        for m in case["markers"]))
                    for leaf in case["children"]["attached"]:
                        self.assertNotRegex(leaf["title"], r"[\u2705\u274c\u26a0\ufe0f]")
                        if leaf["title"].startswith("Pending:"):
                            self.assertIn("flag-yellow", [m["markerId"] for m in leaf["markers"]])
