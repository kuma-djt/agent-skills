---
name: "design-floor"
description: "Visual craft floor for anything built in chat that a person will look at: pages, landing pages, dashboards, artifacts, decks, mockups. Use before building and again before handing back."
---

# Design floor

A single-file working digest of three open-source design skills: Impeccable (pbakaus, Apache 2.0), Hallmark (Nutlope, MIT) and Taste Skill (Leonxlnx, MIT). The full versions, with their scripts and reference libraries, run in Claude Code. This file is the part that works in chat with no tooling. It pairs with design-doctrine: that skill asks whether the thing works and fails safely, this one asks whether it looks made on purpose.

## 1. Name the mode first

Pick from the surface being built, not from the product.

- **Persuade.** Landing pages, listings, pricing, pitch pages. The visitor decides and acts. Full commitment to a point of view.
- **Operate.** Dashboards, admin, tools, trackers. The visitor finishes a task. Scan speed, consistency and known patterns beat expression. Brand lives in small precise details.
- **Read.** Docs, reports, guides, white papers. Structure for comprehension, then make it pleasant to stay in.
- **Experience.** Portfolios and showcases. The work leads from the first screen and the interface recedes.

A tool's landing page is Persuade. That same tool's settings screen is Operate.

## 2. Before building

1. **The brief wins.** A named font, palette, era or brand is honored even when it breaks a rule below. Only the lines marked BAN survive a brief.
2. **Inventory the material in one line.** Real (names, numbers, dates, images actually supplied), pictures (what the page can show and where each comes from), absent (proof it will not have). The page is shaped by what is real.
3. **Name the job.** What does the visitor come to do: buy, book, sign up, read, decide. Put the action where real sites in that category put it.
4. **One idea per screen, one signature per page.** Decide the one thing a visitor would remember. Everything else stays quiet.
5. **Mirror test.** Would a neighbouring prompt in the same category get this exact layout? If yes, change one decision and say which.
6. **Refine or redesign, never half.** Refinement keeps the existing identity and touches only what was asked. Redesign keeps content, function and facts and replaces the look. Do not polish a look that is being thrown out.

## 3. The floor

Holds on every output.

- Every colour and font is a token declared once at the root. No stray literals after the token block.
- BAN: invented metrics, testimonials, logo walls, awards or client counts. A fact not given is absent. A picture not given is a labelled stand-in.
- BAN: an eyebrow or kicker label above a heading. The heading carries itself.
- No purple-to-blue gradient, no gradient text, no card inside a card, no emoji as icons.
- No tracked all-caps micro labels. Labels are the body face, a step smaller, sentence case.
- No one italic word dropped into a roman headline.
- Hero headline, one sentence and the primary action are all visible at 1280 x 800 without scrolling.
- Roughly 80 words on any one screen.
- Container capped and centred. On a wide screen the gutters grow, the measure does not. Left and right content edges are equal.
- No horizontal overflow at 390 px. Image grid tracks use minmax(0, 1fr).
- Never `transition: all`. Never animate width, height, top or left.
- Every interactive element has a visible focus state. Every animation has a reduced-motion fallback. Content is readable with scripting off.

## 4. Defaults to refuse unless the brief earns them

Reaching for one of these means no decision was made.

- Rows of same-size cards with icon, heading and text as the page structure.
- The big-number hero with small label and supporting stats.
- Section numbers 01, 02, 03 when order carries no meaning.
- Glass and blur as decoration. Hard offset shadows outside a truly brutalist look.
- A coloured bar down one side of a rounded box.
- Sparklines, progress rings and soft rounded rectangles standing in for content.
- Monospace as a costume for technical.
- Light or dark chosen by category. Choose from the use scene: who, where, what light.
- A modal for a task that needs no interruption.
- The same fade-up entrance on every section.

## 5. Motion

One authored moment, not scattered effects. The hero enters once. Hover answers quietly: a linked card lifts a couple of pixels, a photo scales about 1.02 inside its frame, buttons step on hover and press on click. No tilt, no autoplay carousels, no timed tabs. Shader effects and 3D scenes only where the subject is technical. A cafe, a school or a family page gets photographs and type.

## 6. Verify before handing back

Look at the rendered result at the sizes it ships at. One batched look, fix, then look again.

- Contrast: body text at least 4.5:1, large text at least 3:1. On coloured surfaces tint secondary text from that hue, not gray.
- Spacing: tight groups, generous separation, more space above a heading than below.
- Type: body measure 65 to 75 characters, clear size and weight steps, real copy run at every breakpoint.
- States: hover, focus, disabled, loading, error, empty.
- Browser surfaces: selection colour, caret, scrollbars, focus rings, underline offset and tabular numerals are themed from the palette.
- Copy: controls name their action, errors name the problem and the recovery.
- Coverage: every brief requirement is present and findable in seconds.

## 7. Report

One line at the top of the reply: mode, the signature, and anything inferred. List any floor rule waived and the reason. If a rule was broken because the brief asked for it, say so once and move on.