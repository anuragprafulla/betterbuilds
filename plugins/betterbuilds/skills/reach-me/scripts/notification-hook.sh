#!/usr/bin/env bash
# Claude Code Notification hook: forwards "needs permission" / "waiting for input" to ntfy if a topic is set.
# Reads the hook's JSON from stdin. Never fails the session.
TOPIC=${CLAUDE_PLUGIN_OPTION_NTFY_TOPIC:-${BETTERBUILDS_NTFY_TOPIC:-}}
[[ -z "$TOPIC" ]] && exit 0
INPUT=$(cat)
MSG=$(printf '%s' "$INPUT" | python3 -c 'import json,sys; d=json.load(sys.stdin); print(d.get("message","Claude needs you"))' 2>/dev/null || echo "Claude needs you")
PROJECT=$(basename "${CLAUDE_PROJECT_DIR:-$PWD}")
"$(dirname "$0")/notify.sh" "$PROJECT" "$MSG" >/dev/null 2>&1 || true
exit 0
