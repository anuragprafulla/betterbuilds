---
name: walkthrough
description: Verify a change the way a person would, not just functionally - drive the real app (iOS simulator or browser) as several personas (brand-new user, returning user, heavy user, interrupted user), screenshot every step, and log friction in flows, interactions, copy, layout and feel against usability heuristics and the product soul. Use before calling any user-facing work done, before merging a UI PR, and when asked to "test it like a human", "try the flow", "QA" or "dogfood".
argument-hint: the flow or feature to walk through
---

# Walkthrough: verify like a person

Tests say the code does what the code says. A walkthrough asks whether a person can get what they came for,
and how it feels. Run it in a fresh context (the `ux-walker` agent) so it isn't anchored on the implementation.

## Set up the driver
- **iOS:** XcodeBuildMCP (getsentry/XcodeBuildMCP) gives build, launch, `describe_ui`, tap, type, swipe and
  screenshot on a simulator. Without it: `xcrun simctl` to boot, install, launch and `io screenshot`, plus
  launch arguments or deep links to reach a state.
- **Web:** Playwright MCP (microsoft/playwright-mcp) or the repo's own Playwright e2e setup.
- Start each persona from a **clean install with that persona's data**: the fixtures from the `state-matrix`
  skill (first run, typical, heavy). Freeze the clock if the app supports it.

## Personas (run at least the first two)
1. **New** — just installed, no data, doesn't know the vocabulary. Goal: get first value.
2. **Returning** — typical data, comes back mid-day with one specific thing to do.
3. **Heavy** — 10× data, long names, many goals.
4. **Interrupted** — backgrounds the app mid-task, comes back later, network drops, rotates or changes text size.
Add the persona the feature is really for if it's none of these.

## For each persona
1. Write the goal in their words ("I want to add my gym session for tonight").
2. Do it by **looking and tapping only**: read the screen (`describe_ui` / accessibility tree / screenshot),
   decide like that person would, act. Don't use knowledge of the code to find hidden paths.
3. Screenshot every step into `docs/walkthroughs/<date>-<feature>/<persona>-<nn>.png`.
4. At each step note anything from `references/heuristics.md`: unclear next action, dead ends, jargon,
   surprise, slow or missing feedback, too many taps, lost work, layout faults, accessibility.
5. Note anything that contradicts `docs/product/SOUL.md` (a soft intent enforced hard, the wrong voice).

## Report
Write `docs/walkthroughs/<date>-<feature>/REPORT.md`:
- Per persona: goal, reached it? (yes / with trouble / no), taps taken vs ideal, time.
- Findings table: severity (blocker / major / minor / polish), persona, step + screenshot, what happened,
  what a person expected, suggested fix.
- Fix blockers and majors in the same branch, then re-run that persona. Minors go to the PR body.
Link the report in the PR. Attach the 3–5 most telling screenshots.

## Pairs well with
- `superpowers:verification-before-completion` (evidence before claims) for the functional half.
- The repo's existing visual checks (snapshot diffs, galleries). A walkthrough complements them; it doesn't replace them.
