---
name: "root-cause"
description: "Use when an agent hits a bug, failure or repeated mistake in a build: fix the root cause in the fewest lines, instead of adding rules, docs or MD instructions to work around it."
---

# Root cause

When something breaks, fix why it broke. Keep the codebase simple, reliable, scalable and maintainable.

## The failure this prevents

Agents tend to answer a problem by writing a rule: a new line in CLAUDE.md, a README warning, a "NEVER do X" instruction, a guard clause around the symptom. Each one feels safe. Together they pile up into absolute, restrictive instructions that conflict, go stale, and hide the real defect. Prefer the fix to the rule.

## How to work a problem

1. **Reproduce it.** Get the smallest case that shows the failure. If you can't reproduce it, say so before changing anything.
2. **Find the cause.** Ask why until the answer is a line of code, a data shape, a config value or a wrong assumption, not "the agent should have known." Read the code path; don't guess from the error message.
3. **Fix it at the source.** Change the thing that is wrong, in as few lines as the fix needs. Removing or simplifying code is often the fix. A guard downstream of the cause is a workaround, not a fix.
4. **Prove it.** Show the reproduction now passes. Add a test only if it would catch this coming back and isn't redundant with an existing one.
5. **Report.** One or two sentences: what broke, the root cause, what changed, how you checked.

## If a code graph is on the machine

Optional. If `codegraph` runs and the repo has a `.codegraph/` folder, use it at step 2 to see how far the suspect code reaches before reading files one by one. Run `codegraph sync` first if files changed since the index was built.

- `codegraph callers <name> -f <file>`: who calls it. Most useful when the name is short or common and a text search drowns in hits.
- `codegraph impact <name> -f <file>`: everything downstream of a change, in one answer.
- `codegraph affected <files>`: which test files to run at step 4.

Treat the answer as a lead, not proof. Calls made through a trait or interface are often missing (in one Rust repo it listed 2 where a text search found more than a dozen), so confirm with a text search before saying nothing else calls something. With no graph, skip this; the steps above stand alone. Leave `codegraph install` to the user, because it edits agent config files.

## On docs and instructions

- Don't add a rule, warning or MD instruction to cover a bug the code could fix.
- Don't write instructions as absolutes (always, never, must) unless a real external constraint demands it, and say what that constraint is.
- When guidance does help, explain the why in plain words so a reader can judge edge cases. Keep it next to the code it describes.
- If you find an existing rule that only exists to work around a bug you just fixed, propose removing it.

## When the root cause is out of reach

Sometimes the cause sits in a dependency, a platform limit or someone else's system. Then a workaround is fine: keep it small, comment why it exists and what would let you remove it, and tell the user the real cause.

## Smell test before you finish

- Did the diff get smaller or stay small?
- Would this fix still make sense to someone who never saw the bug?
- Did you add any rule an agent has to remember? If yes, could code enforce it instead?