---
name: ui-rules
description: Rules for any screen an agent builds or changes, in a product, page, dashboard or terminal app: text, less UI, layout, behavior, consistency. Run with design-doctrine before building a screen and again before showing it.
---

# UI rules

The mistakes an agent makes again and again when it builds a screen, and the rule that stops each one. An agent adds by default: more words, more borders, more badges, more ornament. These rules push the other way. Cut first, then make what is left literal, consistent and predictable.

The list is a working digest of Grant Evans's "I've corrected AI generated UI over 7,000 times" (X, 22 Dec 2026, about 40 rules in six themes; his own skill is `deslop-ui` in gwevans/skills), reworded and joined to design-doctrine. It is one engineer's field notes, so it gives way to the project.

## Where it sits

1. **The project wins.** Its intent file, standing rules and the owner's brief beat any rule here. If the project says agents are named in words with no logos, the logo rule is off.
2. **design-doctrine wins next.** That skill asks whether a person can work the thing and whether it fails safely. This one asks whether the screen is clean. Where they pull apart, the doctrine holds:
   - "Delete extra text" never removes what the user needs to act, to know what happened, or to recover. A failure message keeps all three parts: what happened, what was and was not changed, what to do next. Key hints and the next step stay on screen.
   - "Hide a section that doesn't apply" never hides state. Unknown, loading, empty and failed stay visibly different, and unknown is never shown as zero.
   - A constraint or a confirmation on a costly action is not clutter.
3. **Then these rules**, and design-floor for the visual craft of a page built in chat.

The look stays the owner's. These rules shape the options you show. They do not pick one.

## Text

- Delete every word the user can act without. No sublabel that repeats its label.
- Use the user's words, one term per thing on every screen. No codebase names or jargon.
- Secondary help goes one step down (a tooltip, a help key, a details view), not on the page as a wall of text.
- Show each fact once per screen.
- One label per input. A second line appears only to show an error.
- Plain, literal copy. No slogans, no cute headings, no "X, not Y" phrasing.
- A button names its exact action: "Create project", not "Submit" or "OK".
- No eyebrow labels, no zero-padded numbering ("01", "02"), no all caps.
- No words joined with separator characters ("a · b", "a | b"). Use a layout that fits the content.
- No invented numbers, counts, names or quotes. A fact not given is absent.

## Less UI

- As little on the screen as the task allows.
- Cut low-value data: counts, timestamps, KPI tiles and share bars the user cannot act on.
- Fewest borders possible, never one inside another. No colored bar down one side as an accent.
- A badge marks an exception the user must notice, never the normal case or plain metadata.
- Color only for meaning, and never as the only carrier of it.
- No glows, gradients or decorative icons. An icon matches its meaning; no sparkle icon for "AI". Emoji are not icons.
- A status mark shows a real signal. No pulsing dot unless something live drives it.
- Hide a section that does not apply. Show an empty state with an action only when the user can add what is missing.
- Few type sizes: one scale, reused.

## Layout

- Related things sit close; bigger gaps separate groups. Spacing carries the grouping before any border does.
- Each control sits next to the thing it changes.
- The main content is visible without scrolling on a 14-inch laptop. Check narrow widths.
- One dominant element per view, and one filled primary button.
- Use the shared page container and its width before wrapping or truncating. No extra max-widths on text.
- Align exactly. Sibling controls are the same size.
- Nothing moves: reserve space for loading, hover and selected states, and never change font weight on selection.

## Behavior

- The whole row is the target, with a cue visible before hover.
- Summary first. Cap a long list with "Show more".
- One loading skeleton that matches the final layout. Never chain skeletons or flash an empty state while loading.
- Never a modal on a modal. Find another mechanism or propose one.
- Tabs and filters live in the URL, so a view can be shared and survives a refresh.
- Scrollbars, selection and focus rings are themed with the rest.

## Consistency

- Reuse the existing component. Apply a change to every sibling screen, not one.
- Simple, not bland: one strong visual anchor per page.
- Logos for brands and integrations where the project allows them.
- Monospace only for literal machine text (code, commands, ids). Menus use the body face.
- Charts use straight lines and square marks, and always show an isolated point.

## In a terminal

The same rules, translated. Skip the ones that need a pointer, a URL or a web font.

- Hover and tooltip become a key hint or a help view. The hint stays on screen.
- "Above the fold" becomes: the question and its keys fit the smallest supported window, first.
- A skeleton becomes one stable placeholder line that says what is loading.
- Borders are box-drawing characters and count the same: fewest possible, never nested.
- All text is monospace, so the monospace rule becomes: no costume. No ASCII ornament, no spinner where nothing runs.
- Every character drawn must exist in the fonts the app supports.

## Process

- For a large redesign, draw about three structurally different options and wait for the owner's choice before coding.
- Study how real, shipped apps in the category handle the screen before inventing a pattern.
- Before showing a screen: look at it rendered, critique it against this list, delete more, look again.
- When UI is removed, remove the code behind it in the same change.

## Report

With the screenshots, one line: `UI rules: none waived`, or each rule waived and why (the project's rule, the doctrine, or the brief). A waived rule with no reason is a miss.

## Holding it in a kitchen-kit repo

Three layers, because each has holes:

- **Before**: this skill loads whenever a screen is built or changed, and the repo's standing rules name it.
- **Machine**: the patterns under `[look.avoid]` in `gate.toml` fail the gate when a look path adds one (a gradient, a colored side border, forced capitals, a generic button label). A line keeps one only with `gate: allow <reason>`, which is itself a hard stop.
- **Owner**: every look path is a hard stop with before-and-after pictures and the report line above.

Most rules here are judgement and no pattern can hold them. When the owner catches one the list should have stopped, it goes in the ledger in `docs/pr-gate.md`, and gets a pattern if one can hold it.
