#!/usr/bin/env python3
"""The betterbuilds gate: what must be true before work on a branch is pushed.

Usage:
  gate.py run     check this branch, write .betterbuilds/gate/<branch>/PR-QUALITY.md, mark HEAD as passed or list what's missing
  gate.py status  exit 0 if HEAD passed (used by the push hook), 1 otherwise

Artifacts the agent writes into .betterbuilds/gate/<branch>/ (git-ignored):
  review.md       output of the quality-reviewer agent (must contain "Grade: A" or "Grade: B")
  soul.md         output of the soul-keeper agent
  walkthrough.md  walkthrough report (required when API or UI files changed)
  states.md       one line per touched screen: which states doc covers it, or why none is needed (UI changes)
  correction.md   required when the branch is a correction (correction-pending.md from the prompt hook, or a
                  `Corrects:` commit trailer): the quote, the misread, the soul amendment; SOUL.md or MISREADS.md
                  must change too. First line 'Not a correction: <why>' dismisses a false alarm.
Config: .betterbuilds/quality.env (CHECKS, GENERATED, UI_GLOBS, API_GLOBS).
"""
import fnmatch, os, re, subprocess, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))
REPORT = os.path.join(HERE, "..", "skills", "quality-report", "scripts", "quality_report.py")
CODE_RX = re.compile(r"\.(go|swift|ts|tsx|js|jsx|py|kt|rs|sql|sh|yaml|yml)$")


def git(*a):
    return subprocess.run(["git", *a], capture_output=True, text=True).stdout.strip()


def env(root):
    cfg = {}
    p = os.path.join(root, ".betterbuilds", "quality.env")
    if os.path.exists(p):
        for line in open(p):
            line = line.strip()
            if line and not line.startswith("#") and "=" in line:
                k, v = line.split("=", 1)
                cfg[k.strip()] = v.strip().strip('"')
    return cfg


def globs(cfg, key):
    return [g for g in cfg.get(key, "").split(",") if g]


def hit(path, gl):
    return any(fnmatch.fnmatch(path, g) for g in gl)


def base_refs(cfg):
    """The branch work merges into, most specific first: BB_BASE in the
    environment, then BASE in quality.env, then the usual defaults."""
    named = [r for r in (os.environ.get("BB_BASE", ""), cfg.get("BASE", "")) if r]
    return named + ["origin/main", "origin/master", "main", "master"]


def base_ref(cfg):
    for ref in base_refs(cfg):
        b = git("merge-base", ref, "HEAD")
        if b:
            return b
    return ""


def gate_dir(root):
    branch = git("branch", "--show-current") or "detached"
    d = os.path.join(root, ".betterbuilds", "gate", branch.replace("/", "__"))
    os.makedirs(d, exist_ok=True)
    return d


def changed(base):
    files = set(git("diff", "--name-only", base, "HEAD").splitlines())
    files |= set(git("diff", "--name-only").splitlines()) | set(git("diff", "--name-only", "--cached").splitlines())
    return sorted(f for f in files if f)


def needs_gate(files, cfg):
    gen = globs(cfg, "GENERATED")
    return [f for f in files if CODE_RX.search(f) and not hit(f, gen) and not f.startswith(".betterbuilds/")]


def status(root):
    d = gate_dir(root)
    p = os.path.join(d, "PASSED")
    return os.path.exists(p) and open(p).read().strip() == git("rev-parse", "HEAD")


def correction_check(d, base, files, missing, notes):
    pending = os.path.exists(os.path.join(d, "correction-pending.md"))
    trailer = bool(base) and bool(re.search(r"^Corrects:", git("log", "--format=%B", f"{base}..HEAD"), re.M))
    cpath = os.path.join(d, "correction.md")
    if not (pending or trailer or os.path.exists(cpath)):
        return
    text = open(cpath).read() if os.path.exists(cpath) else ""
    if re.match(r"\s*Not a correction:", text):
        notes.append("Marked as a possible correction; dismissed: " + text.strip().splitlines()[0])
        return
    soul = [f for f in files if f in ("docs/product/SOUL.md", "docs/product/MISREADS.md")]
    why = "a `Corrects:` commit trailer" if trailer else ("the person's message" if pending else "correction.md")
    if not soul:
        missing.append(f"Correction (from {why}): fixing the instance isn't enough. Use the correction skill: amend docs/product/SOUL.md (Does NOT require / Layers with / a principle) and add an entry to docs/product/MISREADS.md in this branch.")
    if not text.strip():
        missing.append(f"Correction: write {cpath} with the person's words, the misread, the soul amendment and the MISREADS entry (or first line 'Not a correction: <why>').")


def run(root):
    cfg = env(root)
    base = base_ref(cfg)
    files = changed(base) if base else []
    code = needs_gate(files, cfg)
    d = gate_dir(root)
    missing, notes = [], []
    if git("status", "--porcelain", "--untracked-files=no"):
        missing.append("Commit your changes first; the gate checks committed work.")
    correction_check(d, base, files, missing, notes)
    if not code:
        notes.append("No hand-written code changed: only docs/config/generated files. Gate passes.")
    else:
        ui = [f for f in code if hit(f, globs(cfg, "UI_GLOBS"))]
        api = [f for f in code if hit(f, globs(cfg, "API_GLOBS"))]
        rv = os.path.join(d, "review.md")
        if not os.path.exists(rv):
            missing.append(f"Independent review: run the quality-reviewer agent on `git diff {base[:9]}..HEAD` and save its answer to {rv}")
        elif not re.search(r"Grade\W+[AB]\b", open(rv).read()):
            missing.append(f"The review grade is not A or B ({rv}). Fix the must-fix items, re-run the reviewer, save the new answer.")
        else:
            m = re.search(r"Reviewed-at:\s*([0-9a-f]{7,40})", open(rv).read())
            if not m:
                missing.append(f"Add a first line 'Reviewed-at: <sha>' to {rv} with the commit the reviewer saw.")
            else:
                stat = git("diff", "--numstat", m.group(1), "HEAD")
                drift = sum(int(a) + int(b) for a, b, f in (l.split("\t", 2) for l in stat.splitlines())
                            if a.isdigit() and b.isdigit() and f in code and not re.search(r"(_test\.go|Tests?/|\.test\.|\.spec\.)", f))
                if drift > 40:
                    missing.append(f"{drift} lines of code changed since the review at {m.group(1)[:9]}: re-run the reviewer on the new diff.")
                elif drift:
                    notes.append(f"{drift} lines of code changed after the review at {m.group(1)[:9]} (under the 40-line re-review threshold).")
        if not os.path.exists(os.path.join(d, "soul.md")):
            missing.append(f"Soul check: run the soul-keeper agent on the diff and save its answer to {d}/soul.md (it may say 'No intents touched').")
        if (ui or api) and not os.path.exists(os.path.join(d, "walkthrough.md")):
            what = "the API pass (fresh user, real server)" + (" and the UI pass on a Mac if one is reachable" if ui else "")
            missing.append(f"Walkthrough: run the walkthrough skill ({what}) for the new and returning personas; save the report to {d}/walkthrough.md")
        if ui:
            states_changed = [f for f in files if f.startswith("docs/product/states/")]
            if not states_changed and not os.path.exists(os.path.join(d, "states.md")):
                missing.append(f"States: UI files changed ({', '.join(ui[:4])}) but no docs/product/states/*.md did. Update the matrix and fixtures, or write {d}/states.md saying per screen why no state changes.")
    checks_out = ""
    if code and cfg.get("CHECKS"):
        r = subprocess.run([sys.executable, REPORT, "--base", base, "--run-checks"], capture_output=True, text=True)
        checks_out = r.stdout
        if "| FAIL |" in checks_out:
            missing.append("A local check failed; see the Checks table in the quality report below.")
    elif code:
        r = subprocess.run([sys.executable, REPORT, "--base", base], capture_output=True, text=True)
        checks_out = r.stdout + "\n_No CHECKS configured in .betterbuilds/quality.env, so nothing was run._"

    out = [f"## Quality\n_Gate run {time.strftime('%Y-%m-%d %H:%M')} on `{git('rev-parse', '--short', 'HEAD')}`: " + ("**passed**_" if not missing else "**not passed**_")]
    for name, title in (("review.md", "Review"), ("soul.md", "Soul check"), ("walkthrough.md", "Walkthrough"), ("states.md", "States"), ("correction.md", "Correction")):
        p = os.path.join(d, name)
        if os.path.exists(p):
            text = open(p).read().strip()
            out.append(f"\n<details><summary>{title}</summary>\n\n{text}\n\n</details>" if len(text) > 600 else f"\n**{title}**\n\n{text}")
    if checks_out:
        out.append("\n" + checks_out.replace("## Quality report", "**Facts**"))
    out += [f"\n{n}" for n in notes]
    open(os.path.join(d, "PR-QUALITY.md"), "w").write("\n".join(out) + "\n")

    if missing:
        print("GATE NOT PASSED. Do these, then run the gate again:")
        for i, m in enumerate(missing, 1):
            print(f"  {i}. {m}")
        return 1
    open(os.path.join(d, "PASSED"), "w").write(git("rev-parse", "HEAD") + "\n")
    print(f"GATE PASSED for {git('rev-parse', '--short', 'HEAD')}. Paste {d}/PR-QUALITY.md into the PR body under ## Quality.")
    return 0


if __name__ == "__main__":
    root = git("rev-parse", "--show-toplevel")
    if not root:
        sys.exit("not in a git repository")
    os.chdir(root)
    cmd = sys.argv[1] if len(sys.argv) > 1 else "run"
    sys.exit((0 if status(root) else 1) if cmd == "status" else run(root))
