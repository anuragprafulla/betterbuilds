# Intent vs mechanism: examples and review checklist

## Worked examples

| Intent (as the person said it) | Over-literal build (wrong) | Softest build that satisfies it |
|---|---|---|
| "Block family time" | Nothing can be scheduled 18:00–21:00 | A protected band the planner avoids; the person can still put a family walk, a call with parents or a family errand inside it; work suggestions skip it |
| "I want to read every day" | A streak that breaks and shames on a missed day | A weekly floor ("5 of 7 days") with catch-up, shown calmly |
| "Don't let me overspend on food" | Blocks logging past the budget | Shows the remaining budget; warns in words at the edge; never refuses data |
| "Keep the reading page still" | Disables all animation app-wide | Only the reading column stays still; chrome may animate |
| "Make onboarding quick" | Skips asking anything; app starts empty and useless | Asks one question that makes the first screen useful, defers the rest |

Pattern: people state intents in the language of rules ("block", "never", "every"), but mean a feeling. Ask
"what would feel wrong?" rather than "what is forbidden?".

## Review checklist (soul-keeper uses this on plans and diffs)
1. Which intents does this change touch? (Name them by I#.) If none, say so and stop.
2. For each: is the mechanism harder than the intent's firmness? Look for: validation that rejects input, `NOT NULL`/required fields, disabled buttons, hard errors, filters that hide items, automatic moves or deletions.
3. Does it forbid anything on the intent's "Does NOT require" or "Layers with" lists?
4. Does copy or UI contradict a principle or the voice?
5. Did the change add implementation detail into SOUL.md, or soul into an ADR without citing the intent?
6. Run each `docs/product/MISREADS.md` entry's Check against the diff; a repeat cites its M#.
7. Verdict: OK / soften (say how) / needs the person (it changes the soul).
