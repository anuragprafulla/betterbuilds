---
name: feedback
description: Turn the person's feedback from trying a build (a text, voice note, screenshot or screen recording sent from their phone) into tracked, fixed work - split it into separate items, classify each as bug, flow/UX, design state or soul mismatch, reproduce it, fix it, and ship the fix back to the phone. Use whenever the person reports how a build felt or what isn't working, e.g. "the add button does nothing", "this feels cluttered", "family time should allow walks".
argument-hint: what they said
---

# Feedback: from "something's off" to a fix on the phone

Speed matters more than ceremony. Don't make the person restate anything; ask at most one question, and only if
you can't tell what they mean at all.

## Steps
1. **Split** the message into items (one per thing they noticed). Quote their words in each.
2. **Classify** each:
   - **bug** — it doesn't do what it should.
   - **flow** — it works, but getting there is confusing, slow or surprising.
   - **state** — a data state looked wrong (empty, heavy, partial). Add the missing row to the state matrix.
   - **soul** — the app enforces or says something that contradicts what they meant. Always route through the
     `correction` skill: it fixes the instance and, in the same PR, amends SOUL.md and adds a MISREADS.md entry
     so the same reading can't come back elsewhere. Add a `Corrects:` trailer to the fix commit.
   - **idea** — a new want. Log it in the backlog; don't build it unasked.
3. **Track** each item where the repo tracks work: a GitHub issue (use the repo's own bug skill if it has one,
   e.g. `/report-bug`), or a line in the current `docs/work/<slug>/PLAN.md`. Attach their screenshot.
4. **Reproduce** with the `walkthrough` driver from the matching persona and state; capture a screenshot of the
   problem before fixing. If you can't reproduce, say what you tried and ask for the one missing detail.
5. **Fix** in small PRs (bugs and states can batch; soul changes go alone). Add a test or fixture that would
   have caught it.
6. **Ship back** with `ship-to-phone` and say which of their items each build addresses.
7. **Learn.** If the same kind of item keeps coming back (e.g. empty states), add a line to the repo's CLAUDE.md
   or the relevant skill reference so the next build avoids it. Note it in the PR.
