# Agent skills

A set of skills for Claude Code and other agents that read `SKILL.md` files. Each folder is one skill. They cover research, debugging, code review passes, planning, release and phase hygiene, design review, and competitor teardowns.

## The skills

| Skill | What it does |
|---|---|
| [yt-research](yt-research/SKILL.md) | Turns a YouTube video into timestamped notes from its transcript (yt-dlp) and frames (ffmpeg). |
| [root-cause](root-cause/SKILL.md) | Fixes why something broke in the fewest lines, instead of adding rules or docs to work around it. |
| [simplify-pass](simplify-pass/SKILL.md) | Looks through a diff for changes that leave net less code without losing behavior. |
| [commit-split](commit-split/SKILL.md) | Breaks finished work into stacked, reviewable commits. |
| [docs-pass](docs-pass/SKILL.md) | Inline API and documentation pass on a diff, written like public developer docs. |
| [handoff-prompt](handoff-prompt/SKILL.md) | Writes a markdown handoff prompt so another agent can pick up an approved plan. |
| [karpathy-ideate](karpathy-ideate/SKILL.md) | Think-before-build pass: assumptions, simplest version, tight scope, verify steps. |
| [phase-closeout](phase-closeout/SKILL.md) | Closes out a build phase: back up, settle branches, stop leftover processes, clear disk, tidy. |
| [release-check](release-check/SKILL.md) | Checks a GitHub release or newly public repo the way a signed-out stranger would. Reports only. |
| [design-doctrine](design-doctrine/SKILL.md) | Design and review doctrine: Don Norman usability, James Reason latent errors, Swiss cheese defenses. |
| [ui-rules](ui-rules/SKILL.md) | Rules for any screen an agent builds or changes: text, less UI, layout, behavior, consistency. Runs with design-doctrine. |
| [design-floor](design-floor/SKILL.md) | Visual craft floor for pages, dashboards, decks and mockups built in chat. |
| [jury-score](jury-score/SKILL.md) | Scores a site or artifact the way a web design award jury would, from screenshots. |
| [design-kit-router](design-kit-router/SKILL.md) | Picks the right outside design, motion or 3D tool for a build and writes the Claude Code handoff. |
| [walton-it](walton-it/SKILL.md) | Sam Walton style competitor walk: what they do better, sorted into take, take and beat, or leave. |

A few notes on fit:

- **yt-research** needs `yt-dlp` and `ffmpeg` on the machine. It asks before installing either.
- **design-kit-router** assumes the outside tools in its table are installed on the Claude Code side. Without them it still explains the routing, but the handoff prompts point at tools you may not have.
- **design-floor**, **jury-score** and **design-kit-router** were written to work in chat with no tooling. The full upstream versions they adapt run in Claude Code.

## Kitchen kit

[`kitchen/`](kitchen/README.md) holds a project template and a check that says whether a project is set up to run the same build loop as the others: a rules file, an intent file, a PR gate with a ledger of misses, and a `gate.toml` naming its checks, hard stops and look-and-feel paths. The gate also holds the part of [ui-rules](ui-rules/SKILL.md) a pattern can check.

## Install

Copy any skill folder into your Claude Code skills folder:

```
cp -r root-cause ~/.claude/skills/
```

Or copy them all:

```
cp -r */ ~/.claude/skills/
```

Claude Code picks up a skill from its folder name and the `description` line at the top of its `SKILL.md`. Start a new session after copying.

## Credits

- **simplify-pass**, **commit-split**, **docs-pass** and **handoff-prompt** come from Mitchell Hashimoto's prompts, shown on Show Me Your Stack S2-E1.
- **karpathy-ideate** is adapted from the karpathy-guidelines skill in multica-ai/andrej-karpathy-skills.
- **design-floor** is a digest of Impeccable (pbakaus, Apache 2.0), Hallmark (Nutlope, MIT) and Taste Skill (Leonxlnx, MIT).
- **ui-rules** is a reworded digest of Grant Evans's X post of 22 Dec 2026 on correcting AI-generated UI (his own skill is `deslop-ui` in gwevans/skills), joined to design-doctrine.
- **jury-score** adapts the `jury` skill by juliobsz (MIT). Not affiliated with Awwwards.

## License

MIT. See [LICENSE](LICENSE).

### Third-party notices

Three skills adapt work from other open-source projects. Each upstream license allows adapted copies. Their copyright lines are kept here:

- **design-floor** adapts Impeccable by pbakaus, licensed under Apache License 2.0. The design-floor file is a shortened digest and is modified from the original. It also adapts Hallmark, Copyright (c) 2026 Hallmark contributors, MIT, and Taste Skill, Copyright (c) 2026 Leonxlnx, MIT.
- **jury-score** adapts the `jury` skill from juliobsz/skills, Copyright (c) 2026 Julio (juliobsz), MIT.
- **karpathy-ideate** adapts the karpathy-guidelines skill from multica-ai/andrej-karpathy-skills, MIT.

The MIT and Apache 2.0 license texts are at <https://opensource.org/license/mit> and <https://www.apache.org/licenses/LICENSE-2.0>.
