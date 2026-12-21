# Kitchen kit

A small kit that lets every project run the same build loop: plan, design, build, document, commit, gate, report. The owner steers at three points (the intent, the look and feel, and the hard stops before merge) and everything between runs on its own.

Each project keeps only what is its own, in four files:

| File | What it holds |
|---|---|
| `docs/standing-rules.md` | The rules every agent reads first, numbered, each with its reason |
| `docs/intent.md` | The north star, locked decisions and taste picks. Only the owner's words lock a line |
| `docs/pr-gate.md` | How a PR is judged, and the ledger of misses with the check that now holds each |
| `gate.toml` | The project's checks, its hard stops, its look-and-feel paths, and how much may run on its own |

## Start a project on the kit

```
python3 kitchen/check.py --init path/to/project
```

This copies in every kit file the project is missing (it never overwrites one), then reports what is still not ready. Fill in the files until the report says `kitchen kit present`.

## Check a project

```
python3 kitchen/check.py path/to/project
```

Exit 0 when the kit is present and `gate.toml` is usable, 1 with one line per problem otherwise. Run it at the start of any session in a project, and across every project on a schedule, so a project that drifts off the kit shows up the same week.

## Tests

```
cd kitchen && python3 -m unittest test_check.py
```
