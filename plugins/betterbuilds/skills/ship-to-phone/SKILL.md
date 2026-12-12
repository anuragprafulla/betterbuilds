---
name: ship-to-phone
description: Get a build onto the person's iPhone without babysitting - merge the approved PR, build the app from main, install it on their paired iPhone over Wi-Fi or cable with xcrun devicectl, launch it, and message them exactly what to try. Use when work is ready for the person to try, when they say "ship it", "put it on my phone", "install the latest", or after a PR they approved merges.
argument-hint: PR number or branch (default main)
---

# Ship to phone

The loop the person used to drive by hand: merge → build → install → "try this". This skill does all of it and
ends with a short message telling them what to try.

## Where it runs
Installing on a phone needs the **Mac** the phone is paired with. If this session runs in the cloud, start a
Remote Control session on the Mac (in a Claude project thread: `start_remote_control` with the repo folder and
these instructions) and let it run the script. Locally, run it directly.

## One-time setup (per Mac and phone)
1. Pair once with a cable: Xcode → Window → Devices and Simulators → select the iPhone → tick
   **Connect via network**. Developer Mode on the phone must be on. After that it installs over Wi-Fi when both
   are on the same network.
2. In the app repo, copy `${CLAUDE_PLUGIN_ROOT}/skills/ship-to-phone/scripts/ship.env.example` to
   `.betterbuilds/ship.env` and fill in the project, scheme and bundle id. `DEVICE` may be left empty to use
   the first paired iPhone.

## Steps
1. **Merge.** Only a PR the person approved: their "ship it" in words, an approval on GitHub, or a standing rule
   in CLAUDE.md. If CI is unavailable (e.g. billing), run the repo's checks locally first and say so in the PR.
   Squash-merge, then `git switch main && git pull`.
2. **Build and install:**
   ```sh
   "${CLAUDE_PLUGIN_ROOT}/skills/ship-to-phone/scripts/install-ios.sh"            # main
   "${CLAUDE_PLUGIN_ROOT}/skills/ship-to-phone/scripts/install-ios.sh" --ref <branch>   # try a branch before merging
   ```
   It builds for the device, installs with `xcrun devicectl device install app`, launches the app and prints
   `INSTALLED <bundle id> <version> on <device>`. If the phone isn't reachable it prints `NO_DEVICE`: tell the
   person to unlock the phone and be on the same Wi-Fi (or plug it in), then retry once when they say so.
3. **Tell them what to try** (via `reach-me`, it goes to their phone): what changed in one line, then 2–4
   numbered things to try, each a concrete action and what they should see, then "reply with anything that
   feels off, a screenshot helps". Their reply is handled by the `feedback` skill.

## When away from the Mac
For builds that must reach the phone with no Mac awake, use TestFlight (archive, export, upload with an App
Store Connect API key) from CI or the Mac on a schedule. The script covers the local path only.
