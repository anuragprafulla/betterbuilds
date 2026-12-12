#!/usr/bin/env python3
"""Pick a paired, reachable iPhone from `xcrun devicectl list devices --json-output <file>`.

Usage: devices.py <json file> [udid-or-name]   prints the hardware UDID (what xcodebuild and devicectl take), or nothing.
Field names follow devicectl's JSON (result.devices[]: hardwareProperties.{udid,platform,deviceType,reality},
connectionProperties.{pairingState,tunnelState,transportType}, deviceProperties.name).
"""
import json, sys


def pick(doc, want=""):
    devices = (doc.get("result") or {}).get("devices") or []
    ranked = []
    for d in devices:
        hw, conn, props = d.get("hardwareProperties", {}), d.get("connectionProperties", {}), d.get("deviceProperties", {})
        if hw.get("platform") != "iOS" or hw.get("reality", "physical") != "physical":
            continue
        if conn.get("pairingState") != "paired" or conn.get("tunnelState") == "unavailable":
            continue
        ids = {hw.get("udid"), d.get("identifier"), props.get("name")}
        if want and want not in ids:
            continue
        # Prefer a live tunnel, then cable, then anything else that is paired.
        score = (conn.get("tunnelState") == "connected", conn.get("transportType") == "wired")
        ranked.append((score, hw.get("udid") or d.get("identifier")))
    ranked.sort(reverse=True)
    return ranked[0][1] if ranked else ""


if __name__ == "__main__":
    try:
        doc = json.load(open(sys.argv[1]))
    except Exception:
        doc = {}
    print(pick(doc, sys.argv[2] if len(sys.argv) > 2 else ""))
