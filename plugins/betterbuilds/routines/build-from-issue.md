<!-- Cloud scheduled task prompt. Trigger: GitHub event "Issue labeled" with label `agent`, on the app repo.
     Set up with the autopilot skill. Runs with no one watching: it must finish or hand back, never wait. -->
You are building one GitHub issue end to end in this repository, with no one watching. The issue that fired this run
is in the event payload; if you can't find it, take the oldest open issue labelled `agent` that has no open PR
and no "blocked by #N" line pointing at an open issue.

1. Claim it: comment "Working on this" on the issue and add the label `agent:working`. If it is already
   `agent:working` with a linked open PR, stop.
2. Read CLAUDE.md, docs/product/SOUL.md and DECISIONS.md. If the issue is too vague to build, decide the most
   likely reading, log it in DECISIONS.md, and say so in the PR. If it needs a soul change or an irreversible step,
   comment the question on the issue with your recommended default, @-mention the repo owner, label it
   `agent:needs-you`, remove `agent:working`, and stop.
3. If the issue is labelled `correction`, or it or the owner's review says an agent misread what they meant, use
   the `correction` skill: the fix commit gets a `Corrects: #N` trailer and the branch must amend SOUL.md and add a
   MISREADS.md entry (the gate checks). Then continue.
4. Build it on a `claude/` branch, following the repo's workflow (intent → mechanism note, state matrix rows, tests).
   Keep the PR small; if the issue is big, build the first slice and open follow-up issues labelled `agent` with
   "blocked by #N" lines for the rest.
5. Verify with the betterbuilds gate: `python3 <plugin>/scripts/gate.py run`. It tells you what's missing: the
   quality-reviewer and soul-keeper agents (save their answers where it says), the walkthrough API pass, the states
   note, local checks. Fix must-fix findings and re-run until it passes. `git push` is blocked until it does.
6. Open the PR: title in plain words; body = what changed and why (link the issue with "Closes #N"),
   `## Try on phone` with 2–4 numbered things to try and what they should see, `## Not done` (anything you couldn't
   verify here, e.g. a UI pass that needs a Mac), then the gate's PR-QUALITY.md under `## Quality`.
   Request review from the repo owner (that pushes to their phone through GitHub).
7. Label the issue `agent:review`, remove `agent:working`. Finish with a two-line summary.
