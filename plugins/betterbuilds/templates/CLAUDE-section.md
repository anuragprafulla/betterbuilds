## Workflow (betterbuilds)
Definition of done for any change (a PR isn't ready until all of it is true):
1. **Gate passed**: `python3 <betterbuilds plugin>/scripts/gate.py run` says PASSED, and its `PR-QUALITY.md` is in the PR under `## Quality`. It asks for an independent review (quality-reviewer agent), a soul check (soul-keeper agent), a walkthrough when API or UI changed (API pass always; UI pass on a Mac), a states note when UI changed, and the local checks in `.betterbuilds/quality.env`. Where the plugin's hook runs, `git push` is refused until it passes.
2. **Intent before mechanism**: product intent lives in `docs/product/SOUL.md`, not in specs. Before building anything that touches an intent, write the intent → mechanism note and pick the softest mechanism that satisfies it. Never make a soft intent a hard rule without asking.
3. **Every state**: screens cover their rows in `docs/product/states/<screen>.md` (first run, empty, heavy, partial, error, XL, dark) with fixtures and snapshots.
4. **Corrections teach**: when I correct how an intent was read (in chat, a review comment, an issue, or feedback from my phone), use the `correction` skill. The same PR fixes the instance, amends `docs/product/SOUL.md`, and adds an entry to `docs/product/MISREADS.md`, which the soul-keeper checks on every later change. A fix without the amendment isn't done (the gate checks when the branch has a `Corrects:` trailer).
5. **PR body** has `## Try on phone` (2–4 numbered things to try and what to see) and `## Not done` (what couldn't be verified here).

Working without me:
- Reversible choice: decide, log it in `docs/product/DECISIONS.md`, keep going. Irreversible or soul-level (production, data loss, money, messages to others, an intent's firmness): ask with your default (reach-me), then work on something else.
- Big work: one issue per slice, one branch and PR per issue (orchestrate). Creative asks go through `diverge`.
- Merged work reaches my phone through shipd on the Mac; the `## Try on phone` section is what I'm told to try.
