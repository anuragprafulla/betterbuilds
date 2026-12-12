#!/usr/bin/env bash
# Send a push to the person's phone through ntfy.
# Usage: notify.sh "<title>" "<message>" [click-url]
# Topic: $CLAUDE_PLUGIN_OPTION_NTFY_TOPIC (plugin setting) or $BETTERBUILDS_NTFY_TOPIC. Server: $NTFY_SERVER (default https://ntfy.sh).
set -euo pipefail
TOPIC=${CLAUDE_PLUGIN_OPTION_NTFY_TOPIC:-${BETTERBUILDS_NTFY_TOPIC:-}}
if [[ -z "$TOPIC" ]]; then echo "NOT_SENT: no ntfy topic configured" >&2; exit 0; fi
TITLE=${1:-Claude}; MESSAGE=${2:-needs you}; CLICK=${3:-}
args=(--silent --show-error --max-time 10 -H "Title: $TITLE" -H "Tags: robot")
[[ -n "$CLICK" ]] && args+=(-H "Click: $CLICK")
curl "${args[@]}" --data-binary "$MESSAGE" "${NTFY_SERVER:-https://ntfy.sh}/$TOPIC" >/dev/null && echo "SENT"
