"""Black-box regression checks for project installation and large text exports."""

from pathlib import Path
import json
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest


ROOT = Path(__file__).resolve().parents[1]


class ReleaseRegressionTests(unittest.TestCase):
    def test_preview_upgrade_and_conflict_preserve_project_edits(self):
        with TemporaryDirectory() as temp:
            folder = Path(temp)
            package = folder / "package"
            shutil.copytree(ROOT / "skills", package / "skills")
            (package / "scripts").mkdir()
            helper = package / "scripts" / "install_project_skills.py"
            shutil.copy2(ROOT / "scripts" / helper.name, helper)
            project = folder / "application"
            project.mkdir()
            command = [sys.executable, "-B", str(helper), "--platform", "kiro", "--project", str(project)]
            discovery = project / ".kiro" / "skills"
            def run(*args, success=True):
                result = subprocess.run(command + list(args), capture_output=True, text=True)
                self.assertEqual(result.returncode == 0, success, result.stderr)
                return result.stdout
            run()
            self.assertFalse(discovery.exists())
            run("--apply")
            installed_entries = {p.parent.name for p in discovery.glob("*/SKILL.md")}
            source_entries = {p.parent.name for p in (package / "skills").glob("*/SKILL.md")}
            self.assertEqual(installed_entries, source_entries)
            self.assertIn("current", run("--apply"))
            original = package / "skills/qa-pytest/SKILL.md"
            original.write_text(original.read_text() + "\nUpdated source.\n")
            run("--apply", success=False)
            run("--update", "--apply")
            installed = discovery / "qa-pytest/SKILL.md"
            self.assertEqual(installed.read_bytes(), original.read_bytes())
            installed.write_text("Local owner edit.\n")
            run("--update", "--apply", success=False)
            self.assertEqual(installed.read_text(), "Local owner edit.\n")

    def test_excel_size_limits_do_not_restrict_markdown(self):
        with TemporaryDirectory() as temp:
            folder = Path(temp)
            skill = ROOT / "skills/qa-generate-test-cases"
            doc = json.loads((skill / "references/subday-cases.json").read_text())
            doc["modules"][0]["scenarios"][0]["cases"][0]["data"] = ["a" * 33000]
            plan = folder / "large.json"
            plan.write_text(json.dumps(doc))
            cli = [sys.executable, "-B", str(skill / "scripts/case_exchange.py")]
            subprocess.run(cli + ["plan-to-markdown", str(plan), str(folder / "cases.md")],
                           check=True, capture_output=True)
            out = folder / "table.json"
            trial = subprocess.run(cli + ["plan-to-table", str(plan), str(out)],
                                   capture_output=True, text=True)
            self.assertNotEqual(trial.returncode, 0)
            self.assertIn("Excel cell limit", trial.stderr)
            self.assertFalse(out.exists())
