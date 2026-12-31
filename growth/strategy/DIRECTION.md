# Riside strategic direction (read this before doing any growth work)

Owner: the weekly strategy review task (Mondays). Worker tasks (daily SEO pages, etc.) read this first and follow it. Workers never edit this file; they may append observations to growth/strategy/worker-notes.md.

Last reviewed: 2026-12-31 (daily review, owner wants one macro review per day)

## Where we are
- 15 signup rows but only ~9 distinct people (one person signed up 3x, another 2x). 1 signup in 7d, 0 paid. Real visitors 14 in 7d (22 prior), 89 all time. Most land on "/" and come from direct/ChatGPT/Bing/DDG.
- EVENT HYPOTHESIS (Dec 31): NOT supported yet. The Dec 6-14 jump (7 rows) started a week BEFORE Eventbrite went live Dec 13 and came from state/city/guide pages (Syracuse, Alabama, Washington, Scottsdale) plus 1 Craigslist. Zero signups tagged src=eventbrite/allevents/meetup/nextdoor/patch. Eventbrite could not be fetched from the cloud, so liveness is unverified. Keep listings as cheap upkeep, do not scale them yet.
- Search Console (Dec 28): 2 clicks, 102 impressions, position 29.1, 1,050 discovered-not-indexed (up from 844), 13 crawled-not-indexed. Backlinks 0; 5 outreach pitches QUEUED because Zoho is signed out.
- City sources: UK, CA, AU, IE, NZ standalone towns are nearly exhausted; guides ~595 (saturating). US towns need hand-written notes.

## OWNER DIRECTIVE (updated Dec 20, from Ovoa, supersedes the Dec 18 authority-first pause)
- Dec 20: after the Dec 6-14 signup run (about 6 people, mostly from new city/state/guide pages found via Bing/Yahoo/ChatGPT plus one Craigslist post), Ovoa said "scale what's working" and "ok go" to turning the daily page batches back on.
- Pace: daily page batches RESUME at ~30 unique pages/day, up to ~50/day only if a weekly Search Console check in seo/weekly-log.md shows no crawled-not-indexed spike. Every page needs real local data or genuinely unique content, reviewed twice. Pause immediately if indexing drops.
- Keep the authority work running alongside (Mon/Thu "SEO authority builder"): free legitimate backlinks, improve pages with impressions, Search Console check.
- Also push listings with their own ?src tags (Craigslist weekly in a few cities, Eventbrite, Patch, AllEvents) and Bing sitemap submission. IndexNow is blocked in the container, skip silently.
- NEVER Google Business Profile, Bing Places, Apple Maps or Yelp (lead-gen ban). No paid links, swaps or comment spam.
- Markets: ONLY US, Canada, UK, Ireland, Australia, New Zealand.
- Never change URLs of existing pages. Keep signup.js on every page. Workers merge their own PRs.

## Priorities (in order)
1. First attended class and first paid member: personally email every distinct signup (support@riside.com) with 2 times and "I will run it even for one person". Zoho must be signed in (owner action) or Resend is the fallback.
2. Keep SEO pages at ~30/day but shift to US towns with real notes (30-50k) and fresh guide families, e.g. "AI for the new year" resolutions in Jan. Hold, do not raise, while discovered-not-indexed grows.
3. Backlinks and citations via cloud outreach queue; send when eckartig Chrome and Zoho are up.
4. Lift pages with impressions (home, san-jose-ca). Home is the real landing page.
5. Listings with ?src tags: Eventbrite renewal and Craigslist only; judge by src signups by Jan 14 before adding sites.

## Quality rules (from review slips)
- Dec 21 (PR 80) removed stray Beaumont TX JSON-LD from hubs; Dec 20 note says ~300 older intl pages may still carry it: workers grep for "Beaumont" and fix additively.
- Read 3 random pages per run and check repeated names, odd grammar, wrong time zone, generic copy-pasted prompts.
- Prefer UK/IE/AU/NZ/CA towns with hand-written NOTES and guide families over name-swapped US pages.

## Guidance for the SEO workers
- Tasks: "Riside SEO page batch (daily)" and "Riside SEO authority builder (weekly)" (Mon/Thu, recreated Dec 28, id trig_018pvU5Qh4BgtrD3W23djRzq).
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

## Open questions for next review
- Any src=eventbrite/craigslist/homecity signup by Jan 14? If none, drop listing upkeep to weekly.
- Did Zoho get signed in and pitches go out? Any backlink in seo/backlinks-log.md?
- Any attended class or paid member? Pause the batch if real visitors fall under 10/week or indexing drops.
