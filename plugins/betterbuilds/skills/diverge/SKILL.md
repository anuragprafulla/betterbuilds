---
name: diverge
description: Get original creative work instead of derivative copies - mascots, logos, names, visual directions, illustration styles, app icons, taglines, onboarding concepts. Writes a brief from the soul, names the clichés to avoid, generates many concepts along deliberately different axes, critiques them, and presents three distinct directions to pick from. Use for any creative or "make it beautiful / unique / delightful" ask.
argument-hint: what to create
---

# Diverge: original creative work

Asked to "be creative", a model reaches for the most typical answer, which is the most common thing it has seen.
This skill pushes away from that on purpose, then converges with the person.

## Steps
1. **Brief (5 lines).** From `docs/product/SOUL.md`: who it's for, the feeling, the taste references from
   outside the category, the voice, where it will appear (sizes, contexts, motion?).
2. **Name the clichés.** List the 10 most obvious answers anyone would give (for a productivity mascot: owl,
   rocket, lightbulb, brain, checkmark, robot, clock, fox, leaf, flame). These are banned as the main idea.
   Also list well-known existing work in the space so you can avoid resembling it.
3. **Pick axes and spread.** Choose 3 axes that matter here (e.g. literal ↔ abstract, cute ↔ austere,
   object ↔ creature ↔ letterform, flat ↔ textured, borrowed from <unrelated field>). Generate 12+ quick
   concepts, each a one-line idea plus why it fits the soul, spread across the axes. At least 3 must borrow
   from a domain outside software (craft, nature, architecture, a local tradition the person cares about).
4. **Critique.** Score each on: fits the soul, distinct from the clichés and rivals, works at the smallest size,
   can carry emotion/states (for mascots: idle, happy, concerned, celebrating), easy to make consistently.
   Drop anything that resembles a known brand or character.
5. **Make three directions, not three variations.** Render each (SVG, HTML/CSS, or image prompts if there's an
   image tool), at real sizes and in context (app icon, empty state, notification). They must differ on at
   least two axes.
6. **Present and converge.** Show the three side by side with one line each on the idea and the trade-off.
   Ask the person to pick or mix (reach them on the phone if away). Then iterate *within* the chosen direction.
7. Record the chosen direction and the rejected ones (and why) in `docs/product/DECISIONS.md` so later
   sessions don't drift back to clichés.

## Pairs well with
- Anthropic's `frontend-design` skill (anthropics/skills), which pushes UI away from generic "AI aesthetics" with a bold, committed direction.
- `impeccable` (pbakaus/impeccable) for design critique and polish commands on web UI.
