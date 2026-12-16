---
name: quality-report
description: Make code quality visible to someone who doesn't read every diff - a short report on each PR (what changed where, tests per line of code, generated vs hand-written, risky patterns, skipped tests, edited migrations, checks run locally) plus a plain-language "how it was built" note and a review by a fresh agent against the repo's own rules. Use before opening or updating any PR, when asked "is this done right", "how's the code quality", or for a weekly health summary.
argument-hint: base ref (default BASE in .betterbuilds/quality.env, else origin/main), or "weekly"
---

# Quality report

The person shouldn't have to read every line to know whether the work is sound. Each PR carries a `## Quality`
section produced by the **gate**, which also refuses `git push` until it passes (a PreToolUse hook).

## Run the gate
```sh
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/gate.py" run
```
It lists what's missing, in order: an independent review (the `quality-reviewer` agent, grade A or B, first line
`Reviewed-at: <sha>`), a soul check (`soul-keeper`), a walkthrough when API or UI files changed, a states note when
UI files changed, and the local checks from `.betterbuilds/quality.env` (`CHECKS`, plus `CHECKS_DARWIN` on the
Mac). Save each agent's answer where it says, fix must-fix items, run it again. When it passes it writes
`PR-QUALITY.md`: paste it under `## Quality`.

## Why the review leads, not the numbers
The facts table (lines by area, tests per code line, risky patterns, edited migrations, check results) is useful,
but it can't see what's *missing*. Run on LifeOS PR #14 it said "Flags: none", while the reviewer agent, run blind
on the same diff, found the shipped bug (a handler still requiring a field the PR made optional) plus four more.
So the grade and must-fix list come first; the facts support them.

## Add a short "how it was built" (≤ 8 lines) above it
What and why (intent I#, problem P#); the main choice and the rejected alternative; decisions made without the
person (DECISIONS links); where a reviewer should look first; what couldn't be verified here.

## Weekly health
The nightly autopilot task posts it on Mondays. By hand: run `quality_report.py --base <main 7 days ago>` and
summarise what shipped, repeated review findings, and one line to add to CLAUDE.md.

## Pairs well with
Claude Code's `/code-review` and `/simplify`; `superpowers:requesting-code-review`.
