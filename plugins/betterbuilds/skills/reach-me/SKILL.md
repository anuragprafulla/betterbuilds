---
name: reach-me
description: Reach the person on their phone when work needs them, without stopping work - a decision with a recommended default, an irreversible step that needs a yes, a build to try, or a blocker only they can fix. Picks the channel (Claude project thread, Claude's push notification via Remote Control, or an ntfy topic), formats a short actionable message, and keeps working on something else. Use whenever you'd otherwise wait for the person.
argument-hint: what you need from them
---

# Reach me (and keep going)

## When
- An irreversible or soul-level choice (see `orchestrate` rules). Reversible ones: decide and log instead.
- A build is on their phone to try.
- A blocker only they can clear (a credential, a paid service, a device to unlock).
- A long task finished while they were likely away.
Not for progress updates or things they can read later.

## Channel (first that applies)
1. **In a Claude project thread** (the `mcp__hearthbot__*` tools exist): a decision card for choices
   (`request_decision`, with the recommended option), otherwise `post_message`. The project app notifies their phone.
2. **In a cloud task working on GitHub** (autopilot): comment on the issue or PR, @-mention the owner, and request
   review or add `agent:needs-you`. GitHub mobile pushes mentions and review requests; nothing else needs setup.
3. **Claude Code with Remote Control connected**: the `PushNotification` tool (under 200 characters).
4. **ntfy** (scripts, the Mac's shipd, local sessions): `"${CLAUDE_PLUGIN_ROOT}/skills/reach-me/scripts/notify.sh" "<title>" "<message>" [url]`,
   topic from the plugin's `ntfy_topic` setting or `BETTERBUILDS_NTFY_TOPIC`. Use a long random topic: ntfy topics
   are public by name. Cloud environments may not allow ntfy.sh on their network.

The plugin also installs a `Notification` hook that forwards "Claude needs your permission / is waiting" events
to ntfy when a topic is set, so an unattended local session never sits silently.

## Message shape
Lead with the action, then the default, then what you're doing meanwhile:

> Need a yes: drop the unused `streaks` table on prod (can't undo). I'll hold it; meanwhile finishing the Week screen.

> Pick one: mascot direction A (paper crane), B (lantern), C (letterform). I'd go B. Continuing with B until you say.

> On your phone now: LifeOS 0.9 (412). Try 1) Today with no goals 2) add family walk at 7 pm. Reply with anything off.

## After sending
Continue with the next unblocked task. When the reply arrives, act on it; if it reverses a logged decision,
undo it and note that in DECISIONS.md.
