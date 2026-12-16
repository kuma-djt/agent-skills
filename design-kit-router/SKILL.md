---
name: "design-kit-router"
description: "Pick the right design, motion or 3D skill for a build and write the Claude Code handoff prompt. Use when planning a site, hero, animation, explainer video, 3D model or house render."
---

# Design kit router

This skill is for a workflow that plans in chat and builds in Claude Code, with the outside tools below installed on the Claude Code side. It picks the right one, checks what it needs, and writes the handoff prompt. It does not build.

Reviewed 2026-11-30. Tools change. If a command fails in Claude Code, the repo README is the source of truth.

## The kit

| Tool | Repo | Use it for | Needs | Watch |
|---|---|---|---|---|
| Impeccable | pbakaus/impeccable | Refine, critique, audit, polish, harden any UI. Good in Operate mode for dashboards and tools | Nothing extra | Downloads a checksummed binary on first run. Optional edit hook |
| Taste Skill | Leonxlnx/taste-skill | Company and product sites that show the real product | Node 22+, Chrome or Edge | Stop hook runs its finish gate |
| Hallmark | Nutlope/hallmark | New pages with a dealt theme so builds do not converge | Node for its lint | New designs only. Comp step calls Together AI if a key is set |
| Awwwards | juliobsz/skills | One flagship site meant to impress | Node 20+, Playwright | Heavy. Not for dashboards |
| Jury | juliobsz/skills | Blind score of a live URL or production build | Node 20+, Playwright, axe-core | Never score a dev server |
| React Bits | DavidHDev/react-bits | Animated React components and backgrounds through the shadcn MCP | A React project | MIT plus Commons Clause. Do not resell the components |
| Oil Motion | oil-oil/oil-motion | Scroll, cursor or drag driven animation where the subject itself changes: exploded product, head turn, one-take camera move | Python 3.10+, Pillow, ffmpeg | New footage goes through ZenMux, paid, key required |
| Animate | cth9191/animate | Short explainer videos drawn in code to MP4. Styles: cut paper, crosshatch, riso, sketchbook, math, pixel, isometric | Node 18+, Playwright, ffmpeg | Three approvals before it animates |
| Blender to Web | cth9191/blender-to-web | A live 3D hero: Blender asset to Three.js with real interaction | Blender for new assets | No license file in the repo |
| AnyMachine | apekshik/anymachine | A method, not a skill: reference sheets first, then a rigged machine or hard-surface object built by one Blender script | Blender, an image model | 536 MB of examples. Read PIPELINE.md, do not install |
| Blueprint | Nyxera0x/blueprint | Floor plan, sketch or reference images to a 3D house, stills and a build film | Blender 4.2+, GPU, ffmpeg | ElevenLabs key optional for music |

## Routing

1. **Is there an existing design?** Yes: Impeccable. Hallmark is for new work only unless the user names it. No: go to 2.
2. **What kind of surface?**
   - Tool, dashboard, admin, tracker: Impeccable in Operate mode. No site builder.
   - Product or company site with a real product to show: Taste Skill.
   - Several pages or products that must not look alike: Hallmark, one dealt theme each.
   - The one site that carries the brand: Awwwards.
3. **One design lead per project.** Taste, Hallmark and Awwwards each want to run the page. Name one in the project's CLAUDE.md and keep the others out.
4. **Does it need motion beyond CSS?**
   - Component-level effects in React: React Bits. One signature effect per page.
   - The subject itself changes with scroll or cursor: Oil Motion.
   - A real 3D object the visitor can touch: Blender to Web, with AnyMachine's method if the object is a machine.
   - A standalone video: Animate.
5. **Before anything public ships:** Jury on the production build, fresh critic, fix the top two, re-score.

Plain button feedback, layout transitions and page fades are ordinary front-end work. None of the motion tools are needed for those.

## Before writing the handoff

Ask only what cannot be inferred, at most one question.

- Which project and repo.
- The material that exists: screenshots, photos, numbers, quotes with names, logos the user may use. None of the builders may invent proof.
- The one action the page drives.
- Whether the machine in use has what the tool needs. The Blender tools wait for a machine with Blender and a GPU.
- Anything that costs money: ZenMux for Oil Motion, Together AI and ElevenLabs if keys are set. Flag it, never assume a yes.

## The handoff prompt

Write it as a block the user can paste into Claude Code.

```
Project: <repo or folder>
Goal: <one sentence, the job the visitor comes to do>
Design lead: <skill and command, e.g. /hallmark>. Do not invoke other site builders.
Material: <real assets with paths>. Absent: <proof we do not have>. Invent nothing.
Constraints: <stack, brand tokens, pages that must not change>
Motion: <none | React Bits component | Oil Motion brief | 3D hero>
Paid services: <none approved | which, with a cap>
Done when: <checks: renders at 1440 and 390, the skill's own gate passes, /jury score and top two fixes applied>
Stop and ask before: installing anything new, entering a key, pushing, deploying.
```

Keep the user's checks for what agents cannot do: approving the look, supplying real material, spending money, publishing.

## After the build

When the user brings back screenshots or a URL, use jury-score in chat for a quick read, and design-floor for anything rebuilt here.