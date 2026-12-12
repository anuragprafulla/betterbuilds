---
name: research
description: Work out what to build before building it - problem statements, who has them, what exists already, whether the idea is unique, riskiest assumptions and outcome-level requirements. Use when starting a new app or a big feature, when asked "is this idea any good", "what should I build", "who else does this", or to write or update docs/product/RESEARCH.md.
argument-hint: the idea or feature, in a sentence
---

# Research: what to build and why

The most important step. The output is a decision, not a report: build, don't build, or test first, and the first slice.

## Rules
- **Problems before solutions.** Sections 1–3 of the template may not contain a feature name. If the person's idea arrives as a solution ("a Now widget"), restate the problem it solves and ask yourself whether it is the only answer.
- **Evidence or it's a guess.** Each problem statement cites evidence: the person's own words or diary, a forum thread, a review of a rival app, a number. Mark guesses as guesses.
- **Alternatives, not just competitors.** Include the notebook, the spreadsheet, the friend, the habit, and doing nothing. Most ideas compete with these.
- **Search the web for real.** At least 8 searches across: direct rivals (App Store, Product Hunt, GitHub), adjacent tools, complaints ("<rival> annoying", "reddit <problem>"), and research or writing on the problem. Read rival reviews at 2–3 stars: they say what's missing.
- **Honest uniqueness verdict.** One of: unique / crowded but better on X / crowded with no wedge. Saying "no wedge" is a useful result.
- **Requirements are outcomes** the person can observe ("knows what to do next within 2 s of opening"), never UI ("a big green button").
- **Don't block.** Make reasonable assumptions, mark them, and list them under riskiest assumptions with the cheapest test for each.

## Steps
1. Read `docs/product/SOUL.md` and `docs/product/RESEARCH.md` if they exist (update rather than restart).
2. Interview, only if the person is present and the idea is new: at most 5 questions, one at a time — who exactly, which moment, what they do today, what it costs, what would make them switch. If they're away, assume and mark.
3. Fill `${CLAUDE_PLUGIN_ROOT}/templates/RESEARCH.md` into `docs/product/RESEARCH.md`.
4. Hand off: propose the intents this implies for `SOUL.md` (use the `soul` skill) and the first slice.

## Pairs well with
- `superpowers:brainstorming` (obra/superpowers) for the Socratic back-and-forth once the problem is clear.
- Anthropic's `product-management` plugin (knowledge-work-plugins) for competitive briefs and specs.
