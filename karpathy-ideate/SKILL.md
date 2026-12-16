---
name: "karpathy-ideate"
description: "Think-before-build pass for any new feature, plan, skill, or artifact: surface assumptions, pick the simplest version, scope surgically, set verify steps. Run at the top of a new build or when the user says \"ideate,\" \"plan this,\" or \"Karpathy this.\""
---

# karpathy-ideate

Adapted from the karpathy-guidelines skill (multica-ai/andrej-karpathy-skills) for chat planning rather than code. Bias: caution over speed. For trivial asks, skip it.

## 1. Think before building
- List every assumption you are carrying, numbered. The user confirms or kills each.
- If the ask has two readings, show both. Never pick silently.
- If a simpler path exists, say it, even when it is not what was asked.
- Something unclear: stop and name it. One question beats a wrong build.

## 2. Simplicity first
- Build only what was asked. No speculative features, no "while I'm in there."
- No configurability nobody requested.
- If the plan has ten parts and the ask needs four, cut six and say which.

## 3. Surgical
- A rebuild is a rebuild; a fix is a fix. Don't refactor what isn't broken.
- Earlier versions stay as history. Semver: patch (x.x.1) for fixes, minor (x.1.0) for features, major (1.0.0) for overhauls.
- Every change traces to a line in the ask.

## 4. Goal-driven
- Turn the ask into a numbered plan where each step has a verify check that can actually fail.
- Prefer checks that reproduce something real (a past failure, a known total) over "looks right."
- Ship drafts early so the user can redirect.

## Output template
```
Reframe: <one sentence on what the ask is really for>
Assumptions: 1. … 2. … (confirm or kill each)
Simpler path? <yes: what | no>
Scope: in: … | out: …
Plan:
  1. <step> -> verify: <check>
  2. <step> -> verify: <check>
Open: <questions that block the build>
```
Wait for the user's answers on Assumptions and Open before building.