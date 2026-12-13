# Riside strategic direction (read this before doing any growth work)

Owner: the weekly strategy review task (Mondays). Worker tasks (daily SEO pages, etc.) read this first and follow it. Workers never edit this file; they may append observations to growth/strategy/worker-notes.md.

Last reviewed: 2026-12-13 (OWNER OVERRIDE applied, see below)

## Where we are
- Google SEO (city pages /ai-classes/<city> and /guides/*) drives nearly all signups. 11 real signups total, 7 in the last week, 0 paid. Social sends almost no visitors.
- ~430 guide pages and ~1,400 city pages exist.

## OWNER DIRECTIVE (Dec 13, from Ovoa, overrides older guidance; keep it in every review)
- Method: HIGH VOLUME AND HIGH QUALITY together. Claude labor is cheap, Google trust is not, so make thousands more pages but put heavy effort into each one (real local or topical detail, no name-swapped templates, review passes). Quality bar is not lowered to gain volume, volume is not lowered to gain quality.
- Pace: about 50 new pages a day (two runs of ~25). Raise to ~100/day if Search Console/indexing holds, halve if it drops or pages show crawled-not-indexed spikes.
- Markets: ONLY US, Canada, UK, Ireland, Australia, New Zealand. Towns down to ~30k people are fine. Never India, Philippines, South Africa, Singapore.
- Page sources: (A) city batches (CA done: 154; next UK+IE, AU+NZ, US 30k to 50k) via scripts/build_intl_cities.py; (B) creative families: specific "Is this a scam?" pages, "how to <task> with AI", "AI for <profession>", "AI class for <audience>", AI for life events, glossary, comparisons.
- Never change URLs or titles of existing ranking pages. Additive links only. Keep signup.js on every page.
- Owner standing rule: workers merge their own PRs, never ask the owner to merge.
- Strategy reviews must KEEP this method and tune volume/topics from data, not revert to 3 to 4 pages a day.

## Priorities (in order)
1. Scale excellent pages (see directive). Never thin, duplicate or name-swapped content.
2. Conversion: signups to paid. Keep signup.js form intact.
3. More of what already works: pages matching "ai classes near me" and local intent, scam-check and how-to questions.
4. Social: low priority, maintain only what is already automated.

## Guidance for the SEO workers
- Run trig "Riside SEO growth engine (twice daily)". Old 3-4 guides/day task is retired.
- Always add internal links to and from 3+ related pages, and link new pages from nearby city pages additively.

## Global rules (all scheduled tasks)
- Merge your own PRs once checks pass; never ask the owner to merge.
- Browser: ONLY the eckartig Chrome (claude-in-chrome Browser 1, deviceId 1226a35e-5abd-4ee3-855b-7b7f654df520; verify myaccount.google.com shows eckartig0@gmail.com). Never Thomas's Chrome, never the edgeform Chrome.
- Never post as the owner personally (no personal LinkedIn/X/Quora). Riside-branded accounts only.
- $0 spend. If a card or login is needed, skip, mark BLOCKED, message the owner once in ONE sentence (no em dashes).
- Prefer cloud-only. If the PC is off, skip PC steps silently.
- YouTube recovery: max 1 upload/day, no Studio scraping, skip any day a google.com/sorry check appears.
- Never skip tests, never rewrite history, never bulk-regenerate existing pages.
- Workers append one dated line to growth/strategy/worker-notes.md.

## Guardrails
- Never risk a Google penalty. $0 spend. Never post as the user personally. Additive PRs only.

## Open questions for next review
- Is Search Console data reachable? If not, rely on signups by src and riside.json.
- Do indexed pages grow? Are signups still coming from /ai-classes and /guides?
