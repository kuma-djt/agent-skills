---
name: design-doctrine
description: Design and review doctrine combining Don Norman usability, James Reason latent-error hunting, and Swiss cheese layered defenses. Use whenever building or reviewing anything a person or an agent will operate - UI, CLI, TUI, onboarding and first-run flows, error and loading states, data intake, ontologies, pipelines, agent tools and approval gates, templates and spreadsheets. Also use when the user says "Don Norman", "latent error", "Swiss cheese", "design pass", "design review", "error-proof this", or asks why something is confusing or how it could fail, even if they do not name the skill.
---

# Design Doctrine

One standard runs through everything here: **if someone does not know how to use it, it is poorly designed.** When a user gets lost, misreads a screen, or breaks something, treat that as a defect in the design, not in the user. The same goes for an agent calling a tool or a teammate feeding data into a pipeline.

The doctrine has three lenses. They answer three different questions, and a build needs all three:

1. **Norman**: can a person figure out what to do and tell what happened?
2. **Latent errors**: what is already wrong and waiting for the right conditions?
3. **Swiss cheese**: when something does go wrong, what stops it from reaching the user?

## When to run it

- **Before building**: write the design brief (template below). Short. It exists to surface the conceptual model and the hazards before code hardens around them.
- **While building**: every feature ships with its failure path. A feature with only a happy path is half built.
- **Before shipping**: run the review and report findings (template below).
- **Any screen** (a page, a dashboard, a terminal view): also run the `ui-rules` skill, before building and again before showing it. This doctrine decides what must be on the screen; `ui-rules` cuts and tidies the rest, and gives way wherever the two disagree.

Scale the effort to the blast radius. A throwaway script gets three lines of hazard thinking. Anything that sends, spends, deletes, or stores other people's data gets the full pass. Do not gold-plate small things, and do not skip the pass on dangerous ones.

## Lens 1: Norman (the user's side)

Start by naming the two users. Almost every build has a **first-timer** who needs to be led and an **expert** who needs to move fast. Serve both with progressive disclosure: safe, obvious defaults on the surface, full control one step down. Never make the expert wade through a tutorial, and never make the first-timer read a config reference.

Check each of these:

- **Conceptual model.** Can the user describe how it works in a sentence or two, and is that description correct? If the real model is complicated, give them a simpler true one. Pick the nouns users already have ("task", "agent", "budget") over the implementation's nouns ("pane", "socket", "worktree").
- **Discoverability.** Can they tell what actions are possible right now without reading docs? Signifiers do this work: labels, visible key hints, a suggested next step. An empty state is the best place to teach, so never leave one blank.
- **Feedback.** Every action gets an immediate, visible result. The user should always be able to answer: did it work, what is it doing now, what changed?
- **Mapping.** Controls sit next to and behave like the thing they control. Order, position, and naming match the user's task, not the code's structure.
- **Constraints.** Make the wrong action hard or impossible rather than warning about it. A disabled button with a reason beats an error message after the fact.
- **The two gulfs.** Gulf of execution: "how do I do what I want?" Gulf of evaluation: "did it do what I wanted?" Walk the main task and note where either one opens.

Design for both kinds of human error:

- **Slips** are right intention, wrong action (wrong key, wrong pane, pasted into the wrong field). Counter with constraints, confirmation scaled to consequence, and undo.
- **Mistakes** are wrong intention from a wrong model (the user thought it would do something else). Counter with a clearer conceptual model and a preview of what will happen before it happens.

**Two-sentence test.** A stranger reads the first two sentences of the README or the first screen and knows what this is and why they would want it. If not, fix that before anything else.

## Lens 2: Latent errors (what is already broken)

From James Reason: accidents rarely come from one bad action. They come from **latent conditions**, flaws that sit dormant in the system, lining up with an **active failure** at the wrong moment. The person who triggers it usually gets the blame, but the flaw was built in earlier, often by us.

So hunt for the dormant flaws on purpose. For each one found, either remove it or make it loud.

Common hiding places:

- **Silent defaults.** A missing value quietly becomes zero, empty, "unknown", today, or the first item in a list.
- **Swallowed failures.** Caught exceptions with no report, retries that hide a dead dependency, a partial result presented as complete.
- **Unstated assumptions about input.** Units, time zones, encodings, date formats, ID formats, "this column is never null", "this list is never empty".
- **Drift.** A schema, API, or upstream file changed and nothing checked. Cached or stale state shown as current.
- **Partial writes.** A multi-step change that can stop halfway and leave things inconsistent.
- **Ambiguous state.** "Idle" that could mean finished, waiting, or crashed. "0" that could mean none or not loaded.
- **Hidden coupling.** Two things that must change together and nothing enforces it.
- **Secrets and scope.** Keys in logs, history, or config in the repo. Permissions wider than the task needs.

For data intake, ontologies, and pipelines, apply these as defaults:

- Validate at the boundary, before anything downstream trusts the data.
- Quarantine bad records with a reason. Do not drop them silently and do not let them through.
- Keep provenance: where each record came from and when.
- Make missing different from zero, and unknown different from false.
- State the assumptions in the code or the schema, where the next person will trip over them.

## Lens 3: Swiss cheese (layered defenses)

Every defense has holes. Safety comes from stacking independent layers so the holes do not line up. Plan the layers per hazard instead of trusting any single check.

First classify each action by blast radius:

| Class | Examples | Default posture |
|---|---|---|
| Read | view, search, list, dry run | No friction |
| Reversible write | edit a file under version control, change a setting | Proceed, show what changed, offer undo |
| Irreversible or costly | send, spend, delete, publish, run with credentials | Fail closed. Preview, explicit approval, hard cap |

Then, for anything in the bottom row, name at least two independent layers from different rows of this list:

- **Prevent**: constraints, validation, safe defaults, least privilege.
- **Detect**: checks, visible state, cost and usage readouts, alerts.
- **Contain**: caps, sandboxes, rate limits, scoped credentials, dry-run mode.
- **Recover**: undo, backups, resumable steps, a clear way back to a known good state.

Independence is the whole point. Two checks that read the same bad value are one slice, not two. A human approval that shows the user nothing they can evaluate is a hole, not a layer.

Fail closed for first-timers and let experts loosen it deliberately, one setting at a time, with the consequence stated where they flip it.

## Slow and failed states

Waiting and failing are part of the interface. Design them, do not let them happen by accident.

- Anything that takes more than about a second shows that it is alive and, where possible, what it is doing.
- A failure message answers three things: what happened, what was and was not changed, and what to do next.
- Timeouts, lost connections, expired credentials, and rate limits each get their own message. "Something went wrong" is never acceptable.
- After a crash or restart, the user lands somewhere sensible with their work intact, and is told what was restored.

## Outputs

### Design brief (before building)

Keep it to a page.

```
## Design brief: <thing>
What it is, in two sentences a stranger would understand:
Users: first-timer is ___ ; expert is ___
Conceptual model (the user's nouns and verbs):
Main task, step by step, with where each gulf could open:
Hazards:
| Hazard | Latent condition behind it | Class | Layers (prevent / detect / contain / recover) |
Slow and failed states to design:
Open questions for the owner:
```

### Review report (before shipping)

Lead with what would hurt a user most. Each finding names the lens, the evidence, and a concrete fix.

```
## Design review: <thing>
Verdict: ship / ship with fixes / do not ship
Findings, most severe first:
1. [Norman | Latent | Swiss cheese] <what is wrong> - <where> - <fix>
First-timer walk-through: where they would stall
Expert walk-through: where they would be slowed down
Hazards with fewer than two independent layers:
What was not checked:
```

Always fill in "what was not checked". An honest gap is useful. A review that implies full coverage it did not have is itself a latent error.

## The walk-through

Before calling anything done, walk the main task twice in your head (or for real, if it can be run): once as someone who has never seen it and reads nothing, once as someone who uses it fifty times a day. Note the first place each one would stop, guess, or get annoyed. Fix those two places first.
