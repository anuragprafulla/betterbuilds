#!/usr/bin/env python3
"""Set up an app repo for the betterbuilds workflow. Idempotent: never overwrites an existing file.

Usage: adopt.py <repo root> [--ios]
"""
import json, os, shutil, sys

PLUGIN = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
T = os.path.join(PLUGIN, "templates")
MARKETPLACE = {"betterbuilds": {"source": {"source": "github", "repo": "anuragprafulla/betterbuilds"}}}
PLUGINS = {"betterbuilds@betterbuilds": True, "superpowers@claude-plugins-official": True}


def put(src, dst, made):
    if os.path.exists(dst):
        return
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    shutil.copy(src, dst)
    made.append(dst)


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    root = os.path.abspath(sys.argv[1]); ios = "--ios" in sys.argv
    made = []
    for name in ("SOUL.md", "RESEARCH.md", "DECISIONS.md"):
        put(os.path.join(T, name), os.path.join(root, "docs/product", name), made)
    put(os.path.join(T, "STATES.md"), os.path.join(root, "docs/product/states/_TEMPLATE.md"), made)
    put(os.path.join(T, "FEATURE.md"), os.path.join(root, "docs/product/_FEATURE_TEMPLATE.md"), made)

    q = os.path.join(root, ".betterbuilds/quality.env")
    if not os.path.exists(q):
        os.makedirs(os.path.dirname(q), exist_ok=True)
        open(q, "w").write("# Checks the quality report runs locally (name=command;...)\nCHECKS=\n# Extra generated-file globs\nGENERATED=\n")
        made.append(q)
    if ios:
        put(os.path.join(PLUGIN, "skills/ship-to-phone/scripts/ship.env.example"), os.path.join(root, ".betterbuilds/ship.env"), made)
    gi = os.path.join(root, ".gitignore")
    lines = open(gi).read().splitlines() if os.path.exists(gi) else []
    if ".betterbuilds/DerivedData/" not in lines:
        open(gi, "a").write(("\n" if lines and lines[-1] else "") + ".betterbuilds/DerivedData/\n")
        made.append(gi + " (+DerivedData)")

    s = os.path.join(root, ".claude/settings.json")
    data = json.load(open(s)) if os.path.exists(s) else {}
    data.setdefault("extraKnownMarketplaces", {}).update(MARKETPLACE)
    data.setdefault("enabledPlugins", {}).update(PLUGINS)
    os.makedirs(os.path.dirname(s), exist_ok=True)
    json.dump(data, open(s, "w"), indent=2); open(s, "a").write("\n")
    made.append(s + " (plugins)")

    cm = os.path.join(root, "CLAUDE.md")
    text = open(cm).read() if os.path.exists(cm) else ""
    if "## Workflow (betterbuilds)" not in text:
        open(cm, "a").write(("\n" if text and not text.endswith("\n") else "") + "\n" + open(os.path.join(T, "CLAUDE-section.md")).read())
        made.append(cm + " (+workflow section)")
    print("\n".join("created/updated: " + m for m in made) or "nothing to do")


if __name__ == "__main__":
    main()
