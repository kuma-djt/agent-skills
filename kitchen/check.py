"""Is the kitchen kit present in a project, and is its gate.toml usable?

Usage:
  python3 check.py [PATH]          report on the project at PATH (default: the current folder)
  python3 check.py --init [PATH]   first copy in every kit file the project is missing, then report

--init never overwrites a file that exists. Exit 0 when everything is present and valid,
1 otherwise, with one line per problem. Standard library only (Python 3.11 or later).
"""

import argparse
import re
import shutil
import sys
import tomllib
from pathlib import Path

TEMPLATE = Path(__file__).resolve().parent / "template"
FILES = ["docs/standing-rules.md", "docs/intent.md", "docs/pr-gate.md", "gate.toml"]
AUTONOMY = {"drive", "merge-safe", "auto"}
TABLES = ["kitchen", "checks", "hard_stops", "shortcuts", "lines", "review", "look"]
PLACEHOLDER = "replace with this project's"


def init(root):
    """Copy each kit file the project lacks from the template. Returns the paths copied."""
    copied = []
    for name in FILES:
        target = root / name
        if not target.exists():
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(TEMPLATE / name, target)
            copied.append(name)
    return copied


def regex_problems(where, patterns):
    if not isinstance(patterns, list) or not all(isinstance(p, str) for p in patterns):
        return [f"{where} must be a list of strings"]
    problems = []
    for p in patterns:
        try:
            re.compile(p)
        except re.error as e:
            problems.append(f"{where}: {p!r} is not a valid regular expression ({e})")
    return problems


def gate_problems(text):
    """Every problem with a gate.toml's contents, as plain sentences. Empty when it is usable."""
    try:
        gate = tomllib.loads(text)
    except tomllib.TOMLDecodeError as e:
        return [f"gate.toml does not parse: {e}"]
    # Every check below reads these as tables, so a wrongly typed one is reported on its own.
    problems = [f"gate.toml: [{t}] must be a table" for t in TABLES if not isinstance(gate.get(t, {}), dict)]
    lines = gate.get("hard_stop_lines", [])
    if not isinstance(lines, list) or not all(isinstance(stop, dict) for stop in lines):
        problems.append("gate.toml: [[hard_stop_lines]] must be tables, each with a pattern and what it means")
    if problems:
        return problems
    kitchen = gate.get("kitchen", {})
    if kitchen.get("version") != 1:
        problems.append("gate.toml: [kitchen] version must be 1")
    if not isinstance(kitchen.get("autonomy"), str) or kitchen["autonomy"] not in AUTONOMY:
        problems.append(f"gate.toml: [kitchen] autonomy must be one of {', '.join(sorted(AUTONOMY))}")
    run = gate.get("checks", {}).get("run")
    if not isinstance(run, list) or not run or not all(isinstance(c, str) and c.strip() for c in run):
        problems.append("gate.toml: [checks] run must list at least one command")
    elif any(PLACEHOLDER in c for c in run):
        problems.append("gate.toml: [checks] run still holds the template's placeholder")
    for meaning, patterns in gate.get("hard_stops", {}).items():
        problems += regex_problems(f"gate.toml: [hard_stops] {meaning!r}", patterns)
    for i, stop in enumerate(gate.get("hard_stop_lines", [])):
        where = f"gate.toml: [[hard_stop_lines]] {i + 1}"
        if not isinstance(stop.get("means"), str) or not isinstance(stop.get("pattern"), str):
            problems.append(f"{where} needs a pattern and what it means")
            continue
        problems += regex_problems(where, [stop["pattern"], stop.get("paths", "")])
        if stop.get("signs", "+") not in ("+", "+-"):
            problems.append(f'{where}: signs must be "+" or "+-"')
    shortcuts = gate.get("shortcuts", {})
    if not all(isinstance(v, str) for v in shortcuts.values()):
        problems.append("gate.toml: [shortcuts] maps each pattern to what it means")
    else:
        problems += regex_problems("gate.toml: [shortcuts]", list(shortcuts))
    exempt = gate.get("lines", {}).get("exempt", [])
    if not isinstance(exempt, list) or not all(isinstance(p, str) for p in exempt):
        problems.append("gate.toml: [lines] exempt must be a list of file paths")
    wait = gate.get("review", {}).get("codex_wait_minutes", 0)
    if not isinstance(wait, int) or isinstance(wait, bool) or wait < 0:
        problems.append("gate.toml: [review] codex_wait_minutes must be a whole number, 0 for no wait")
    look = gate.get("look", {})
    if "paths" not in look:
        problems.append("gate.toml: [look] paths is missing (an empty list says the project has no look to protect)")
    else:
        problems += regex_problems("gate.toml: [look] paths", look["paths"])
    avoid = look.get("avoid", {})
    if not isinstance(avoid, dict) or not all(isinstance(v, str) for v in avoid.values()):
        problems.append("gate.toml: [look.avoid] maps each pattern to what it means")
    else:
        problems += regex_problems("gate.toml: [look.avoid]", list(avoid))
    return problems


def check(root):
    """Every problem with the kit in the project at root. Empty when the kit is present and valid."""
    problems = [f"missing {name}" for name in FILES if not (root / name).is_file()]
    gate = root / "gate.toml"
    if gate.is_file():
        problems += gate_problems(gate.read_text(encoding="utf-8"))
    return problems


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("path", nargs="?", default=".")
    parser.add_argument("--init", action="store_true", help="copy in missing kit files first")
    args = parser.parse_args()
    root = Path(args.path)
    if not root.is_dir():
        sys.exit(f"{root} is not a folder")
    if args.init:
        for name in init(root):
            print(f"copied {name} from the template: fill it in")
    problems = check(root)
    for p in problems:
        print(f"not ready: {p}")
    if not problems:
        print("kitchen kit present")
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
