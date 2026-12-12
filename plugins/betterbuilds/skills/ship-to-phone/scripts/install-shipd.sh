#!/usr/bin/env bash
# One-time, on the Mac: install shipd as a launchd agent that runs every 3 minutes.
# Usage: install-shipd.sh owner/repo [owner/repo...]
set -euo pipefail
HERE=$(cd "$(dirname "$0")" && pwd)
[[ $# -gt 0 ]] || { echo "usage: install-shipd.sh owner/repo [...]"; exit 2; }
command -v gh >/dev/null || { echo "needs the GitHub CLI: brew install gh && gh auth login"; exit 2; }
mkdir -p "$HOME/.betterbuilds"
# Copy the scripts out of the plugin cache, which moves on every plugin update.
BIN="$HOME/.betterbuilds/bin"; mkdir -p "$BIN/ship" "$BIN/reach"
cp "$HERE"/{shipd.sh,install-ios.sh,devices.py} "$BIN/ship/"; cp "$HERE/../../reach-me/scripts/notify.sh" "$BIN/reach/"
sed -i '' 's#"$HERE/../../reach-me/scripts/notify.sh"#"$HERE/../reach/notify.sh"#' "$BIN/ship/shipd.sh"
for r in "$@"; do grep -qx "$r" "$HOME/.betterbuilds/shipd.repos" 2>/dev/null || echo "$r" >> "$HOME/.betterbuilds/shipd.repos"; done
[[ -f "$HOME/.betterbuilds/shipd.env" ]] || printf '# BETTERBUILDS_NTFY_TOPIC=your-long-random-topic\n# SHIPD_IMESSAGE_TO=you@icloud.com\n' > "$HOME/.betterbuilds/shipd.env"
PL="$HOME/Library/LaunchAgents/com.betterbuilds.shipd.plist"
sed "s#__SHIPD__#$BIN/ship/shipd.sh#" "$HERE/shipd.plist" > "$PL"
launchctl bootout "gui/$(id -u)" "$PL" 2>/dev/null || true
launchctl bootstrap "gui/$(id -u)" "$PL"
echo "shipd installed for: $(tr '\n' ' ' < "$HOME/.betterbuilds/shipd.repos")"
echo "Log: ~/.betterbuilds/shipd/shipd.log   Phone pushes: edit ~/.betterbuilds/shipd.env"
