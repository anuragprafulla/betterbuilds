---
name: autopilot
description: Set up the parts of the workflow that run on their own, with no session open - a cloud task that builds any GitHub issue labelled `agent` into a verified PR, a nightly task that triages, walks the app as a new user and files what it finds, and the Mac agent that installs every merge on the iPhone. Use when setting up a repo for hands-off work, or when asked how to make agents work without being kicked off.
argument-hint: owner/repo
---

# Autopilot: work that starts itself

A skill only runs when a session decides to use it. These pieces start without anyone:

| Piece | Runs where | Starts when | Does |
|---|---|---|---|
| **build-from-issue** | Claude cloud scheduled task (`routines/build-from-issue.md`) | an issue gets the `agent` label | builds it on a `claude/` branch, passes the gate, opens a PR with "Try on phone", requests your review |
| **nightly** | cloud scheduled task (`routines/nightly.md`) | every night | triages new issues, new-user API walkthrough on main (files bugs as `agent` issues), unsticks work, Monday health report |
| **review-pr** (optional) | cloud scheduled task (`routines/review-pr.md`) | a non-draft PR opens | independent second review |
| **shipd** | launchd on your Mac (`ship-to-phone/scripts/install-shipd.sh`) | main moves | builds, installs on your iPhone, comments "on your phone now, try…" on the PR, pushes to your phone |

Your loop becomes: **file an issue (or label one `agent`) → get a review request on your phone → tap Merge →
the build appears on the phone with what to try → reply on the PR or file an issue.**

## Set it up (once per repo)
Creating scheduled tasks acts on the person's account and runs on their usage, so get their yes first.
1. Labels: `agent`, `agent:working`, `agent:review`, `agent:needs-you`, `idea` (`gh api repos/<r>/labels -f name=…`).
2. The Claude GitHub App must be installed on the repo (GitHub triggers need it).
3. Create the tasks: in Claude Code, `/schedule` and paste each routine file's prompt, or on the web at
   claude.ai/code/routines (add the GitHub trigger "Issues → labeled", filter label `agent`, for build-from-issue).
   In a Claude project thread, the `create_trigger` tool does the same. Pick the repo and an environment whose
   network allows the repo's package registries.
4. On the Mac: `install-shipd.sh owner/repo` and fill `~/.betterbuilds/shipd.env` for phone pushes.
5. Turn on GitHub mobile notifications for review requests and mentions: that's how cloud tasks reach the phone.

## Limits to know
- Cloud tasks can't reach your Mac or phone: no simulator, no device. They do the API walkthrough; the UI pass
  happens on the Mac (Remote Control session or by shipd's build + your try).
- Cloud scheduled tasks are a research preview with hourly caps (see the Claude Code docs, "scheduled tasks").
- Phone builds talk to whatever API the app's build configuration points at. Backend changes reach the phone
  only once that API is deployed; check whether a merge deploys there automatically (in LifeOS, dev is manual).
