import tempfile
import unittest
from pathlib import Path

import check

GOOD = """
[kitchen]
version = 1
autonomy = "drive"
[checks]
run = ["cargo test"]
[hard_stops]
"a dependency" = ['(^|/)Cargo\\.toml$']
[look]
paths = []
"""


class GateToml(unittest.TestCase):
    def test_a_filled_in_gate_has_no_problems(self):
        self.assertEqual(check.gate_problems(GOOD), [])

    def test_the_template_is_not_ready_until_its_checks_are_filled_in(self):
        problems = check.gate_problems((check.TEMPLATE / "gate.toml").read_text())
        self.assertEqual(problems, ["gate.toml: [checks] run still holds the template's placeholder"])

    def test_an_unknown_autonomy_is_refused(self):
        problems = check.gate_problems(GOOD.replace('"drive"', '"yolo"'))
        self.assertTrue(any("autonomy" in p for p in problems))

    def test_a_bad_regular_expression_is_named(self):
        problems = check.gate_problems(GOOD.replace("paths = []", "paths = ['src/(']"))
        self.assertTrue(any("'src/('" in p for p in problems))

    def test_a_missing_look_section_is_refused(self):
        problems = check.gate_problems(GOOD.replace("[look]\npaths = []", ""))
        self.assertTrue(any("[look] paths is missing" in p for p in problems))

    def test_look_avoid_maps_valid_patterns_to_what_they_mean(self):
        self.assertEqual(check.gate_problems(GOOD + "[look.avoid]\n'-gradient\\(' = \"a gradient\"\n"), [])
        self.assertTrue(any("[look.avoid] maps" in p for p in check.gate_problems(GOOD + "[look.avoid]\nx = 1\n")))
        self.assertTrue(any("[look.avoid]" in p and "not a valid" in p
                            for p in check.gate_problems(GOOD + "[look.avoid]\n'a(' = \"x\"\n")))

    def test_a_wrongly_typed_section_or_value_is_reported_not_raised(self):
        cases = {
            "kitchen = 1\n": "[kitchen] must be a table",
            'checks = "cargo test"\n': "[checks] must be a table",
            "look = []\n": "[look] must be a table",
            'hard_stop_lines = ["x"]\n': "[[hard_stop_lines]] must be tables",
        }
        for toml, problem in cases.items():
            self.assertTrue(any(problem in p for p in check.gate_problems(toml)), toml)
        problems = check.gate_problems(GOOD.replace('autonomy = "drive"', 'autonomy = ["drive"]'))
        self.assertTrue(any("autonomy must be one of" in p for p in problems))

    def test_a_file_that_does_not_parse_says_so(self):
        self.assertTrue(check.gate_problems("[kitchen")[0].startswith("gate.toml does not parse"))


class Project(unittest.TestCase):
    def test_an_empty_project_lists_every_missing_file(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertEqual(check.check(Path(d)), [f"missing {f}" for f in check.FILES])

    def test_init_fills_the_gaps_and_never_overwrites(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / "docs").mkdir()
            (root / "docs/intent.md").write_text("ours")
            copied = check.init(root)
            self.assertNotIn("docs/intent.md", copied)
            self.assertEqual((root / "docs/intent.md").read_text(), "ours")
            self.assertEqual(sorted(copied), sorted(set(check.FILES) - {"docs/intent.md"}))
            (root / "gate.toml").write_text(GOOD)
            self.assertEqual(check.check(root), [])


if __name__ == "__main__":
    unittest.main()
