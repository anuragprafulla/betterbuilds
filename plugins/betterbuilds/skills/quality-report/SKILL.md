---
name: quality-report
description: Make code quality visible to someone who doesn't read every diff - a short report on each PR (what changed where, tests per line of code, generated vs hand-written, risky patterns, skipped tests, edited migrations, checks run locally) plus a plain-language "how it was built" note and a review by a fresh agent against the repo's own rules. Use before opening or updating any PR, when asked "is this done right", "how's the code quality", or for a weekly health summary.
argument-hint: base ref (default origin/main), or "weekly"
---

# Quality report

The person shouldn't have to read every line to know whether the work is sound. Each PR carries three things:
facts from a script, a short narrative, and an independent review.

## 1. Facts (script)
```sh
python3 "${CLAUDE_PLUGIN_ROOT}/skills/quality-report/scripts/quality_report.py" --base origin/main --run-checks
```
- `--run-checks` runs the commands in `.betterbuilds/quality.env` (`CHECKS=go test=make test-go;lint=make lint`).
  Use it whenever CI can't be trusted (e.g. GitHub Actions blocked by billing): checks then run locally and the
  report says so.
- `GENERATED=` lists extra generated-file globs so they don't inflate the numbers.

## 2. How it was built (you write this, ≤ 12 lines)
- **What and why**: the outcome, the soul intent (I#) it serves, the problem (P#).
- **Approach**: the main design choice and the alternative you rejected.
- **Decisions made without you**: link the DECISIONS.md rows.
- **Look here first**: the 1–3 files or functions a reviewer should read, and why.
- **Verified by**: tests added, state-matrix rows covered, walkthrough personas (link the report).
- **Risks / follow-ups**: what could break, what's deliberately left.

## 3. Independent review
Launch the `quality-reviewer` agent on the diff (fresh context, not anchored on your reasoning). It checks the
repo's CLAUDE.md rules, correctness, tests that test behaviour, the soul checklist, and simplicity, and returns a
grade (A–D) with findings. Fix anything at "must fix" before asking for review; list the rest.

## Put it in the PR
Append under `## Quality` in the PR body: grade, the script output, the narrative, the reviewer's findings.
Keep it skimmable: the person should get the gist from the first three lines.

## Weekly health ("weekly")
Run the script with `--base` set to the commit from 7 days ago on main, and summarise: shipped PRs, test ratio,
flags trend, repeated review findings, and one suggestion to add to CLAUDE.md so the next week avoids the most
common issue. Send it with `reach-me` only if something needs attention.

## Pairs well with
- Claude Code's built-in `/code-review` and `/simplify`, and `superpowers:requesting-code-review`.
