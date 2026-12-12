---
name: state-matrix
description: Design and verify every state of a screen, not just the happy one - first run with no data, empty after use, one item, heavy data, partial or missing fields, loading, offline, error, time edges, largest text, dark mode. Writes docs/product/states/<screen>.md, adds a fixture and preview or snapshot per state, and designs the missing ones. Use whenever designing, building or reviewing a screen or component, and whenever a design arrives with only populated artboards.
argument-hint: screen or component name
---

# State matrix: designs that survive real data

Designs usually show the typical, fully populated case. Real people first see the empty one. This skill makes
every state explicit before code is written, and makes each one a fixture so it can't quietly break later.

## Steps
1. **List the data the screen reads** (from the API schema, view model or props). For each field: can it be
   missing, empty, zero, huge, very long, in the past, or wrong?
2. **Fill the matrix** from `${CLAUDE_PLUGIN_ROOT}/templates/STATES.md` into `docs/product/states/<screen>.md`.
   Add rows the data implies (e.g. "no goals yet", "all blocks done", "a block with no goal").
3. **Design the missing states.** For each row the design doesn't cover, propose what the person sees and,
   most importantly, **the one next action**. First-run states are teaching moments, not blank pages: show what
   will appear here and the single step that makes it appear. Respect `SOUL.md` principles and voice.
   If there is a design tool (Paper, Figma), add the proposals as new artboards beside the originals;
   otherwise describe them in the matrix and build them as previews.
4. **Make each row a fixture.** Seed data or JSON fixtures named after the row (`Today_FirstRun.json`),
   a preview or gallery state per fixture, and a snapshot test per preview. Generate fixtures from the
   backend seed where the repo does that, so they can't drift from the API.
5. **Render and look.** Snapshot or screenshot every row (light, dark, largest text) and actually view the
   images. Truncation, overlap, orphan headers, "0 of 0", "NaN", "undefined", empty cards and dead ends are
   failures.
6. Tick the Covered column. A screen isn't done with an unticked row; say which and why in the PR.

## Heuristics for empty and first-run states
- Never show a container with nothing in it. Replace it with what would be there and how to get it.
- Show numbers only when they mean something: "0 of 0" and "0 %" become words.
- A list of one should not look broken (no "1 items", no lonely divider).
- Heavy data: decide the cap and the overflow ("+12 more") before building.
- Partial data: decide which fields are optional in the UI, and match the API (an optional field in the API
  needs an empty presentation).
