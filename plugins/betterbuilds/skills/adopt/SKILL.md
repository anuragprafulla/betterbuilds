---
name: adopt
description: Set up an app repository for the betterbuilds workflow - product docs (soul, research, decisions, state matrices), the CLAUDE.md workflow section, plugin settings so every session gets the skills, local quality checks, and the phone-install config for iOS apps - then draft the soul from what the repo already says. Use when starting a new app, or bringing an existing repo onto this workflow.
argument-hint: repo path (default the current repo)
---

# Adopt betterbuilds in a repo

## Get the plugin everywhere (once per person)
Where Claude runs decides what loads:
- **Terminal / Mac / Remote Control:** `/plugin marketplace add anuragprafulla/betterbuilds` then
  `/plugin install betterbuilds@betterbuilds`. Hooks (the push gate) and repo permission rules apply here.
- **Cloud sessions, scheduled tasks and Claude project threads:** they do **not** read a repo's
  `extraKnownMarketplaces`, and project threads also skip repo hooks and permission rules. Turn the plugin on for
  the claude.ai account instead (claude.ai/customize/plugins, upload the plugin or add the marketplace there);
  synced plugins load in cloud sessions and threads. Because hooks may not run there, the gate is also the written
  definition of done in CLAUDE.md, and the `review-pr` cloud task re-checks every PR.

## Scaffold the repo
1. Run (never overwrites existing files):
   ```sh
   python3 "${CLAUDE_PLUGIN_ROOT}/skills/adopt/scripts/adopt.py" . [--ios]
   ```
   Adds `docs/product/{SOUL,MISREADS,RESEARCH,DECISIONS}.md`, `docs/product/states/_TEMPLATE.md`, `.betterbuilds/`
   (`quality.env`, `walkthrough.md`, `ship.env` for iOS), git-ignores `.betterbuilds/gate/`, adds the workflow
   section to CLAUDE.md, and enables the plugins in `.claude/settings.json`. It writes
   `.betterbuilds/suggested-permissions.json` (read/test commands pre-approved, force-pushes and pushes to main
   denied) for the person to review and copy into their settings: fewer permission stops is their decision, so
   agents never edit permission rules themselves.
2. **Fill the config from the repo**: `CHECKS` / `CHECKS_DARWIN`, `UI_GLOBS`, `API_GLOBS`, `GENERATED` in
   quality.env, and `BASE` when PRs merge into a branch other than main (e.g. `BASE=origin/develop`); how to start the stack and make a fresh user in walkthrough.md (write a small script if it takes
   more than two commands, and run it once to prove it); `ship.env` from the Xcode project.
3. **Draft the soul** with the `soul` skill from the repo's plan, briefs and ADRs. Mark it a draft, list inferred
   intents and their firmness, and run the soul-keeper over the code for rules harder than their intent.
4. **Seed one state matrix** for the most-used screen, and run one API walkthrough as a new user. Whatever it finds
   is the first issue for autopilot.
5. **Autopilot** (`autopilot` skill): labels, cloud tasks, shipd on the Mac. Ask the person first.
6. Open a PR "Adopt the betterbuilds workflow".
