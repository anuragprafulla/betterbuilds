<!-- Cloud scheduled task prompt. Trigger: schedule, nightly (e.g. 02:00 local). Set up with the autopilot skill. -->
Nightly upkeep for this repository, with no one watching. Do each step; skip any that has nothing to do.

1. **Triage.** For each open issue without a label: if it's clear and buildable in one PR, label it `agent` (that
   starts the build task). If it's a bug report, try to reproduce it with the walkthrough API pass first and
   comment what you saw. If it's vague or a product decision, comment one question with your recommended default
   and label it `agent:needs-you`. Ideas go to `idea`.
2. **New-user walkthrough on main.** Start the stack the way `.betterbuilds/walkthrough.md` says, make a fresh
   account, and walk the main flows as the new persona through the API. Any error, null where the contract wants a
   value, empty state with no next action, or 4xx on a normal action becomes an issue labelled `agent` (one per
   problem, with the exact request and response).
3. **Stuck work.** Any issue `agent:working` for more than 24 h with no PR: comment what's blocking, relabel `agent`.
   Any open `claude/` PR with failing checks or conflicts: fix it if it's small, otherwise comment.
4. **Mondays only: weekly health.** Run the quality report over the last 7 days of main and post it as a single
   issue titled "Weekly health <date>" with: what shipped, repeated review findings, and one line to add to CLAUDE.md
   so the most common finding stops recurring. Label it `agent:needs-you` only if something needs a decision.
Finish with a short summary of what you did.
