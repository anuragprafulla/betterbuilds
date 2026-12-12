# Misreads: how agents get this product wrong

> Every time the person corrects how an intent was read, the `correction` skill adds an entry here (and amends
> SOUL.md). The `soul-keeper` agent runs every entry's **Check** against every diff. Newest first. Don't delete
> entries; mark them `retired: <date, why>` if the product changes.

## M1. <the general pattern, one sentence, no feature names>
- **The person said:** "<exact quote>" (<date>, <link>)
- **Intent:** I# <name>
- **Agents read:** <the over-literal reading>
- **Meant:** <what they actually meant>
- **Where it bit:** <file:line or PR>
- **Check:** <what to look for in a diff, concrete enough to grep: e.g. "a new error, 4xx or disabled action when
  something overlaps a protected band">
- **Also found in:** <other places the same reading already lived, and the issue or PR that fixes each>
