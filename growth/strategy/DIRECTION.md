# Riside strategic direction (read this before doing any growth work)

Owner: the weekly strategy review task (Mondays). Worker tasks (daily SEO pages, etc.) read this first and follow it. Workers never edit this file; they may append observations to growth/strategy/worker-notes.md.

Last reviewed: 2027-01-02 (daily review, owner wants one macro review per day)

## Where we are
- 15 signup rows (~9 distinct people), 0 paid. 0 signups Dec 27-Jan 2 (last Dec 26). Real visitors 9 in 7d, 91 all time, 42 in 30d. Roofing traffic and repeat signups inflate counts.
- EVENT HYPOTHESIS (Jan 2): still NOT supported. Signups by source: city/state/guide pages 11, craigslist 1, pinterest 1, direct 1, google app 1, eventbrite/allevents/meetup/nextdoor/patch 0. Dec 6-14 jump began before Eventbrite (Dec 13). Eventbrite live, dates to early Feb. Judge again Jan 14.
- Search Console (Dec 29): 2 clicks, 101 impressions, position 30.3, 1,050 discovered-not-indexed (flat), 13 crawled-not-indexed. Backlinks 0; 10 outreach pitches queued (Zoho signed out).
- Page supply: UK/CA/AU/IE/NZ towns exhausted, ~650 guides shipped, US towns need hand-written notes. Bottleneck is conversion: nobody has attended a class.
- GAP found Jan 2: experiments 15, 18, 19, 20 (personal emails, kickoff class, scam class listing) had NO owner task, so none ran.

## OWNER DIRECTIVE (updated Dec 20, from Ovoa, supersedes the Dec 18 authority-first pause)
- Dec 20: after the Dec 6-14 signup run (about 6 people, mostly from new city/state/guide pages found via Bing/Yahoo/ChatGPT plus one Craigslist post), Ovoa said "scale what's working" and "ok go" to turning the daily page batches back on.
- Pace: daily page batches RESUME at ~30 unique pages/day, up to ~50/day only if a weekly Search Console check in seo/weekly-log.md shows no crawled-not-indexed spike. Every page needs real local data or genuinely unique content, reviewed twice. Pause immediately if indexing drops.
- Keep the authority work running alongside (Mon/Thu "SEO authority builder"): free legitimate backlinks, improve pages with impressions, Search Console check.
- Also push listings with their own ?src tags (Craigslist weekly in a few cities, Eventbrite, Patch, AllEvents) and Bing sitemap submission. IndexNow is blocked in the container, skip silently.
- NEVER Google Business Profile, Bing Places, Apple Maps or Yelp (lead-gen ban). No paid links, swaps or comment spam.
- Markets: ONLY US, Canada, UK, Ireland, Australia, New Zealand.
- Never change URLs of existing pages. Keep signup.js on every page. Workers merge their own PRs.

## Priorities (in order)
1. First attended class and first paid member. OWNERS: the Mon/Thu listings upkeep task (browser) creates the Sat Jan 10 kickoff Eventbrite event and the scam-proofing event (exp 19, 20); the daily SEO batch task sends exp 18 personal Resend emails if it can reach Supabase, else skips. Personally email every distinct signup (support@riside.com) with 2 times and "I will run it even for one person". Zoho must be signed in (owner action) or Resend is the fallback.
2. Keep SEO pages at ~30/day but shift to US towns with real notes (30-50k) and fresh guide families, e.g. "AI for the new year" resolutions in Jan. Hold, do not raise, while discovered-not-indexed grows.
3. Backlinks and citations via cloud outreach queue; send when eckartig Chrome and Zoho are up.
4. Lift pages with impressions (home, san-jose-ca). Home is the real landing page.
5. Listings with ?src tags: Eventbrite renewal and Craigslist only; try one separate kickoff event (experiment 19); judge by src signups by Jan 14 before adding sites.

## Quality rules (from review slips)
- Workers grep for stray "Beaumont" JSON-LD on older intl pages and fix additively.
- Read 3 random pages per run and check repeated names, odd grammar, wrong time zone, generic copy-pasted prompts.
- Prefer UK/IE/AU/NZ/CA towns with hand-written NOTES and guide families over name-swapped US pages.

## Guidance for the SEO workers
- Tasks: "Riside SEO page batch (daily)" and "Riside SEO authority builder (weekly)" (Mon/Thu, recreated Dec 28, id trig_018pvU5Qh4BgtrD3W23djRzq).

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
- Any src=eventbrite/craigslist/homecity/newyear signup by Jan 14? Did the kickoff class (exp 19) get anyone? If none, drop listing upkeep to weekly.
- Did Zoho get signed in and pitches go out? Any backlink in seo/backlinks-log.md?
- Any attended class or paid member? Pause the batch if real visitors fall under 10/week or indexing drops.
