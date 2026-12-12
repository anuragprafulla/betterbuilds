#!/usr/bin/env python3
"""UserPromptSubmit hook: when the person's message reads like a correction of meaning, remind the agent to run
the correction skill and mark the branch so the gate asks for the soul amendment. Never blocks; exits 0."""
import json, os, re, subprocess, sys

RX = re.compile(r"(not what i (meant|asked|wanted)|that'?s not the (point|idea|intent)|i didn'?t (mean|ask|want)"
                r"|(should|must) (be able to|still (be able|allow|let))|why (can'?t|won'?t) (i|it)|too (strict|rigid|hard)"
                r"|over[- ]?(enforc|literal|strict)|you (misread|misunderstood|took it too)|wrong (reading|interpretation)"
                r"|shouldn'?t (block|refuse|stop|prevent|forbid)|it'?s (a|just a) (preference|guideline|nudge))", re.I)

def main():
    try:
        data = json.load(sys.stdin)
    except Exception:
        return
    prompt = data.get("prompt") or ""
    if not RX.search(prompt):
        return
    cwd = data.get("cwd") or os.getcwd()
    def git(*a):
        return subprocess.run(["git", "-C", cwd, *a], capture_output=True, text=True).stdout.strip()
    root = git("rev-parse", "--show-toplevel")
    if root and os.path.exists(os.path.join(root, ".betterbuilds", "quality.env")):
        branch = (git("branch", "--show-current") or "detached").replace("/", "__")
        d = os.path.join(root, ".betterbuilds", "gate", branch)
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, "correction-pending.md"), "a") as f:
            f.write("> " + prompt.strip().replace("\n", "\n> ") + "\n\n")
    print("betterbuilds: this message may correct how an intent was read. If it does, use the `correction` skill: "
          "fix the instance AND, in the same PR, amend docs/product/SOUL.md and add an entry to docs/product/MISREADS.md. "
          "If it doesn't, write 'Not a correction: <why>' as the first line of .betterbuilds/gate/<branch>/correction.md.")

main()
