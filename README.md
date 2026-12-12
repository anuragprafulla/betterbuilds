# betterbuilds

A reusable workflow for building apps with agents that run without babysitting, packaged as a Claude Code plugin.

Version 0.1 was a set of skills. Skills only run when an agent decides to use them, so nothing in 0.1 ran on its
own. Version 0.2 adds the parts that do: a gate that blocks a push, cloud tasks that start from GitHub events, and
a Mac agent that puts each merge on the phone. It was then tested on LifeOS; the results are below.

## Your loop
1. **Ask** for something: file a GitHub issue from your phone with the label `agent`, or tell a Claude project
   thread. Bigger asks are split into one issue per slice.
2. **An agent builds it** in the cloud on a `claude/` branch. It can't push until the gate passes: an independent
   review, a soul check, a walkthrough as a new and a returning user, and the local checks. It opens a PR with
   `## Try on phone` and requests your review. GitHub pushes that request to your phone.
3. **You tap Merge.** That's the approval. Questions arrive the same way, each with a default, and other work
   keeps going while they wait.
4. **shipd on your Mac** sees main move, builds it, installs it on your iPhone over Wi-Fi, and messages you what
   to try.
5. **You reply** on the PR or file an issue. The `feedback` skill turns it into fixes.
6. **Nightly**, a cloud task triages new issues, walks the app as a brand-new user and files what breaks, and on
   Mondays posts a health report.

## The seven problems and what handles each

| # | Problem | Mechanism | Status |
|---|---|---|---|
| 1 | Research | `research` skill: problems before solutions, evidence, alternatives, uniqueness verdict, kill criteria | Written; not yet run on a real idea |
| 2 | Soul vs implementation | `SOUL.md` intents with **firmness** and **"does NOT require"**; `soul-keeper` agent required by the gate. **Every correction becomes a rule**: the `correction` skill fixes the instance and, in the same PR, amends SOUL.md and adds a `MISREADS.md` entry whose check the soul-keeper runs on every later diff; the gate won't pass a correction branch without it | **Proven**: run blind on LifeOS PR #5, it flagged the family-time hard block and 4 other intent issues |
| 3a | Designs break on empty / new-user states | `state-matrix` + the gate's states rule + **new-user API walkthrough** (gate and nightly) | **Proven**: found 2 new-user bugs in LifeOS (Fill 422, `goals: null`), fixed in PR #17 |
| 3b | Derivative creative work | `diverge` skill: banned clichés, axes, three distinct directions | Written; not yet run |
| 4 | Verification is only functional | Walkthrough **API pass** (runs anywhere) + **UI pass** (Mac), personas, heuristics; required by the gate | API pass **proven** (above). UI pass needs a Mac and hasn't run yet |
| 5 | Orchestration / babysitting | One issue = one session = one PR, started by the **cloud task** on label; never-stall rules; push gate | Gate **proven** on PR #17. Cloud tasks written but **not created yet** (they need your OK) |
| 6 | Merge → build → install → try | **shipd** (launchd on the Mac) + `## Try on phone` in every PR | Device picking unit-tested; shipd flow run end to end with stand-ins for Xcode and GitHub. **Not yet run on your Mac** |
| 7 | No visibility on quality | Gate output in every PR: review grade and must-fix list first, then facts and local checks; weekly health | **Proven**: a blind review of PR #14 found the shipped bug. The facts script alone said "no flags" |

## What doesn't work (yet), honestly
- **Where Claude runs matters.** Cloud sessions and project threads don't install plugins from a repo's settings,
  and project threads skip repo hooks and permission rules. So turn the plugin on in your claude.ai account. The
  push gate's hook may not fire there; the written definition of done in CLAUDE.md and the `review-pr` cloud task
  back it up.
- **The phone loop needs your Mac awake** and the phone on the same Wi-Fi (or plugged in). Cloud agents can't run
  the simulator or reach the phone.
- **Backend changes reach the phone only after a dev deploy.** The phone build talks to the dev API. CI and deploys
  now run on the self-hosted Mac runner (since 12 Dec 2026), but a merge to main deploys only to prod (and only with
  `PROD_AUTO_DEPLOY` plus approval); dev is a manual "Run workflow". So a merged backend fix isn't on the phone
  until someone runs the dev deploy. Next step: have shipd or the deploy workflow push merges to dev.
- **Subagent reviews cost tokens.** Each gate run makes about two reviewer calls. On a docs-only change the gate
  skips them.

## Built on (and how it differs)
- **[obra/superpowers](https://github.com/obra/superpowers)**:
  - Brainstorming has a hard approval gate before any code and one question at a time. It has no market or
    competitor research, which `research` adds.
  - Subagent-driven development runs implementers **strictly one at a time**, with a spec review and a quality
    review after each task. `orchestrate` uses it inside a branch and gets parallelism from separate issues and
    sessions instead.
  - The gate's review step follows its rule that "implementer self-review never replaces the task review".
- **[GitHub Spec Kit](https://github.com/github/spec-kit)**: its constitution → specify → plan → tasks → implement
  flow keeps engineering principles in a constitution. `SOUL.md` is the product-side counterpart: intent, how firm
  each part is, and what it doesn't require.
- **[Kiro specs](https://kiro.dev/docs/specs/)** (requirements → design → tasks) and **[BMAD](https://github.com/bmad-code-org/BMAD-METHOD)**
  (analyst / PM / architect / UX roles): both are heavier, phase-by-phase processes. This kit keeps one brief per
  feature and spends the effort on verification instead.
- **[Anthropic's product-management plugin](https://claude.com/marketplace/plugins/product-management)**: its
  `/competitive-brief` and `/synthesize-research` pair with `research`.
- **[Anthropic frontend-design](https://github.com/anthropics/skills)** and **[impeccable](https://github.com/pbakaus/impeccable)**:
  web UI taste and critique; pair with `diverge`.
- **[Claude Code scheduled tasks](https://code.claude.com/docs/en/routines)**: schedule, GitHub-event and API
  triggers, running in the cloud. These are what autopilot uses.
- **[Claude Code agent teams](https://code.claude.com/docs/en/agent-teams)**: experimental parallel sessions. The
  docs advise them for research and review, not same-file implementation, which matches `orchestrate`.
- **[XcodeBuildMCP](https://github.com/getsentry/XcodeBuildMCP)**, **[Playwright MCP](https://github.com/microsoft/playwright-mcp)**,
  **[devicectl](https://developer.apple.com/documentation/xcode/interacting-with-devices-using-the-command-line)**
  (field names checked against [node-devicectl](https://github.com/appium/node-devicectl)'s types), and
  **[ntfy](https://ntfy.sh)**.

## Install
- **Everywhere, including cloud threads:** turn the plugin on for your claude.ai account at
  claude.ai/customize/plugins.
- **Terminal:** `/plugin marketplace add anuragprafulla/betterbuilds`, then `/plugin install betterbuilds@betterbuilds`.
- **Per repo:** `/betterbuilds:adopt`, then `/betterbuilds:autopilot`. Autopilot asks before it creates cloud tasks
  or installs shipd.

## Layout
```
plugins/betterbuilds/
  scripts/        gate.py (definition of done), push-guard.sh (PreToolUse hook on git push)
  hooks/          push gate + Notification → phone
  routines/       cloud task prompts: build-from-issue, nightly, review-pr
  skills/         research soul correction state-matrix diverge walkthrough orchestrate autopilot
                  ship-to-phone (install-ios, shipd, devices.py + tests) feedback quality-report reach-me adopt
  agents/         soul-keeper ux-walker quality-reviewer
  templates/      SOUL RESEARCH STATES DECISIONS FEATURE walkthrough CLAUDE-section
```
