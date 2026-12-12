---
name: soul
description: Write or keep the product's soul (docs/product/SOUL.md) - who it's for, the intents the person should feel, how firm each one is, principles, taste and non-goals - kept apart from implementation. Also run the intent-to-mechanism check before building anything that touches an intent, so a soft wish ("family time") never becomes a hard rule ("nothing can be scheduled then"). Use when starting a product, when a feature touches a core promise, when the person says "that's not what I meant", or when deciding how strictly to enforce a preference.
argument-hint: "write | check <feature> | update <what changed>"
---

# Soul: intent, kept apart from implementation

Agents tend to read an intent as a rule and implement its hardest version. The soul doc prevents that by
saying, for each intent, **how firm it is** and **what it does not require**.

## Write (or update) the soul
1. Read `docs/product/RESEARCH.md`, the plan or brief, ADRs, and the person's own words in issues and threads.
2. Fill `${CLAUDE_PLUGIN_ROOT}/templates/SOUL.md` into `docs/product/SOUL.md`.
   - Write intents as feelings and truths ("When I'm with family I'm present"), not features.
   - Every intent gets a **firmness** (soft / firm / hard), a **Does NOT require** line and a **Layers with** line. If you can't fill "Does NOT require", you haven't understood the intent yet: ask or mark it as an open tension.
   - Default firmness is **soft**. Only the person makes something hard.
   - No implementation words: tables, endpoints, screens, "block", "flag", "validation". Move those into an ADR that cites the intent.
3. The person owns the file. Show it as a draft and log what you assumed. Later edits by agents are proposals (a diff and a reason), never silent rewrites.

## Check a feature (the intent → mechanism note)
Before building anything that touches an intent, write this in the plan, PR or `FEATURE.md`:

```
Intent: I1 Family time stays family time (soft)
Mechanisms, softest first:
  a. Mark the time; suggestions avoid work there; anything can still be added by the person.   ← chosen
  b. Work items need a one-tap "yes, during family time".
  c. Nothing can be scheduled there.
What each would wrongly forbid: c forbids a walk with family or a call with parents. b nags for those.
What would make me pick a harder one: the person says it's hard, or keeps breaking it and asks for help.
```

Rules: list at least two mechanisms; choose the **softest that satisfies every "Must be true"**; state what the
chosen one forbids. If the only workable mechanism is harder than the intent's firmness, stop and reach the person
(`reach-me`), because that is a soul decision.

Load `references/intent-vs-mechanism.md` for more worked examples and the review checklist the `soul-keeper` agent uses.

## When the person corrects a reading
Use the `correction` skill. A correction always ends in a SOUL.md amendment and a `MISREADS.md` entry, not just a fix.

## Pairs well with
- GitHub Spec Kit's `/constitution` idea (a project's non-negotiables written once and checked against plans). The soul is the product-side twin: Spec Kit's constitution holds engineering rules, the soul holds what the person should feel.
