# Starting a project on the kit

Three things to copy: an instructions block, an opening prompt that sets it up, and a short lead-in for a prompt that already says the job. The instructions block goes into a project's standing instructions (a Claude project's instructions, a `CLAUDE.md`, an `AGENTS.md`), so every chat in the project starts from it. The opening prompt is for a project whose instructions you cannot set ahead of time: paste it as the first message, and it sets the instructions up itself.

Fill in the lines in angle brackets. Leave the rest as it is unless the project needs something different, and say why in the project's `docs/standing-rules.md` when it does.

## Instructions block

```
Intent: <one line: what this is for and what good looks like>
Line: <ship or manage>. State: <active, testing or parked>.

How work runs here:
- Read docs/standing-rules.md, docs/intent.md and docs/pr-gate.md before changing anything. If the repo has none, say so before doing anything else.
- At the start of a session in a repo, run kitchen/check.py from github.com/kuma-djt/agent-skills against it and report what it says.
- New feature or new direction: restate the intent and list assumptions first, and wait for the owner's answers. A fix or a small change goes straight to work.
- While building: fix a failure at its cause, not around it. Look for the smaller version of every change before committing it.
- Commit in steps, each one passing the checks in gate.toml. Stage named paths only.
- Before calling work ready, run the gate (kitchen/gate.py) and report its result, with every hard stop named.
- The owner decides: the intent, the look and feel (options with pictures before building), and every hard stop the gate lists. Everything between those runs without asking.
- Only the owner's own words lock a line in docs/intent.md.
- Work is event based. Add no timed routine unless the owner asks for one.
- Report decisions needed and finished results in plain words: what changed, what was checked, what needs the owner. No activity reports.
```

## Opening prompt

```
Set this project up on the kitchen kit before any other work.

1. Save the block below as this project's standing instructions, keeping anything already there. If you cannot save instructions here, say so and follow the block for this chat.

<paste the instructions block, with the intent line filled in>

2. If the project has a repo: get kitchen/ from github.com/kuma-djt/agent-skills and run `python3 kitchen/check.py <repo>`.
   - "kitchen kit present": read the three docs files and gate.toml, and tell me in five lines what they say.
   - Anything else: run it again with --init, fill in the checks in gate.toml from the repo's own build, test and lint commands, and write the rules you can see the repo already follows into docs/standing-rules.md. --init never overwrites a file, and neither do you: keep everything an existing kit file already holds, above all docs/intent.md. In an intent file --init has just created, leave the tables empty. Put it on a branch and show me the diff. Ask me for the hard stops and the look paths; do not guess them.
   If there is no repo yet, skip this step and say so.

3. Then ask me about the intent line, one question at a time, until you can say it back and I agree. Write nothing into docs/intent.md until I do.

Build nothing until step 3 is done.
```

## When another prompt already says the job

A handoff prompt written elsewhere says what to build and what to read first. It should not also carry how work runs. Put these lines above it, unchanged, and leave the job to the handoff:

```
Before the job below: save the kitchen instructions block (kitchen/start.md in github.com/kuma-djt/agent-skills) as this project's standing instructions, with this intent line: <one line>. If the project has a repo, run kitchen/check.py against it; if the kit is missing, set it up with --init on a branch and ask me for the hard stops and look paths. Then do the job below. Where it says to confirm something with me first, that still holds.
```

## What each part is for

| Line | Why it is there |
|---|---|
| Intent, line and state | Every chat knows what the project is for and whether it should be moving at all. A parked project gets no unasked work. |
| Read the three files, run the check | The rules live in the repo, so they are the same in every chat and a missing kit is found on day one. |
| Restate and list assumptions | A new feature built on a wrong guess costs more than the question. |
| Cause, smaller version, steps, gate | The build loop: the same order every time, so a review reads the same shape every time. |
| The owner decides three things | Direction, look and feel, and hard stops stay with a person. The rest does not wait. |
| Event based, plain reports | No routine nobody reads, and no report that only says work happened. |
