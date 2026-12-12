---
name: orchestrate
description: Run a feature or milestone end to end without babysitting - break it into small independent tasks with a dependency graph, run independent tasks in parallel (subagents or worktrees), decide reversible questions yourself and log them, reach the person on their phone only for irreversible or soul-level choices, and keep moving on other tasks meanwhile. Use for any task bigger than one PR, when asked to "just get it done", "work through the plan", or "don't wait for me".
argument-hint: the goal or plan file
---

# Orchestrate: progress without babysitting

## The never-stall rules
1. **Reversible → decide.** Pick the option most consistent with `SOUL.md` and the codebase, log it in
   `docs/product/DECISIONS.md` (question, choice, why, intent, reversible), and continue.
2. **Irreversible or soul-level → ask, but don't wait.** Production changes, data deletion, money, messages to
   other people, changing an intent's firmness, or anything the person explicitly reserved. Reach them with
   the `reach-me` skill (a question with your default), then switch to another unblocked task. If nothing else
   is unblocked, prepare the work up to the irreversible step so it's one command once they say yes.
3. **Blocked by the environment** (CI down, a missing credential, a device not attached) → find a workaround
   (run checks locally, mock the service, use the simulator), note it, and tell the person once.
4. **Never idle-poll.** Wait for events (PR activity, the person's reply) rather than sleeping in a loop.

## Steps
1. **Frame.** Read SOUL.md, RESEARCH.md and the brief. Write the goal as outcomes ("done means…").
2. **Plan.** Write `docs/work/<slug>/PLAN.md`: tasks of ≤ ~2 hours each, each with: outcome, files likely
   touched, depends-on, verification (test, state-matrix rows, walkthrough persona), and whether it needs the person.
   Use `superpowers:writing-plans` if installed: its bite-sized task format fits here.
3. **Schedule.** Order by dependencies; group independent tasks into waves. Put tasks that might need the
   person *early*, so their answer arrives while other work proceeds.
4. **Execute.** For each wave, run independent tasks in parallel: subagents in separate git worktrees
   (`superpowers:subagent-driven-development` / `dispatching-parallel-agents`), each with a narrow brief, the
   soul doc and the verification it must pass. Review each result (spec compliance, then quality) before merging
   it into the feature branch.
5. **Verify.** Tests, the state matrix, a `walkthrough`, and the `quality-report`.
6. **Deliver.** One PR per shippable slice, small enough to review in 10 minutes. Then `ship-to-phone`.
7. **Status.** Keep `PLAN.md` ticked. When the person returns, they should be able to read: done, decided for
   you (link to DECISIONS), waiting on you (with defaults), next.
