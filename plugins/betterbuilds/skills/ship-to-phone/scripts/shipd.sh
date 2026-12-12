#!/usr/bin/env bash
# betterbuilds shipd: puts every new commit on main onto your iPhone, with no one watching.
# Runs on the Mac the iPhone is paired with, every few minutes (launchd; see shipd.plist).
#
# For each line "owner/repo" in ~/.betterbuilds/shipd.repos:
#   keeps its own clone in ~/.betterbuilds/shipd/<repo> (never touches your working copy),
#   and when origin/main has moved since the last build it put on the phone:
#   builds and installs it (install-ios.sh), then tells you what to try:
#     - comments on the merged PR with the PR's "## Try on phone" section and the build number
#     - pushes to your phone via ntfy if BETTERBUILDS_NTFY_TOPIC is set (and/or iMessage to SHIPD_IMESSAGE_TO)
#   If the phone isn't reachable it tries again next run, and tells you once.
# Logs: ~/.betterbuilds/shipd/shipd.log
set -uo pipefail
export PATH="$PATH:/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin"  # launchd starts with a bare PATH
HERE=$(cd "$(dirname "$0")" && pwd)
HOME_DIR="$HOME/.betterbuilds"; WORK="$HOME_DIR/shipd"; mkdir -p "$WORK"
LOG="$WORK/shipd.log"; exec >>"$LOG" 2>&1
[[ -f "$HOME_DIR/shipd.env" ]] && source "$HOME_DIR/shipd.env"   # BETTERBUILDS_NTFY_TOPIC, SHIPD_IMESSAGE_TO
LOCK="$WORK/.lock"; mkdir "$LOCK" 2>/dev/null || exit 0; trap 'rmdir "$LOCK"' EXIT
ts() { date '+%Y-%m-%d %H:%M:%S'; }

tell() {  # tell "<title>" "<message>"
  [[ -n "${BETTERBUILDS_NTFY_TOPIC:-}" ]] && BETTERBUILDS_NTFY_TOPIC="$BETTERBUILDS_NTFY_TOPIC" \
    "$HERE/../../reach-me/scripts/notify.sh" "$1" "$2" >/dev/null 2>&1
  if [[ -n "${SHIPD_IMESSAGE_TO:-}" ]]; then
    osascript -e 'on run argv' -e 'tell application "Messages" to send (item 1 of argv) to buddy (item 2 of argv) of (service 1 whose service type is iMessage)' -e 'end run' "$1: $2" "$SHIPD_IMESSAGE_TO" >/dev/null 2>&1
  fi
}

[[ -f "$HOME_DIR/shipd.repos" ]] || { echo "$(ts) no $HOME_DIR/shipd.repos"; exit 0; }
while read -r REPO; do
  [[ -z "$REPO" || "$REPO" == \#* ]] && continue
  NAME=${REPO#*/}; DIR="$WORK/$NAME"; STATE="$WORK/$NAME.shipped"; TOLD="$WORK/$NAME.told"
  [[ -d "$DIR/.git" ]] || gh repo clone "$REPO" "$DIR" -- --quiet || { echo "$(ts) $REPO: clone failed"; continue; }
  git -C "$DIR" fetch --quiet origin main || { echo "$(ts) $REPO: fetch failed"; continue; }
  SHA=$(git -C "$DIR" rev-parse origin/main)
  [[ "$SHA" == "$(cat "$STATE" 2>/dev/null)" ]] && continue
  [[ -f "$DIR/.betterbuilds/ship.env" ]] || git -C "$DIR" show origin/main:.betterbuilds/ship.env >/dev/null 2>&1 || { echo "$(ts) $REPO: no .betterbuilds/ship.env on main"; echo "$SHA" > "$STATE"; continue; }
  echo "$(ts) $REPO: building ${SHA:0:9}"
  OUT=$(cd "$DIR" && "$HERE/install-ios.sh" --ref main 2>&1); CODE=$?
  echo "$OUT" | tail -5
  PR=$(gh api "repos/$REPO/commits/$SHA/pulls" --jq '.[0].number' 2>/dev/null)
  case $CODE in
    0)
      echo "$SHA" > "$STATE"; rm -f "$TOLD"
      BUILD=$(echo "$OUT" | sed -n 's/^INSTALLED //p')
      TRY=""; [[ -n "$PR" ]] && TRY=$(gh api "repos/$REPO/pulls/$PR" --jq .body | awk '/^## Try on phone/{f=1;next} /^## /{f=0} f' | sed '/^\s*$/d' | head -12)
      [[ -n "$PR" ]] && gh api "repos/$REPO/issues/$PR/comments" -f body="On your phone now: \`$BUILD\`.
${TRY:+
Try:
$TRY}" >/dev/null
      tell "$NAME on your phone" "$(echo "${TRY:-New build from main.}" | head -3 | tr '\n' ' ')" ;;
    3)  # NO_DEVICE: retry next run, tell once per commit
      [[ "$(cat "$TOLD" 2>/dev/null)" == "$SHA" ]] || { tell "$NAME build waiting" "Unlock your iPhone on the same Wi-Fi as the Mac; I'll install it then."; echo "$SHA" > "$TOLD"; } ;;
    *)  # build failed: tell once, don't retry this commit
      echo "$SHA" > "$STATE"
      [[ -n "$PR" ]] && gh api "repos/$REPO/issues/$PR/comments" -f body="Couldn't build main (\`${SHA:0:9}\`) for the phone:
\`\`\`
$(echo "$OUT" | tail -25)
\`\`\`" >/dev/null
      tell "$NAME build failed" "main ${SHA:0:9} didn't build for the phone. Details on PR #${PR:-?}." ;;
  esac
done < "$HOME_DIR/shipd.repos"
