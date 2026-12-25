"""Tests for gate.py, on hand-written diffs, comments, check runs and settings.

Run from this folder: python3 -m unittest test_gate.py
"""

import os
import subprocess
import sys
import tempfile
import tomllib
import unittest

import gate

SETTINGS = """
[kitchen]
version = 1
autonomy = "drive"
[checks]
run = ["true"]
[hard_stops]
"a dependency" = ['(^|/)package\\.json$']
[[hard_stop_lines]]
pattern = "gate: allow"
means = "a `gate: allow` exception"
[[hard_stop_lines]]
pattern = '\\bVERSION\\b'
signs = "+-"
means = "the version"
[look]
paths = ['^app/.*\\.css$']
"""
CONFIG = gate.Config(tomllib.loads(SETTINGS))
HEAD = "deec709ec94d5f4e2868a75f2cc6ce671f23846b"


def stops(path, *lines):
    """Hard stops for one changed file, its lines given as '+added' or '-removed'."""
    return gate.hard_stops(CONFIG, {path}, [(path, line[0], line[1:]) for line in lines])


def comment(body, login=gate.CODEX, kind="Bot"):
    return {"body": body, "user": {"login": login, "type": kind}}


def state(status, sha=HEAD):
    return f'<!-- codex-review-state:v1 {{"code_review":{{"commit_sha":"{sha}","status":"{status}"}}}} -->'


def run(id, name, conclusion, status="completed"):
    return {"id": id, "name": name, "conclusion": conclusion, "status": status}


class HardStops(unittest.TestCase):
    def test_the_kit_files_are_always_hard_stops(self):
        bare = gate.Config(tomllib.loads('[look]\npaths = []\n'))
        for path, what in [("docs/standing-rules.md", "a standing rule"), ("docs/intent.md", "the intent"),
                           ("gate.toml", "the gate settings")]:
            self.assertEqual(gate.hard_stops(bare, {path}, []), [f"{what}: {path}"])

    def test_listed_paths_lines_and_the_look_are_hard_stops(self):
        self.assertEqual(stops("web/package.json", "+x"), ["a dependency: web/package.json"])
        self.assertEqual(stops("app/site.css", "+a{}"), ["the look: app/site.css"])
        self.assertEqual(stops("src/a.ts", "+x(); // gate: allow reason"), ["a `gate: allow` exception: src/a.ts"])
        self.assertEqual(stops("src/a.ts", "-const VERSION = 1"), ["the version: src/a.ts"])

    def test_a_deleted_or_empty_file_is_still_a_hard_stop(self):
        self.assertEqual(stops("package.json", "-x"), ["a dependency: package.json"])
        self.assertEqual(stops("package.json"), ["a dependency: package.json"])

    def test_removing_a_gate_allow_is_not_a_hard_stop(self):
        self.assertEqual(stops("src/a.ts", "-x(); // gate: allow old"), [])

    def test_the_gate_s_own_files_may_name_its_words(self):
        self.assertEqual(stops("docs/pr-gate.md", "+gate: allow, VERSION"), [])


class Hygiene(unittest.TestCase):
    def test_an_added_shortcut_fails_and_a_removed_one_does_not(self):
        self.assertEqual(len(gate.check_hygiene(CONFIG, [("src/a.ts", "+", "// TODO later")])), 1)
        self.assertEqual(gate.check_hygiene(CONFIG, [("src/a.ts", "-", "// TODO later")]), [])

    def test_gate_allow_keeps_a_shortcut_and_the_gate_s_files_are_exempt(self):
        self.assertEqual(gate.check_hygiene(CONFIG, [("src/a.ts", "+", "// TODO x gate: allow tracked")]), [])
        self.assertEqual(gate.check_hygiene(CONFIG, [("docs/pr-gate.md", "+", "TODO")]), [])

    def test_a_repo_s_own_shortcuts_replace_the_default(self):
        rust = gate.Config(tomllib.loads(SETTINGS + "[shortcuts]\n'\\bdbg!\\(' = \"debug output\"\n"))
        self.assertEqual(gate.check_hygiene(rust, [("a.rs", "+", "dbg!(x);")]), ["a.rs adds debug output: dbg!(x);"])
        self.assertEqual(gate.check_hygiene(rust, [("a.rs", "+", "// TODO")]), [])


class Look(unittest.TestCase):
    def test_a_look_change_needs_screenshots_in_the_body(self):
        self.assertEqual(len(gate.check_look(CONFIG, {"app/site.css"}, "## Claims\n- x")), 1)
        self.assertEqual(gate.check_look(CONFIG, {"app/site.css"}, "Before ![b](https://x/b.png)"), [])
        self.assertEqual(gate.check_look(CONFIG, {"app/site.css"}, '<img src="a.png">'), [])

    def test_other_changes_need_none(self):
        self.assertEqual(gate.check_look(CONFIG, {"src/a.ts"}, ""), [])

    def test_a_look_path_may_not_add_what_the_ui_rules_rule_out(self):
        ruled = gate.Config(tomllib.loads(SETTINGS + "[look.avoid]\n'-gradient\\(' = \"a gradient\"\n"))
        added = "background: linear-gradient(red, blue);"
        self.assertEqual(gate.check_look_lines(ruled, [("app/site.css", "+", added)]),
                         [f"app/site.css adds a gradient: {added}"])
        self.assertEqual(gate.check_look_lines(ruled, [("app/site.css", "-", added)]), [])
        self.assertEqual(gate.check_look_lines(ruled, [("src/a.ts", "+", added)]), [])
        self.assertEqual(gate.check_look_lines(ruled, [("app/site.css", "+", added + " /* gate: allow brief */")]), [])
        self.assertEqual(gate.check_look_lines(CONFIG, [("app/site.css", "+", added)]), [])


class Codex(unittest.TestCase):
    def test_codex_is_off_unless_asked_for(self):
        self.assertEqual(CONFIG.codex_wait, 0)
        waits = gate.Config(tomllib.loads(SETTINGS + "[review]\ncodex_wait_minutes = 30\n"))
        self.assertEqual(waits.codex_wait, 1800)

    def test_status_comes_from_codex_s_latest_summary(self):
        comments = [comment(state("completed")), comment("thanks"), comment(state("in_progress"))]
        self.assertEqual(gate.codex_status(comments, HEAD, "main"), "in_progress")
        self.assertEqual(gate.codex_status(comments[:2], HEAD, "main"), "completed")

    def test_no_summary_is_none(self):
        self.assertIsNone(gate.codex_status([comment("hello")], HEAD, "main"))

    def test_a_review_of_an_older_commit_does_not_count(self):
        self.assertIsNone(gate.codex_status([comment(state("completed", sha="075f4e8"))], HEAD, "main"))

    def test_a_copied_state_block_does_not_count(self):
        self.assertIsNone(gate.codex_status([comment(state("completed"), login="someone", kind="User")], HEAD, "main"))
        self.assertIsNone(gate.codex_status([comment(state("completed"), kind="User")], HEAD, "main"))


class RedChecks(unittest.TestCase):
    def test_only_the_newest_run_of_each_check_counts(self):
        runs = [run(1, "gate", "failure"), run(2, "gate", "success"), run(3, "test", "success")]
        self.assertEqual(gate.red_checks(runs), [])

    def test_a_newer_red_or_running_run_is_reported(self):
        runs = [run(1, "gate", "success"), run(2, "gate", "failure"), run(3, "test", None, "in_progress")]
        self.assertEqual(gate.red_checks(runs), ["gate: failure", "test: in_progress"])

    def test_skipped_and_neutral_are_green(self):
        self.assertEqual(gate.red_checks([run(1, "a", "skipped"), run(2, "b", "neutral")]), [])


class ReadsGit(unittest.TestCase):
    """The gate's git reads on a real repository."""

    def in_repo(self, work):
        cwd = os.getcwd()
        with tempfile.TemporaryDirectory() as repo:
            os.chdir(repo)
            try:
                gate.git("init", "-q", "-b", "main")
                return work()
            finally:
                os.chdir(cwd)

    @staticmethod
    def commit(path, text, mode="a"):
        os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
        with open(path, mode, encoding="utf-8") as f:
            f.write(text)
        gate.git("add", path)
        gate.git("-c", "user.name=t", "-c", "user.email=t@t", "commit", "-q", "-m", path)
        return gate.git("rev-parse", "HEAD").strip()

    def test_a_review_carries_over_a_merge_of_main_but_not_a_new_change(self):
        def work():
            self.commit("main.txt", "1\n")
            gate.git("checkout", "-q", "-b", "pr")
            reviewed = self.commit("pr.txt", 'x = "a b"\n')
            gate.git("checkout", "-q", "main")
            main = self.commit("main.txt", "2\n")
            gate.git("checkout", "-q", "pr")
            gate.git("-c", "user.name=t", "-c", "user.email=t@t", "merge", "-q", "--no-edit", "main")
            updated = gate.git("rev-parse", "HEAD").strip()
            spaced = self.commit("pr.txt", 'x = "ab"\n', "w")
            pushed = self.commit("pr.txt", "b\n")
            review = [comment(state("completed", sha=reviewed))]
            return [gate.codex_status(review, c, main) for c in (updated, spaced, pushed)]

        # White space counts: inside a string it changes what the program holds.
        self.assertEqual(self.in_repo(work), ["completed", None, None])

    def test_unusual_file_names_keep_their_hard_stops(self):
        def work():
            self.commit("README", "x\n")
            open("package.json", "w").close()
            os.makedirs("app/thème")
            with open("app/thème/new look.css", "w", encoding="utf-8") as f:
                f.write("a{}\n")
            gate.git("add", ".")
            gate.git("-c", "user.name=t", "-c", "user.email=t@t", "commit", "-q", "-m", "x")
            paths = gate.changed_paths("HEAD~1")
            return gate.hard_stops(CONFIG, paths, gate.changed_lines(paths, "HEAD~1"))

        self.assertEqual(self.in_repo(work), ["a dependency: package.json", "the look: app/thème/new look.css"])

    def test_a_file_that_is_not_utf8_is_read_and_its_bytes_still_count(self):
        def work():
            def latin1(name, text):
                with open(os.fsdecode(name), "w", encoding="latin-1") as f:
                    f.write(text)
                gate.git("add", ".")
                gate.git("-c", "user.name=t", "-c", "user.email=t@t", "commit", "-q", "-m", "x")
                return gate.git("rev-parse", "HEAD").strip()

            main = self.commit("README", "x\n")
            first = latin1(b"caf\xe9.txt", "VERSION \xe9\n")
            paths = gate.changed_paths(main)
            stops = gate.hard_stops(CONFIG, paths, gate.changed_lines(paths, main))
            second = latin1(b"caf\xe9.txt", "VERSION \xe8\n")
            return len(stops), gate.same_change(first, first, main), gate.same_change(first, second, main)

        self.assertEqual(self.in_repo(work), (1, True, False))

    def test_a_shortcut_beside_bytes_that_are_not_utf8_is_printed(self):
        def work():
            self.commit("gate.toml", SETTINGS)
            with open("a.csv", "wb") as f:
                f.write(b"TODO \xff\n")
            gate.git("add", ".")
            gate.git("-c", "user.name=t", "-c", "user.email=t@t", "commit", "-q", "-m", "x")
            self.commit("body.md", "")
            return subprocess.run([sys.executable, gate.__file__, "--body", "body.md", "--base", "HEAD~2"],
                                  capture_output=True, encoding="utf-8")

        done = self.in_repo(work)
        self.assertIn("a.csv adds a deferred fix: TODO \\udcff", done.stdout, done.stderr)

    def test_tests_functions_jobs_and_files_are_anchors(self):
        def work():
            self.commit("src/a.rs", "fn a_quarantined_unit_goes_alone() {}\n")
            self.commit("lib/b.test.ts", "test('a filtered area falls back to all', () => {})\n")
            self.commit("ci/c.py", "def test_the_gate_reads_pages(): pass\n")
            self.commit(".github/workflows/ci.yml", "jobs:\n  schemas:\n    name: published schemas match\n")
            return gate.known_anchors()

        known = self.in_repo(work)
        for name in ["a_quarantined_unit_goes_alone", "a filtered area falls back to all",
                     "test_the_gate_reads_pages", "schemas", "published schemas match", "src/a.rs"]:
            self.assertIn(name, known)


class Settings(unittest.TestCase):
    def test_an_unusable_gate_toml_stops_the_gate_with_every_problem_named(self):
        with tempfile.NamedTemporaryFile("w", suffix=".toml", delete=False) as f:
            f.write(SETTINGS.replace('signs = "+-"', 'signs = "-"'))
        try:
            with self.assertRaises(SystemExit) as stopped:
                gate.load(f.name)
            self.assertIn('signs must be "+" or "+-"', str(stopped.exception.code))
        finally:
            os.unlink(f.name)

    def test_a_repo_without_the_kit_is_told_so(self):
        with self.assertRaises(SystemExit) as stopped:
            gate.load("/nonexistent/gate.toml")
        self.assertIn("kitchen kit", str(stopped.exception.code))


if __name__ == "__main__":
    unittest.main()
