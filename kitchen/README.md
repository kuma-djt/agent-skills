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

To make a new project's chats run this way from the first message, give it the instructions block or the opening prompt in [start.md](start.md).

## Check a project

```
python3 kitchen/check.py path/to/project
```

Exit 0 when the kit is present and `gate.toml` is usable, 1 with one line per problem otherwise. Run it at the start of any session in a project, and across every project on a schedule, so a project that drifts off the kit shows up the same week.

## The gate

`gate.py` is the PR gate every kitchen repo runs: claims anchored to real checks, review threads resolved, no shortcuts in added lines, screenshots for a look change, none of the repo's `[look.avoid]` patterns added to a look path, and the hard stops listed on every run. What differs between repos comes from its `gate.toml`.

```
python3 kitchen/gate.py --body pr-body.md --base origin/main   # locally, before pushing
python3 kitchen/gate.py                                         # in CI, on a pull_request event
python3 kitchen/gate.py --ready N --repo owner/name             # can PR N merge, as GitHub shows it now?
```

`--ready` exits 0 when the PR can merge with no hard stop, 2 when it can merge but the owner merges it, 1 when it cannot merge yet. A repo's CI should run it from a pinned commit of this repo, so a change here never changes a repo's gate without a reviewed change there.

## Tests

```
cd kitchen && python3 -m unittest test_check.py test_gate.py
```
