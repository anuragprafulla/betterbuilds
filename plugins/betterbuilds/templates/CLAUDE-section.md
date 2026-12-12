## Workflow (betterbuilds)
- Product intent lives in `docs/product/SOUL.md`; it is not a spec. Before building anything that touches an intent, write the intent → mechanism note (see the `soul` skill) and pick the **softest mechanism that satisfies the intent**. Never turn a soft intent into a hard rule without asking.
- Every screen change covers its rows in `docs/product/states/<screen>.md` (empty, first run, heavy, partial, error, XL, dark) with fixtures and snapshots. A design is not done until the first-run state is designed.
- Creative asks (mascot, name, visual direction, copy voice) go through the `diverge` skill: brief, clichés to avoid, several distinct directions, then a pick.
- "Done" means a `walkthrough` ran as a person would (new user and returning user at least), not just tests.
- Don't wait on me. If a choice is reversible, decide, log it in `docs/product/DECISIONS.md` and keep going. If it isn't (production, data loss, money, messages to others, soul changes), reach me with the `reach-me` skill and work on something else meanwhile.
- Every PR body ends with the `quality-report` output.
- When a build is ready for me to try, use `ship-to-phone` and tell me exactly what to try.
