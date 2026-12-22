"""Run with python3 -I tools/tests/test_measures.py from the transformation repository."""

import io
import json
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import measures  # noqa: E402
import plant  # noqa: E402


class Measures(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.fixture = self.root / "defects.json"
        self.cases = [
            {"name": "clean control", "expect": None},
            {"name": "S1: a workflow condition", "expect": "workflow refusal"},
            {"name": "missing release", "law": "F1", "expect": "F1: missing release"},
        ]
        self.fixture.write_text(json.dumps({"cases": self.cases}))
        self.output = self.root / "checks.txt"

    def report(self, outcomes, extra=""):
        with self.output.open("w") as out, redirect_stdout(out):
            plant.report(self.cases, outcomes)
            print(extra)

    def check(self, expected):
        out = io.StringIO()
        with redirect_stdout(out):
            result = measures.main(["measures", str(HERE.parents[1] / "catalogs/COHERENCE_LAWS.md"),
                                    str(self.root), "--defects", str(self.fixture)])
        self.assertEqual(result, expected, out.getvalue())
        return out.getvalue()

    def test_separates_behavior_controls_and_explicit_laws(self):
        self.report([True] * 3, """federation one: 2 cases, 0 failed, 1 blocked
federation link: 1 cases, 0 failed, 0 blocked
elsewhere SW-1: another suite
3 cases run, 0 failed
4 of 4 cases pass their run on snapshot example
27 cases, 0 failed""")
        text = self.check(0)
        self.assertIn("10 executed, 10 passed, 0 failed, 1 blocked, 1 assigned elsewhere", text)
        self.assertIn("2 of 2 planted defects refused", text)
        self.assertIn("1 of 1 admitted", text)
        self.assertIn("law coverage: 1 of", text)
        self.assertIn("covered: F1;", text)

    def test_failed_control_is_not_an_escape(self):
        self.report([False, True, True])
        text = self.check(1)
        self.assertIn("0 of 1 admitted, 1 failed", text)
        self.assertIn("escapes: 0 unplanned", text)

    def test_failed_refusal_earns_no_coverage(self):
        self.report([True, True, False])
        text = self.check(1)
        self.assertIn("law coverage: 0 of", text)
        self.assertIn("escapes: 1 unplanned", text)

    def test_failed_behavior_does_not_inflate_defects(self):
        self.report([True] * 3, "federation one: 3 cases, 1 failed, 1 blocked")
        text = self.check(1)
        self.assertIn("3 executed, 2 passed, 1 failed, 1 blocked", text)
        self.assertIn("escapes: 0 unplanned", text)

    def test_refuses_unknown_laws_and_control_claims(self):
        for case, law in [(self.cases[2], "unknown"), (self.cases[0], "F1")]:
            case["law"] = law
            self.fixture.write_text(json.dumps(self.cases))
            self.report([True] * 3)
            self.assertIn("refused:", self.check(1))

    def test_refuses_absent_stale_partial_or_duplicate_results(self):
        self.assertIn("missing", self.check(1))
        self.report([True])
        self.assertIn("incomplete", self.check(1))
        self.report([True] * 3)
        self.output.write_text(self.output.read_text() * 2)
        self.assertIn("duplicate", self.check(1))
        self.cases[2]["law"] = "F6"
        self.report([True] * 3)
        self.assertIn("stale", self.check(1))


if __name__ == "__main__":
    unittest.main()
