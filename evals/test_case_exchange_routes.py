"""The table exchange CLI must never create or overwrite an XMind file."""

from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest


SKILL = Path(__file__).resolve().parents[1] / "skills" / "qa-generate-test-cases"
EXCHANGE = [sys.executable, "-B", str(SKILL / "scripts" / "case_exchange.py")]
PLAN = str(SKILL / "references" / "subday-cases.json")


class CaseExchangeRoutesTest(unittest.TestCase):
    def test_legacy_native_writer_is_unavailable(self):
        with TemporaryDirectory() as folder:
            target = Path(folder) / "cases.xmind"
            result = subprocess.run(EXCHANGE + ["plan-to-xmind", PLAN, str(target)],
                                    capture_output=True, text=True)
            self.assertNotEqual(result.returncode, 0)
            self.assertFalse(target.exists())

    def test_table_exports_reject_native_extension(self):
        with TemporaryDirectory() as folder:
            target = Path(folder) / "cases.XMIND"
            for route in ("plan-to-table", "plan-to-markdown", "plan-to-yaml"):
                with self.subTest(route=route):
                    result = subprocess.run(EXCHANGE + [route, PLAN, str(target)],
                                            capture_output=True, text=True)
                    self.assertNotEqual(result.returncode, 0)
                    self.assertFalse(target.exists())
            md = Path(folder) / "cases.md"
            subprocess.run(EXCHANGE + ["plan-to-markdown", PLAN, str(md)], check=True,
                           capture_output=True)
            self.assertIn("DEMO-PKG-06", md.read_text(encoding="utf-8"))
