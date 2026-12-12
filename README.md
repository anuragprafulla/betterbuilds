# betterbuilds

A reusable workflow for building apps with agents, packaged as a Claude Code plugin. It targets seven places
where agent-built apps go wrong and adds a skill, an agent or a hook for each, so the fix is part of the process
rather than another prompt to remember.

## Install in an app repo
```text
/plugin marketplace add anuragprafulla/betterbuilds
/plugin install betterbuilds@betterbuilds
/betterbuilds:adopt            # scaffolds docs/product, CLAUDE.md section, settings, checks
```
After `adopt`, the repo's `.claude/settings.json` enables the plugin (and obra/superpowers) for every session,
including cloud and project threads, so nobody has to install anything by hand again.

## The seven problems and what handles each

| # | Problem | What the kit does | Pieces |
|---|---|---|---|
| 1 | **Research**: what to build, is it unique | Problems before solutions, evidence for each, alternatives (including "a notebook"), an honest uniqueness verdict, riskiest assumptions, outcome-level requirements, and a build / don't / test-first decision | `research` skill, `RESEARCH.md` template |
| 2 | **Soul**: agents confuse intent with implementation | A soul doc with no implementation in it. Each intent has a **firmness** (soft/firm/hard), a **"does NOT require"** line and a **"layers with"** line. Before building, agents write an intent → mechanism note and pick the **softest mechanism** that satisfies it. A reviewer agent checks diffs for intents built too hard | `soul` skill, `SOUL.md`, `soul-keeper` agent |
| 3 | **Design**: breaks on empty/new-user data; derivative creative work | A state matrix per screen (first run, empty after use, one, heavy, partial, loading, offline, error, time edges, XL text, dark), each row a fixture + preview + snapshot. For creative asks: brief, banned clichés, concepts spread across axes, three genuinely different directions | `state-matrix`, `diverge` skills, `STATES.md` |
| 4 | **Self loop**: verification is functional only | Persona walkthroughs (new, returning, heavy, interrupted) in the real simulator or browser, by looking and tapping only, screenshots per step, friction scored against usability heuristics and the soul | `walkthrough` skill, `ux-walker` agent |
| 5 | **Orchestration**: needs babysitting | Small tasks in a dependency graph, parallel waves in worktrees, and a never-stall rule: reversible → decide and log; irreversible or soul-level → ask on the phone with a default and keep working elsewhere | `orchestrate` skill, `DECISIONS.md` |
| 6 | **Feedback**: merge → build → install → try is manual | One script builds from main or a branch, installs on the paired iPhone over Wi-Fi or cable (`xcrun devicectl`), launches it, and the agent texts you what to try. Your reply is split, classified (bug / flow / state / soul / idea), reproduced, fixed and shipped back | `ship-to-phone`, `feedback` skills |
| 7 | **No visibility on code quality** | Every PR ends with a quality section: facts from a script (tests per code line, generated vs hand-written, risky patterns, skipped tests, edited migrations, local checks when CI is down), a 12-line "how it was built", and a grade from an independent reviewer agent. Optional weekly health summary | `quality-report` skill, `quality-reviewer` agent |
| ✱ | **Reach me, don't wait** | Project thread → decision card; Claude Code with Remote Control → push notification; anywhere else → ntfy. A `Notification` hook forwards "Claude is waiting" to your phone | `reach-me` skill, hook |

Requirements change: everything the agents decide is logged in `DECISIONS.md` and reversible, the soul changes
rarely and only by you, and feature briefs and plans are cheap to rewrite.

## Built on community work (use these alongside)
The kit adds what's specific to this workflow and leans on existing skills for the rest:
- **[obra/superpowers](https://github.com/obra/superpowers)** (MIT): brainstorming, writing-plans, subagent-driven-development, dispatching-parallel-agents, verification-before-completion, requesting-code-review. Enabled by `adopt`; `orchestrate` uses its plan format and subagent flow.
- **[Anthropic frontend-design skill](https://github.com/anthropics/skills)**: pushes UI away from generic AI aesthetics; pairs with `diverge`.
- **[Anthropic knowledge-work-plugins: product-management](https://claude.com/marketplace/plugins/product-management)**: specs and competitive briefs; pairs with `research`.
- **[GitHub Spec Kit](https://github.com/github/spec-kit)**: its "constitution" idea (non-negotiables written once, plans checked against them) inspired the soul doc, which applies it to product intent.
- **[pbakaus/impeccable](https://github.com/pbakaus/impeccable)**: design critique and polish for web UI.
- **[getsentry/XcodeBuildMCP](https://github.com/getsentry/XcodeBuildMCP)** and **[microsoft/playwright-mcp](https://github.com/microsoft/playwright-mcp)**: drive the simulator and the browser for walkthroughs.
- **[Apple devicectl](https://developer.apple.com/documentation/xcode/interacting-with-devices-using-the-command-line)**: install and launch on a paired device from the command line.
- **[ntfy](https://ntfy.sh)**: phone pushes from hooks and scripts, a common Claude Code notification setup.
- Nielsen's 10 usability heuristics, extended in `walkthrough/references/heuristics.md`.

## Layout
```
.claude-plugin/marketplace.json
plugins/betterbuilds/
  .claude-plugin/plugin.json      (ntfy_topic setting)
  skills/  research soul state-matrix diverge walkthrough orchestrate ship-to-phone feedback quality-report reach-me adopt
  agents/  soul-keeper ux-walker quality-reviewer
  hooks/hooks.json                (Notification → ntfy)
  templates/ SOUL RESEARCH STATES DECISIONS FEATURE CLAUDE-section
```

## Changing the workflow
Edit a skill here, bump `version` in `plugin.json`, push. Repos pick it up on the next plugin update. When a
lesson repeats in one app (the `feedback` skill notes these), move it into the relevant skill so every app gets it.
