---
name: adopt
description: Set up an app repository for the betterbuilds workflow - product docs (soul, research, decisions, state matrices), the CLAUDE.md workflow section, plugin settings so every session gets the skills, local quality checks, and the phone-install config for iOS apps - then draft the soul from what the repo already says. Use when starting a new app, or bringing an existing repo onto this workflow.
argument-hint: repo path (default the current repo)
---

# Adopt betterbuilds in a repo

1. Run the scaffold (never overwrites existing files):
   ```sh
   python3 "${CLAUDE_PLUGIN_ROOT}/skills/adopt/scripts/adopt.py" . [--ios]
   ```
   It adds `docs/product/{SOUL,RESEARCH,DECISIONS}.md`, `docs/product/states/_TEMPLATE.md`,
   `.betterbuilds/quality.env` (and `ship.env` for iOS), the `## Workflow (betterbuilds)` section in CLAUDE.md,
   and `.claude/settings.json` entries that enable this plugin and obra/superpowers for everyone who opens the repo.
2. **Fill the config from the repo**: `CHECKS` in quality.env from the Makefile or package scripts (test, lint,
   typecheck, codegen drift); `ship.env` from the Xcode project (project, scheme, bundle id).
3. **Draft the soul** with the `soul` skill from the repo's plan, briefs, ADRs and README. Mark it as a draft for
   the person, list every intent you inferred and its firmness, and flag any existing rule in code or ADRs that
   looks harder than its intent.
4. **Seed one state matrix** for the most-used screen with the `state-matrix` skill, so the pattern is visible.
5. Keep CLAUDE.md lean: the workflow section points at skills; don't copy skill text into it.
6. Open a PR titled "Adopt the betterbuilds workflow" with the quality report.
