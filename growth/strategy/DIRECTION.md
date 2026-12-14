# Riside strategic direction (read this before doing any growth work)

Owner: the weekly strategy review task (Mondays). Worker tasks (daily SEO pages, etc.) read this first and follow it. Workers never edit this file; they may append observations to growth/strategy/worker-notes.md.

Last reviewed: 2026-12-14 (OWNER DIRECTIVE kept)

## Where we are
- Google SEO (city pages /ai-classes/<city>, /guides/*) drives nearly all signups. 12 real signups total (6 this week), 0 paid. Real visitors 28 in 7d, 110 all time. Social sends almost no visitors (YouTube 9.2k views, ~0 visits).
- ~2,180 URLs in sitemap. Since Dec 13: CA 154, UK 50, AU 25, NZ 25 city pages plus ~30 scam-check guides.
- No Search Console data since Nov 15 (PC only). Indexing health is unverified, so keep pace at ~50/day, do NOT raise to 100 until a Sunday check logs indexed pages in seo/weekly-log.md.

## OWNER DIRECTIVE (Dec 13, from Ovoa, overrides older guidance; keep it in every review)
- Method: HIGH VOLUME AND HIGH QUALITY together. Claude labor is cheap, Google trust is not, so make thousands more pages but put heavy effort into each one (real local or topical detail, no name-swapped templates, review passes). Quality bar is not lowered to gain volume, volume is not lowered to gain quality.
- Pace: about 50 new pages a day (two runs of ~25). Raise to ~100/day if Search Console/indexing holds, halve if it drops or pages show crawled-not-indexed spikes.
- Markets: ONLY US, Canada, UK, Ireland, Australia, New Zealand. Towns down to ~30k people are fine. Never India, Philippines, South Africa, Singapore.
- Page sources: (A) city batches (CA done: 154; next UK+IE, AU+NZ, US 30k to 50k) via scripts/build_intl_cities.py; (B) creative families: specific "Is this a scam?" pages, "how to <task> with AI", "AI for <profession>", "AI class for <audience>", AI for life events, glossary, comparisons.
- Never change URLs or titles of existing ranking pages. Additive links only. Keep signup.js on every page.
- Owner standing rule: workers merge their own PRs, never ask the owner to merge.
- Strategy reviews must KEEP this method and tune volume/topics from data, not revert to 3 to 4 pages a day.

## Priorities (in order)
1. Scale excellent pages per the directive. Never thin, duplicate or name-swapped content.
2. Next city batches: Ireland (real towns: Cork, Limerick, Galway, Waterford, Drogheda, Dundalk, Navan, Bray, Ennis, Kilkenny, Sligo), rest of AU (~25), UK with a lower pop threshold, then US 30k to 50k (geonamescache, skip existing slugs).
3. Next page families (about half of each run's 25): how-to-with-AI tasks (eulogy, appeal a bill, Medicare compare, resume at 55, landlord letter), AI for professions, AI for life events, glossary, comparisons. Scam-check guides continue (they match real searches) but cap at ~10 a day.
4. Conversion (0 paid): every new page keeps signup.js; the explorer tests event listings (Eventbrite/Meetup) as a second channel.
5. Social: maintain only what is automated.

## Fix first (quality bug found Dec 14)
- Capital cities that share a name with their region render "Nelson, Nelson", "Auckland, Auckland", "Wellington, Wellington", "Gisborne, Gisborne" in title, H1 and "only place in <region>" text. Fix in scripts/build_nz_cities.py (and check AU/UK/CA scripts for the same): when region == city, drop the region suffix and use "the <region> region". Regenerate ONLY those 4 brand-new NZ pages, nothing else.
- Read 3 random pages per run and check for this kind of repeated-name or odd-grammar slip.

## Guidance for the SEO workers
- Run trig "Riside SEO growth engine v2 (twice daily)" (old one is disabled). Always link new pages to and from 3+ related pages, additively.
- IndexNow is blocked in the container; skip it silently.

## Global rules (all scheduled tasks)
- Merge your own PRs once checks pass; never ask the owner to merge.
- Browser: ONLY the eckartig Chrome (claude-in-chrome Browser 1, deviceId 1226a35e-5abd-4ee3-855b-7b7f654df520; verify myaccount.google.com shows eckartig0@gmail.com). Never Thomas's Chrome, never the edgeform Chrome.
- Never post as the owner personally (no personal LinkedIn/X/Quora). Riside-branded accounts only.
- $0 spend. If a card or login is needed, skip, mark BLOCKED, message the owner once in ONE sentence (no em dashes).
- Prefer cloud-only. If the PC is off, skip PC steps silently.
- YouTube recovery: max 1 upload/day (AM slot only), no backfill, no Studio scraping or YouTube commenting, skip any day a google.com/sorry check appears.
- Never skip tests, never rewrite history, never bulk-regenerate existing pages.
- Workers append one dated line to growth/strategy/worker-notes.md.

## Guardrails
- Never risk a Google penalty. $0 spend. Never post as the user personally. Additive PRs only.

## Open questions for next review
- Is Search Console reachable (Sunday PC check)? Without it, judge by signups and riside.json.
- Do signups keep coming from /ai-classes and /guides, and do any come from non-US pages?
- Any paid signup yet? If not by Dec 28, run a conversion review of the first-class-to-paid flow.
