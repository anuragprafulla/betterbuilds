---
name: orchestrate
description: Run a feature or milestone without babysitting - split it into issue-sized slices with dependencies, let them run in parallel as separate sessions (one issue, one branch, one PR each), decide reversible questions and log them, and send only irreversible or soul-level questions to the person with a default while other slices keep going. Use for anything bigger than one PR, or when asked to "just get it done" or "don't wait for me".
argument-hint: the goal or plan file
---

# Orchestrate: progress without babysitting

## Where parallelism really comes from
- **One issue = one session = one branch = one PR.** Separate sessions can't trample each other's files, and each
  PR is small enough to review in minutes. With autopilot set up, labelling issues `agent` starts them in parallel
  in the cloud. In a Claude project, the coordinator can start one thread per issue instead.
- **Inside a session, parallelise only reading:** research, reviews, investigations (subagents, or Claude Code agent
  teams if enabled). Implementation inside one branch stays sequential: obra/superpowers' subagent-driven-development
  runs one implementer at a time with a review after each task, for exactly this reason, and works well here.

## The never-stall rules
1. **Reversible → decide.** Pick what best fits SOUL.md and the codebase, log it in `docs/product/DECISIONS.md`
   (question, choice, why, intent, reversible), continue.
2. **Irreversible or soul-level → ask with a default, don't wait.** Production, data loss, money, messages to other
   people, changing an intent's firmness. Ask with `reach-me` (on an issue: comment + `agent:needs-you` + mention),
   then move to another slice.
3. **Environment blocked** (CI down, no device, missing credential) → work around it (local checks via the gate,
   API walkthrough instead of UI, mocks), record the gap under `## Not done` in the PR, tell the person once.
4. **No idle polling.** Wait for events (a reply, a PR event, a trigger), not sleep loops.

## Steps
1. **Frame**: read SOUL.md, RESEARCH.md, the brief. Write "done means…" as outcomes the person notices.
2. **Slice**: write `docs/work/<slug>/PLAN.md` with slices that each ship something the person can try, each with:
   outcome, likely files, depends-on, verification (tests, state rows, walkthrough personas), needs-the-person?
   Put slices that might need the person first, so their answer arrives while the rest runs.
3. **File**: one GitHub issue per slice, "blocked by #N" lines for dependencies, label the unblocked ones `agent`
   (or start a thread each). Link them from PLAN.md.
4. **Watch for completion, not progress**: when a slice's PR merges, label the slices it unblocked `agent`.
   (The nightly task does this too.)
5. **Status for the person**: PLAN.md shows done / decided for you (DECISIONS links) / waiting on you (with your
   default) / next.
