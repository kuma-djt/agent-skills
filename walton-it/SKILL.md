---
name: "walton-it"
description: "Competitor store walk in the Sam Walton style: walk a rival tool, write what they do better, and sort it into take, take and beat, leave. Use for teardowns, store walks, or \"Walton this\"."
---

# walton-it

Sam Walton walked competitors' stores with a notepad. He wrote down what they did better, copied it the next week, and kept his own store his own. This skill does the same for any product you build.

Run it when the user says "Walton this", "store walk", "teardown", names a competitor to study, or hands over their own notes from using a rival tool.

## Rules

1. **Nothing is gospel.** A walk is ideas and evidence. It does not decide anything. Decisions are the owner's, and they go wherever the project tracks decisions.
2. **Hands-on beats paper.** The owner's own notes from using the tool overrule anything read from a site, docs or a review. If their notes and the research disagree, their notes win and the walk says so.
3. **Mark how each fact was learned.** Every claim carries one mark: `hands-on` (the owner or an agent ran it), `checked` (read from the vendor's own page or docs today, with the link), or `reported` (a review, a forum post, someone else's research, not checked). Star counts, funding and prices are `reported` unless read from the source today.
4. **Look up current facts.** Do not answer from memory about what a tool does, costs or ships. Read its docs and pricing page. If a page cannot be reached, say so and leave the line `reported` or blank.
5. **Read our side first.** Before sorting anything, read the product's current plan and decisions (for example the project's roadmap and decisions doc and project memory). A walk that contradicts a decision already made says so plainly instead of writing over it.
6. **Keep our store ours.** Each walk ends by naming what we do that they do not. Copying everything is how a product loses its angle.
7. **Short.** One walk fits on one page. Tables over prose. No em dashes, no buzzwords, no absolutes.

## The owner's lens

Ask these while walking. They are the owner's questions:

- Why wouldn't I use this?
- What stops me from getting into it?
- What do I love? What constantly annoys me?

For a hands-on walk, the owner may speak friction notes in the moment. Take them as given, clean them lightly, and do not smooth out the irritation. For anything a person operates, also judge it by the design doctrine (the design-doctrine skill): can a normal person open it and start running, does it say what state it is in, and what happens when something goes wrong.

## Steps

1. **Name the walk.** Which tool, which version, the date, and whether this is paper or hands-on. If hands-on notes exist, read them before anything else.
2. **Walk the aisles in the same order every time:** install, first run, the main job (the one thing the tool is for), status and feedback, what happens on errors, leaving and coming back, phone or remote, price and what is paid, trust (accounts, telemetry, licence).
3. **Write what they do better.** Only things that are true advantages, each with evidence and its mark. Three to seven items. If there are none in an aisle, skip the aisle.
4. **Write where they are weak.** Their users' own complaints first (issues, forum posts), then what the owner hit.
5. **Sort every item** into one of four calls:
   - **Take**: copy it as is.
   - **Take and beat**: copy the job, do it our way, and say what makes ours better.
   - **Leave**: good for them, wrong for us right now. Give the reason. This is a best guess with a reason, not a rule, and it can be revisited.
   - **Already ours**: we do it. Note whether ours is better, equal or worse.
6. **Size and place each take.** Effort as S, M or L. Name the release it would land in, or "unplaced".
7. **Check for platform features.** If the vendor of an agent (Claude Code, Codex and so on) already ships the feature for its own agent, the call is usually to read and enable it, then add what only a cross-vendor tool can do. Say which.
8. **Pick one thing for this week.** The single smallest take that is worth doing now.
9. **List what could not be verified.**

## Output

```
Walton walk: <tool> <version> | <date> | <paper | hands-on> | walked by <who>

One line: what it is and who it is for.

Why wouldn't I use this?   <one or two lines, the owner's words if given>
What stops me getting in?  <one or two lines>

What they do better
| What | Evidence | Mark | Call | How ours is better | Effort | Lands in |

Where they are weak
| What | Evidence | Mark | Do we avoid it today? |

What we do that they do not
- ...

Conflicts with decisions already made
- <item>: <the decision it runs against, and where that decision is written>. None if none.

One thing this week: <the take, and the check that proves it is done>

Could not verify
- ...

Sources
- [title](link)
```

## After the walk

- Offer to save the walk next to the others (for example a `walks/` folder in the project). Do not save without a yes.
- Offer to put the takes that are the owner's to decide wherever the project tracks decisions. One item per decision, with the recommendation and the reason.
- Do not change the roadmap from a walk. Propose the change and wait.

## When several walks exist

If asked for a roll-up across walks, give one table: the item, which tools do it, the call, effort, and where it lands. Rank by impact over effort. Flag any place two walks disagree, and any place the roll-up is wider than the current plan, since a list of takes grows faster than a build can.