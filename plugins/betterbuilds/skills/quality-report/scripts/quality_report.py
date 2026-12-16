#!/usr/bin/env python3
"""Code-quality facts for a branch, as Markdown.

Usage: quality_report.py [--base REF] [--run-checks] [--repo .]  (REF defaults to BB_BASE, else BASE in .betterbuilds/quality.env, else origin/main)
Config (optional): .betterbuilds/quality.env with
  GENERATED=glob,glob        paths that are generated (counted apart)
  CHECKS=name=cmd;name=cmd   commands to run with --run-checks (e.g. "go test=make test-go;lint=make lint")
  CHECKS_DARWIN=... / CHECKS_LINUX=...   extra checks that only run on that platform (e.g. Xcode tests)
  A command that exits 127 (tool not installed) is reported as skipped, not failed.
"""
import argparse, fnmatch, os, re, subprocess, sys, time

DEFAULT_GENERATED = ["*/generated/*", "*Generated*.swift", "*.gen.go", "*_gen.go", "*.pb.go", "*.gen.ts",
                     "*schema.d.ts", "*.lock", "package-lock.json", "pnpm-lock.yaml", "go.sum", "*.snap",
                     "*/__Snapshots__/*", "*.png", "*.jpg", "*/fixtures/*"]
TEST_PATTERNS = ["*_test.go", "*Tests/*", "*Tests.swift", "*.test.ts", "*.test.tsx", "*.spec.ts", "*/tests/*",
                 "*/e2e/*", "test_*.py", "*_test.py"]
DOC_PATTERNS = ["*.md", "docs/*"]
RISKY = [
    (r"\btry!|\bas! ", "Swift force try/cast"),
    (r"\bfatalError\(", "Swift fatalError"),
    (r"\bpanic\(", "Go panic"),
    (r"//\s*nolint|eslint-disable|@ts-ignore|@ts-expect-error|swiftlint:disable", "lint suppressed"),
    (r"\bconsole\.log\(|^\s*print\(|fmt\.Println\(", "debug print"),
    (r"t\.Skip\(|XCTSkip|\b(it|test|describe)\.(skip|only)\(|@pytest\.mark\.skip", "test skipped/focused"),
    (r":\s*any\b|as any\b", "TypeScript any"),
    (r"(?i)(api[_-]?key|secret|password|token)\s*[:=]\s*['\"][^'\"]{8,}", "possible secret"),
]
MARKERS = re.compile(r"\b(TODO|FIXME|HACK|XXX)\b")


def sh(cmd, cwd, check=True):
    r = subprocess.run(cmd, cwd=cwd, shell=isinstance(cmd, str), capture_output=True, text=True)
    if check and r.returncode != 0:
        sys.exit(f"command failed: {cmd}\n{r.stderr}")
    return r.stdout


def match(path, globs):
    return any(fnmatch.fnmatch(path, g) or fnmatch.fnmatch("/" + path, g) for g in globs)


def load_env(repo):
    cfg = {}
    p = os.path.join(repo, ".betterbuilds", "quality.env")
    if os.path.exists(p):
        for line in open(p):
            line = line.strip()
            if line and not line.startswith("#") and "=" in line:
                k, v = line.split("=", 1)
                cfg[k.strip()] = v.strip().strip('"')
    return cfg


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", help="the branch work merges into (default: BB_BASE, else BASE in quality.env, else origin/main)")
    ap.add_argument("--repo", default=".")
    ap.add_argument("--run-checks", action="store_true")
    a = ap.parse_args()
    repo = sh(["git", "rev-parse", "--show-toplevel"], a.repo).strip()
    cfg = load_env(repo)
    a.base = a.base or os.environ.get("BB_BASE") or cfg.get("BASE") or "origin/main"
    generated = DEFAULT_GENERATED + [g for g in cfg.get("GENERATED", "").split(",") if g]
    base = sh(["git", "merge-base", a.base, "HEAD"], repo).strip()

    cats = {k: [0, 0, 0] for k in ("code", "tests", "generated", "docs", "other")}  # files, +, -
    code_dirs, test_dirs, big_new = set(), set(), []
    status = dict(l.split("\t", 1)[::-1] for l in sh(["git", "diff", "--name-status", base, "HEAD"], repo).splitlines() if "\t" in l and not l.startswith("R"))
    for line in sh(["git", "diff", "--numstat", base, "HEAD"], repo).splitlines():
        add, rem, path = line.split("\t", 2)
        add = int(add) if add.isdigit() else 0
        rem = int(rem) if rem.isdigit() else 0
        if match(path, generated): c = "generated"
        elif match(path, TEST_PATTERNS): c = "tests"
        elif match(path, DOC_PATTERNS): c = "docs"
        elif re.search(r"\.(go|swift|ts|tsx|js|jsx|py|kt|rs|sql|sh)$", path): c = "code"
        else: c = "other"
        cats[c][0] += 1; cats[c][1] += add; cats[c][2] += rem
        top = path.split("/")[0]
        if c == "code": code_dirs.add(top)
        if c == "tests": test_dirs.add(top)
        if c == "code" and status.get(path) == "A" and add > 400: big_new.append((path, add))

    edited_migrations = [p for p, s in status.items() if s == "M" and re.search(r"migrations?/", p)]

    findings, markers = {}, []
    diff = sh(["git", "diff", "-U0", base, "HEAD"], repo)
    cur = None
    for line in diff.splitlines():
        if line.startswith("+++ "):
            cur = line[6:] if line.startswith("+++ b/") else None
            continue
        if not cur or not line.startswith("+") or match(cur, generated):
            continue
        text = line[1:]
        if MARKERS.search(text): markers.append((cur, text.strip()[:100]))
        for rx, label in RISKY:
            if label in ("debug print",) and match(cur, TEST_PATTERNS): continue
            if re.search(rx, text): findings.setdefault(label, []).append((cur, text.strip()[:100]))

    commits = sh(["git", "log", "--format=%h %s", f"{base}..HEAD"], repo).splitlines()

    checks = []
    plat = {"darwin": "DARWIN", "linux": "LINUX"}.get(sys.platform, sys.platform.upper())
    specs = ";".join(v for v in (cfg.get("CHECKS", ""), cfg.get("CHECKS_" + plat, "")) if v)
    if a.run_checks and specs:
        for item in specs.split(";"):
            if "=" not in item: continue
            name, cmd = item.split("=", 1)
            t = time.time()
            r = subprocess.run(cmd, cwd=repo, shell=True, capture_output=True, text=True)
            tail = (r.stdout + r.stderr).strip().splitlines()[-3:]
            state = "pass" if r.returncode == 0 else ("skipped" if r.returncode == 127 else "FAIL")
            checks.append((name.strip(), state, time.time() - t, tail))
        others = [k for k in cfg if k.startswith("CHECKS_") and k != "CHECKS_" + plat]

    out = []
    out.append("## Quality report")
    out.append(f"Base `{base[:9]}` → `HEAD`, {len(commits)} commit(s).\n")
    out.append("| Area | Files | + | − |\n|---|---:|---:|---:|")
    for k, (f, ad, rm) in cats.items():
        if f: out.append(f"| {k} | {f} | {ad} | {rm} |")
    code_add, test_add = cats["code"][1], cats["tests"][1]
    ratio = f"{test_add / code_add:.2f}" if code_add else "n/a"
    out.append(f"\n**Test lines per code line added:** {ratio}")
    untested = sorted(code_dirs - test_dirs)
    flags = []
    if code_add > 50 and test_add == 0: flags.append("Code added with no test changes.")
    if untested and test_add: flags.append("Code changed without test changes in: " + ", ".join(f"`{d}`" for d in untested))
    if edited_migrations: flags.append("Committed migrations edited (should be forward-only): " + ", ".join(f"`{m}`" for m in edited_migrations))
    for p, n in big_new: flags.append(f"Large new file `{p}` ({n} lines): consider splitting.")
    if code_add + cats["code"][2] > 800: flags.append(f"Big change ({code_add + cats['code'][2]} code lines): hard to review in one go.")
    if checks:
        out.append("\n| Check | Result | Time |\n|---|---|---:|")
        for name, state, dt, tail in checks:
            out.append(f"| {name} | {state if state != 'skipped' else 'skipped: tool not installed'} | {dt:.0f}s |")
            if state == "FAIL": flags.append(f"`{name}` failed: " + " / ".join(tail))
        for k in others:
            out.append(f"| {cfg[k].split('=')[0]} … | not run here: needs {k[7:].title()} | |")
    if findings:
        out.append("\n**Patterns added** (look, don't panic: some are fine):")
        for label, items in findings.items():
            ex = "; ".join(f"`{p}`: `{t}`" for p, t in items[:3])
            out.append(f"- {label} × {len(items)}: {ex}")
    if markers:
        out.append(f"\n**New TODO/FIXME:** {len(markers)}")
        for p, t in markers[:5]: out.append(f"- `{p}`: {t}")
    out.append("\n**Flags:** " + ("none" if not flags else ""))
    for f in flags: out.append(f"- {f}")
    print("\n".join(out))


if __name__ == "__main__":
    main()
