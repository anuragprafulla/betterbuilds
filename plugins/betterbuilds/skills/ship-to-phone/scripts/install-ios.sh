#!/usr/bin/env bash
# Build an iOS app from a git ref and install + launch it on a paired iPhone (Wi-Fi or cable).
# Usage: install-ios.sh [--ref <git ref>] [--device <udid|name>] [--no-launch]
# Reads .betterbuilds/ship.env from the repo root. Prints INSTALLED ... or NO_DEVICE / BUILD_FAILED.
set -euo pipefail

REF="" ; LAUNCH=1 ; DEVICE_ARG=""
while [[ $# -gt 0 ]]; do
  case "$1" in
    --ref) REF="$2"; shift 2 ;;
    --device) DEVICE_ARG="$2"; shift 2 ;;
    --no-launch) LAUNCH=0; shift ;;
    *) echo "unknown argument: $1" >&2; exit 2 ;;
  esac
done

ROOT=$(git rev-parse --show-toplevel)
cd "$ROOT"
ENV_FILE="$ROOT/.betterbuilds/ship.env"
[[ -f "$ENV_FILE" ]] || { echo "missing $ENV_FILE (copy ship.env.example)" >&2; exit 2; }
# shellcheck disable=SC1090
source "$ENV_FILE"
: "${SCHEME:?set SCHEME in ship.env}" "${BUNDLE_ID:?set BUNDLE_ID in ship.env}"
CONFIGURATION=${CONFIGURATION:-Debug}
DEVICE=${DEVICE_ARG:-${DEVICE:-}}

if [[ -n "$REF" ]]; then
  git fetch --quiet origin "$REF" && git switch --quiet --detach FETCH_HEAD
fi

# Pick the device: a given UDID/name, else the first paired iPhone that is available.
DEV_JSON=$(mktemp); trap 'rm -f "$DEV_JSON"' EXIT
xcrun devicectl list devices --json-output "$DEV_JSON" >/dev/null 2>&1 || true
UDID=$(python3 - "$DEV_JSON" "$DEVICE" <<'PY'
import json, sys
path, want = sys.argv[1], sys.argv[2]
try:
    devices = json.load(open(path))["result"]["devices"]
except Exception:
    devices = []
for d in devices:
    hw, props, conn = d.get("hardwareProperties", {}), d.get("deviceProperties", {}), d.get("connectionProperties", {})
    if hw.get("platform") != "iOS" or conn.get("pairingState") != "paired":
        continue
    if conn.get("tunnelState") == "unavailable":
        continue
    ids = {hw.get("udid"), d.get("identifier"), props.get("name")}
    if not want or want in ids:
        print(hw.get("udid") or d.get("identifier")); break
PY
)
if [[ -z "$UDID" ]]; then
  echo "NO_DEVICE: no paired, reachable iPhone${DEVICE:+ matching '$DEVICE'}. Unlock it and join the same Wi-Fi, or plug it in."
  exit 3
fi

DERIVED="$ROOT/.betterbuilds/DerivedData"
SRC=(); [[ -n "${WORKSPACE:-}" ]] && SRC=(-workspace "$WORKSPACE") || SRC=(-project "${PROJECT:?set PROJECT or WORKSPACE}")
# shellcheck disable=SC2086
if ! xcodebuild build "${SRC[@]}" -scheme "$SCHEME" -configuration "$CONFIGURATION" \
     -destination "id=$UDID" -derivedDataPath "$DERIVED" -quiet ${XCODE_FLAGS:-}; then
  echo "BUILD_FAILED"; exit 4
fi

APP=$(find "$DERIVED/Build/Products/$CONFIGURATION-iphoneos" -maxdepth 1 -name '*.app' | head -1)
[[ -n "$APP" ]] || { echo "BUILD_FAILED: no .app found"; exit 4; }
xcrun devicectl device install app --device "$UDID" "$APP" >/dev/null
VERSION=$(/usr/libexec/PlistBuddy -c 'Print CFBundleShortVersionString' "$APP/Info.plist" 2>/dev/null || echo "?")
BUILD=$(/usr/libexec/PlistBuddy -c 'Print CFBundleVersion' "$APP/Info.plist" 2>/dev/null || echo "?")
if [[ $LAUNCH -eq 1 ]]; then
  xcrun devicectl device process launch --device "$UDID" --terminate-existing "$BUNDLE_ID" >/dev/null || true
fi
echo "INSTALLED $BUNDLE_ID $VERSION ($BUILD) from $(git rev-parse --short HEAD) on $UDID"
