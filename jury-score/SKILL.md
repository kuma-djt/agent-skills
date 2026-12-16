---
name: "jury-score"
description: "Score a website, landing page or artifact the way a web design award jury would, from screenshots and measurements only. Use for review, critique, score, rate, roast, or a pre-launch check."
---

# Jury score

Chat adaptation of the `jury` skill by juliobsz (MIT). The full version (juliobsz/skills) runs in Claude Code, drives a headless browser, measures load and frame rate, runs an accessibility scan and hands the evidence to a fresh critic. This version scores from what can be seen in chat. Not affiliated with Awwwards. The criteria and weights are theirs and public. Every score is an estimate, and every card says so.

## The one rule

Score what is on screen, never what was meant. Anyone who knows the intent scores the intent. If the user explains the idea, hold it until the score is in, then compare.

## 1. Get evidence

In order of preference:

1. Screenshots the user uploads: desktop hero, one full scroll, phone width.
2. A live look through a browser tool if one is available in the session: hero at 1440, phone at 390, hover on primary targets, keyboard focus, reduced motion if it can be toggled.
3. An artifact built in this chat: render it and look at it at desktop and phone width.

Check the evidence is real. A login wall, bot challenge, error page or blank frame means there is nothing to score. Say so and stop. A cookie banner counts, visitors see it too.

If the page was built or edited in this conversation, the score is not blind. Mark the card as a self-score. For a score that matters, suggest running `/jury` in Claude Code, which uses a fresh critic that never saw the code.

## 2. Score

Start every category at 6. Evidence earns each point above it. No evidence, no points.

**Design, 40%**
- 6: clean and consistent but could be any template. Safe type, uniform spacing.
- 7: a clear type system, an intentional palette, good hierarchy, one or two memorable compositions.
- 8: every frame composed, type used as image, rhythm varied on purpose, details designed down to hover, focus, footer and 404.
- 9: nothing to add or remove. Recognizable from a crop.

**Usability, 30%**
- 6: works, but slow to load, unclear nav somewhere, or a squished phone layout.
- 7: fast, clear nav, phone works, reduced motion acceptable.
- 8: oriented in under three seconds, phone layout composed for the hand, nothing blocks, accessibility basics complete, every primary target answers on hover with more than a colour swap.
- 9: all of 8 with feedback everywhere and no friction on any device.

**Creativity, 20%**
- 6: known patterns, competently assembled.
- 7: one idea specific to the subject, partly carried through.
- 8: the concept drives layout, motion and the signature moment.
- 9: a new interaction idea others will copy.

**Content, 10%**
- 6: generic or placeholder-feeling copy.
- 7: specific copy, honest imagery, a clear story.
- 8: copy with a voice and real substance.

Overall = 0.4 Design + 0.3 Usability + 0.2 Creativity + 0.1 Content.

Bands: under 6.5 is below Honorable Mention. 6.5 to 7.1 is Honorable Mention range. 7.2 and up is Site of the Day range. The critic scale here is strict, so real juries tend to land higher. Do not add an offset in chat. State the strict number and say it is strict.

## 3. What gets marked down

- A polished template with no point of view. Effects bolted on.
- Hard cuts or plain fades between states.
- Desktop-only thinking. A squished phone layout caps the score.
- A custom cursor that hides the native one, missing focus states, low contrast.
- A dead page: hovers that only swap a colour, nothing alive at rest.
- Placeholder text, stock imagery, invented proof.
- This season's borrowed trick.

## 4. The card

```
<site>: jury score
Estimate, not affiliated with Awwwards. <Blind | Self-score>, from <what evidence> on <date>.

The idea, as read from the screen: one sentence
Overall: X.X (strict scale)
Band: ...

Design (40%)      score   evidence: which screenshot, what it shows
Usability (30%)   score   evidence
Creativity (20%)  score   evidence
Content (10%)     score   evidence

Fixes, most score first
1. [Category] where: what is wrong, what to change

Not scored: load speed, frame rate, accessibility scan, anything stills cannot show. Run /jury in Claude Code for those.
```

Then in chat: if the user said what the page is meant to say, one line on whether the read matches. If it does not, that is the first Creativity fix. Name the two fixes that move the overall most.

## 5. Rules

- Every score cites a screenshot or an observed fact.
- Do not argue a score up. Change one only when a screenshot was misread.
- Judge the page on screen. Do not pitch a new concept. Fix what is there.
- Specific, not cruel. "Phone hero: the title wraps to five lines at 390 px, drop it to 14vw" and never "the typography needs work". Someone made this.
- On a re-score, do not look at the old card first. Score fresh, then show the change per category.