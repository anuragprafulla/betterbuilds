# <Product>: soul

> The why and the feel of the product. No implementation here: no tables, screens, APIs or rules an engineer
> could code directly. Implementation choices live in `docs/decisions/` and cite the intent they serve.
> Owner: <you>. Agents may propose edits (as a diff with a reason) but never change this file on their own.

## One line
<Who it's for> uses <product> to <outcome>, so that <deeper why>.

## Who it is for
- **Primary person:** <one real person, described by their situation, not demographics>.
- **The moment they reach for it:** <the concrete moment, e.g. "11:20 on a Monday, between calls, unsure what to do next">.
- **Not for:** <who we are knowingly not serving, so agents don't widen scope>.

## Intents
Each intent is an outcome the person feels. It says what must be true, how firm it is, and what it does *not*
require. Mechanisms are examples, never the intent.

### I1. <Name, e.g. "Family time stays family time">
- **The person feels:** <e.g. "When I'm with family I'm present, and the app helps me protect that.">
- **Firmness:** soft | firm | hard. <soft = a preference the app leans toward; firm = the app defends it but the person can override in one tap; hard = never violated, even on request>
- **Must be true:** <observable truths, e.g. "nothing work-related is proposed into it without asking">
- **Does NOT require:** <the over-literal readings to avoid, e.g. "an empty block: a walk, a call with parents or a family errand can sit inside it">
- **Layers with:** <which other things may overlap or nest inside it>
- **Example mechanisms (non-binding):** <2–3 options from softest to hardest>

### I2. ...

## Principles (how it should feel)
- <e.g. "Calm over complete: one clear next thing beats a full dashboard.">
- <e.g. "The person is the author; the app suggests, never decides silently.">

## Taste
- **Feels like:** <3 references from *outside* the category, and what to take from each>
- **Never feels like:** <what to avoid, including "a generic SaaS dashboard">
- **Voice:** <e.g. plain, second person, sentence case, no exclamation marks>

## Non-goals
- <Things a reasonable person might expect that we deliberately won't do, and why.>

## Open tensions
- <Places two intents pull apart. Agents must surface a choice here instead of picking silently.>

## Changelog
- <date>: <what changed in the soul and why> (soul changes are rare; requirements change often, see decisions/)
