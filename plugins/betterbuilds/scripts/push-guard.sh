#!/usr/bin/env bash
# PreToolUse hook (Bash): refuse `git push` of a feature branch whose HEAD hasn't passed the betterbuilds gate.
# Escape hatch for the person: BETTERBUILDS_GATE=off in the environment.
INPUT=$(cat)
CMD=$(printf '%s' "$INPUT" | python3 -c 'import json,sys; print(json.load(sys.stdin).get("tool_input",{}).get("command",""))' 2>/dev/null)
CWD=$(printf '%s' "$INPUT" | python3 -c 'import json,sys; print(json.load(sys.stdin).get("cwd",""))' 2>/dev/null)
[[ "${BETTERBUILDS_GATE:-on}" == "off" ]] && exit 0
[[ "$CMD" =~ (^|[;&|[:space:]])git([[:space:]]+-[cC][[:space:]]+[^[:space:]]+)*[[:space:]]+push([[:space:]]|$) ]] || exit 0
# Find the repo the push runs in: `git -C <dir>` or `cd <dir> &&`, else the hook's cwd.
DIR=$(printf '%s' "$CMD" | sed -nE 's/.*git -C ([^ ]+) .*push.*/\1/p'); [[ -z "$DIR" ]] && DIR=$(printf '%s' "$CMD" | sed -nE 's/^cd ([^ ;&]+).*/\1/p')
DIR=${DIR:-$CWD}; cd "${DIR/#\~/$HOME}" 2>/dev/null || exit 0
git rev-parse --git-dir >/dev/null 2>&1 || exit 0
[[ -f .betterbuilds/quality.env ]] || exit 0          # repo hasn't adopted betterbuilds
BRANCH=$(git branch --show-current)
[[ "$BRANCH" == "main" || "$BRANCH" == "master" || -z "$BRANCH" ]] && exit 0
GATE="$(dirname "$0")/gate.py"
python3 "$GATE" status >/dev/null 2>&1 && exit 0
# Docs/config-only branches pass straight through.
OUT=$(python3 "$GATE" run 2>&1) && exit 0
{ echo "Push blocked by the betterbuilds gate (this is how work gets verified before it reaches Prafulla)."; echo "$OUT"; echo "After fixing, run: python3 \"$GATE\" run   then push again."; } >&2
exit 2
