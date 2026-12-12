---
name: correction
description: When the person corrects how an agent read their intent ("that's not what I meant", "it should allow X", "too strict", an override in review), fix the instance AND turn the misread into a lasting rule in the same PR - an amendment to docs/product/SOUL.md plus an entry in docs/product/MISREADS.md that the soul-keeper checks on every later change. Use for any correction of meaning, not for plain bugs.
argument-hint: what they said (quote it)
---

# Correction: fix it once, never misread it again

A correction is the cheapest research you will ever get: the person just told you exactly where the soul doc was
too thin. Fixing only the instance throws that away, and the next agent makes the same mistake somewhere else
(family time today, focus time or "rest days" tomorrow). So every correction produces three things **in the same
PR**:

1. **The fix** (the instance).
2. **A soul amendment** in `docs/product/SOUL.md`, so the intent itself says what was missing.
3. **A misread entry** in `docs/product/MISREADS.md`, so the *pattern* is checked on every later change.

The gate enforces this: once a branch is marked as a correction, it won't pass until `SOUL.md` or `MISREADS.md`
changed and `.betterbuilds/gate/<branch>/correction.md` exists.

## How a branch gets marked as a correction
Any of these (you don't need all):
- The plugin's prompt hook saw correction language from the person and wrote `correction-pending.md` in the gate
  folder.
- A commit on the branch has a `Corrects: <quote or link>` trailer. Add it to your fix commit yourself.
- The issue is labelled `correction` (cloud tasks: add the trailer).
- The `feedback` skill classified an item as **soul**.

False alarm? Write `correction.md` with a first line `Not a correction: <why>` and the gate lets it through.

## Steps
1. **Quote** the person's words exactly. Don't paraphrase them into a rule; that's how the misread happened.
2. **Find the misread.** Name the intent (I#), what the agent read, what was meant, and the *mechanism* that
   encoded the wrong reading (file:line: a validation, a required field, a hard error, a filter).
3. **Generalise one level up.** Ask: "what other features would the same reading break?" Write the general
   pattern in one sentence that doesn't mention this feature, e.g. "A protected time band is a preference about
   *what kind* of thing goes there, not a ban on *anything* going there."
4. **Amend the soul** (the person owns it, so this is a proposal shown in the PR diff):
   - Add the missing case to the intent's **Does NOT require** and/or **Layers with** lines.
   - If the pattern spans intents, add a **Principle** instead.
   - Never change **firmness** unless the person's words did; if they did, quote them in the Changelog.
   - Add a Changelog line: date, the quote, what changed.
5. **Add the misread** to `docs/product/MISREADS.md` (template in `${CLAUDE_PLUGIN_ROOT}/templates/MISREADS.md`):
   pattern, the person's words, where it bit, and a concrete **check**: what to grep or look for in a diff
   (e.g. "a new error or 422 on overlap with a protected band"). Then grep the codebase for other places the same
   pattern already lives and list them; fix them in this PR if small, else open one issue each.
6. **Fix the instance** with a test that fails on the old reading.
7. **Write** `.betterbuilds/gate/<branch>/correction.md`: the quote, the misread, the amendment, the M# entry,
   other places found. The gate copies it into the PR's Quality section.
8. In the PR body, put the soul amendment first under `## Soul change (please check)`, so the person reviews the
   rule, not just the fix. If they reject the wording in review, that is itself a correction: repeat.

## Why both files
SOUL.md says what the person wants; it stays short and theirs. MISREADS.md says how agents get it wrong; it can
grow, and the `soul-keeper` agent runs every entry's check against every diff. Over time it becomes the project's
list of "things agents always get wrong here".
