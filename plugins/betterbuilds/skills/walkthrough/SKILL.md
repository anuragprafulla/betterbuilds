---
name: walkthrough
description: Verify a change the way a person would, not just functionally - drive the real app (iOS simulator or browser) as several personas (brand-new user, returning user, heavy user, interrupted user), screenshot every step, and log friction in flows, interactions, copy, layout and feel against usability heuristics and the product soul. Use before calling any user-facing work done, before merging a UI PR, and when asked to "test it like a human", "try the flow", "QA" or "dogfood".
argument-hint: the flow or feature to walk through
---

# Walkthrough: verify like a person

Tests say the code does what the code says. A walkthrough asks whether a person can get what they came for,
and how it feels. Run it in a fresh context (the `ux-walker` agent) so it isn't anchored on the implementation.

## Two passes
**1. API pass (runs anywhere, including cloud sessions). Always do it.** Start the real backend, make a fresh
account, and do each persona's goal through the API the way the client would, request by request. Read every
response as the screen would: errors and 4xx on normal actions, `null` where the contract wants a value, empty
lists with no next action, copy that leaks internal words. The repo says how in `.betterbuilds/walkthrough.md`
(how to start the stack, make a fresh user, authenticate, freeze the clock). In its first real run on LifeOS this
pass found two new-user bugs in under ten requests that the unit tests and the PR review had missed.

**2. UI pass (needs a Mac).** Drive the simulator: XcodeBuildMCP (getsentry/XcodeBuildMCP) for build, launch,
`describe_ui`, tap, type, screenshot; or `xcrun simctl` plus launch arguments. Web: Playwright MCP or the repo's
e2e setup. From a cloud session, do this through a Remote Control session on the Mac; if none is reachable, say
so under `## Not done` in the PR rather than skipping silently.

Start each persona from a **clean account with that persona's data** (the state-matrix fixtures: first run,
typical, heavy) and a frozen clock where the app supports it.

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
Write the report to the path the gate asks for (`.betterbuilds/gate/<branch>/walkthrough.md`), and for big
features also to `docs/walkthroughs/<date>-<feature>/REPORT.md` with screenshots:
- Per persona: goal, reached it? (yes / with trouble / no), taps taken vs ideal, time.
- Findings table: severity (blocker / major / minor / polish), persona, step + screenshot, what happened,
  what a person expected, suggested fix.
- Fix blockers and majors in the same branch, then re-run that persona. Minors go to the PR body.
Link the report in the PR. Attach the 3–5 most telling screenshots.

## Pairs well with
- `superpowers:verification-before-completion` (evidence before claims) for the functional half.
- The repo's existing visual checks (snapshot diffs, galleries). A walkthrough complements them; it doesn't replace them.
