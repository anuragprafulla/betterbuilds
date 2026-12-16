#!/usr/bin/env python3
"""Set up an app repo for the betterbuilds workflow. Idempotent: never overwrites an existing file.

Usage: adopt.py <repo root> [--ios]
"""
import json, os, shutil, sys

PLUGIN = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
T = os.path.join(PLUGIN, "templates")
MARKETPLACE = {"betterbuilds": {"source": {"source": "github", "repo": "anuragprafulla/betterbuilds"}}}
PLUGINS = {"betterbuilds@betterbuilds": True, "superpowers@claude-plugins-official": True}
# Commands that only read or test. Pre-approving them removes most permission stops without allowing anything
# that changes the world outside the working copy. Pushes stay guarded by the gate hook.
ALLOW = ["Bash(git status*)", "Bash(git diff*)", "Bash(git log*)", "Bash(git show*)", "Bash(git branch*)",
         "Bash(git switch*)", "Bash(git add*)", "Bash(git commit*)", "Bash(git fetch*)", "Bash(git stash*)",
         "Bash(make test*)", "Bash(make lint*)", "Bash(make gen*)", "Bash(make build*)",
         "Bash(go test*)", "Bash(go vet*)", "Bash(go build*)", "Bash(golangci-lint*)",
         "Bash(swift test*)", "Bash(swift build*)", "Bash(xcodebuild*)", "Bash(xcrun simctl*)",
         "Bash(pnpm test*)", "Bash(pnpm lint*)", "Bash(pnpm typecheck*)", "Bash(pnpm build*)", "Bash(pnpm check*)",
         "Bash(python3 *gate.py*)", "Bash(python3 *quality_report.py*)", "Bash(curl -s*localhost*)"]
DENY = ["Bash(git push --force*)", "Bash(git push -f*)", "Bash(git push origin main*)", "Bash(git push origin master*)"]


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
    for name in ("SOUL.md", "MISREADS.md", "RESEARCH.md", "DECISIONS.md"):
        put(os.path.join(T, name), os.path.join(root, "docs/product", name), made)
    put(os.path.join(T, "STATES.md"), os.path.join(root, "docs/product/states/_TEMPLATE.md"), made)
    put(os.path.join(T, "FEATURE.md"), os.path.join(root, "docs/product/_FEATURE_TEMPLATE.md"), made)

    q = os.path.join(root, ".betterbuilds/quality.env")
    if not os.path.exists(q):
        os.makedirs(os.path.dirname(q), exist_ok=True)
        open(q, "w").write("# The branch PRs merge into; the gate and the quality report diff against it (default origin/main)\n# BASE=origin/main\n"
                           "# Checks the gate runs locally (name=command;...); CHECKS_DARWIN / CHECKS_LINUX run only there\nCHECKS=\nCHECKS_DARWIN=\n"
                           "# Extra generated-file globs\nGENERATED=\n# Changes here need a states note (UI) and a walkthrough (UI or API)\nUI_GLOBS=\nAPI_GLOBS=\n")
        made.append(q)
    put(os.path.join(T, "walkthrough.md"), os.path.join(root, ".betterbuilds/walkthrough.md"), made)
    if ios:
        put(os.path.join(PLUGIN, "skills/ship-to-phone/scripts/ship.env.example"), os.path.join(root, ".betterbuilds/ship.env"), made)
    gi = os.path.join(root, ".gitignore")
    lines = open(gi).read().splitlines() if os.path.exists(gi) else []
    add = [x for x in (".betterbuilds/DerivedData/", ".betterbuilds/gate/") if x not in lines]
    if add:
        open(gi, "a").write(("\n" if lines and lines[-1] else "") + "\n".join(add) + "\n")
        made.append(gi + " (+" + ", ".join(add) + ")")

    s = os.path.join(root, ".claude/settings.json")
    data = json.load(open(s)) if os.path.exists(s) else {}
    data.setdefault("extraKnownMarketplaces", {}).update(MARKETPLACE)
    data.setdefault("enabledPlugins", {}).update(PLUGINS)
    # Permission rules are the person's call: suggest them in a file, never write them into settings.
    sp = os.path.join(root, ".betterbuilds/suggested-permissions.json")
    if not os.path.exists(sp):
        json.dump({"permissions": {"allow": ALLOW, "deny": DENY}}, open(sp, "w"), indent=2)
        made.append(sp + " (for the person to review and copy into .claude/settings.json)")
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
