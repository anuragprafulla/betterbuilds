---
name: ship-to-phone
description: Get builds onto the person's iPhone without anyone driving it - install shipd on their Mac once (every merge to main is built, installed over Wi-Fi or cable with xcrun devicectl, and announced with what to try), or install a branch on demand. Use when work is ready for the person to try, when they say "put it on my phone" or "install the latest", or when setting up a repo's phone loop.
argument-hint: "setup owner/repo | branch to install now"
---

# Ship to phone

Installing on an iPhone needs the Mac it's paired with. Cloud sessions can't do it; the Mac does it on its own.

## Normal path: shipd (no one involved after setup)
After the person merges a PR (one tap in GitHub mobile), **shipd** on their Mac notices main moved within
3 minutes, builds it, installs it, launches it, comments "On your phone now… Try: …" on the merged PR using the
PR's `## Try on phone` section, and pushes the same to their phone. If the phone is locked or away it retries every
run and tells them once. A failed build is reported on the PR once.

So: **every PR an agent opens must have a `## Try on phone` section** (2–4 numbered actions, each with what they
should see). That's the message the person gets.

### Setup (once, on the Mac, needs the person's go)
1. Pair the phone once by cable: Xcode → Window → Devices and Simulators → the iPhone → **Connect via network**.
   Developer Mode on. Signing: the Mac's Xcode is signed in to the team in the project.
2. In the repo, `.betterbuilds/ship.env` (project, scheme, bundle id, configuration). Use a configuration whose API
   the phone can reach (not localhost).
3. `"${CLAUDE_PLUGIN_ROOT}/skills/ship-to-phone/scripts/install-shipd.sh" owner/repo` (needs `gh auth login`).
   Optional pushes: set `BETTERBUILDS_NTFY_TOPIC` (ntfy app) or `SHIPD_IMESSAGE_TO` in `~/.betterbuilds/shipd.env`.
4. From a cloud thread, run these through a Remote Control session on the Mac (`start_remote_control`).

## On demand: a branch before merging
`"${CLAUDE_PLUGIN_ROOT}/skills/ship-to-phone/scripts/install-ios.sh" --ref <branch>` on the Mac. Prints
`INSTALLED …`, `NO_DEVICE` (unlock the phone / same Wi-Fi), or `BUILD_FAILED`.

## What's tested and what isn't
- Device selection (`devices.py`) has unit tests against devicectl's JSON shape; shipd's retry/announce/idempotence
  was run end to end with stand-ins for Xcode, devicectl and GitHub.
- Not yet run on a real Mac + iPhone. The first real run is the test: check `~/.betterbuilds/shipd/shipd.log`.
