# Riside strategic direction (read this before doing any growth work)

Owner: the weekly strategy review task (Mondays). Worker tasks (daily SEO pages, etc.) read this first and follow it. Workers never edit this file; they may append observations to growth/strategy/worker-notes.md.

Last reviewed: 2026-12-18 (owner switched to authority-first)

## Where we are
- Google SEO (city pages /ai-classes/<city>, /guides/*) drives nearly all signups. 12 real signups total (6 this week), 0 paid. Real visitors 28 in 7d, 110 all time. Social sends almost no visitors (YouTube 9.2k views, ~0 visits).
- ~2,180 URLs in sitemap. Since Dec 13: CA 154, UK 50, AU 25, NZ 25 city pages plus ~30 scam-check guides.
- No Search Console data since Nov 15 (PC only). Indexing health is unverified, so keep pace at ~50/day, do NOT raise to 100 until a Sunday check logs indexed pages in seo/weekly-log.md.

## OWNER DIRECTIVE (updated Dec 18, from Ovoa, supersedes the Dec 13 volume directive)
- Method: AUTHORITY OVER VOLUME. avg Google position is ~35 and ~2,200 pages on a low-authority domain risks the scaled-content spam penalty. Stop mass page generation. Earn free, legitimate backlinks and improve pages that already get impressions.
- Pace: NO more daily batches. At most 3 excellent new pages per week. The old twice-daily "SEO growth engine v2" task is deleted.
- Work: (1) backlinks and citations (library, senior-center and adult-ed resource pages, HARO-style quote sites, partner pages, guest posts, genuine free directories), logged in seo/backlinks-log.md; (2) improve pages with impressions, position 8-30 first: depth, additive internal links, meta only where CTR is low near page 1; (3) weekly Search Console check in seo/weekly-log.md.
- NEVER Google Business Profile, Bing Places, Apple Maps or Yelp (lead-gen ban). No paid links, swaps or comment spam.
- Markets: ONLY US, Canada, UK, Ireland, Australia, New Zealand.
- Never change URLs of existing pages. Keep signup.js on every page. Workers merge their own PRs.

## Priorities (in order)
1. Backlinks and citations from real, relevant sites.
2. Lift near-page-1 existing pages.
3. Conversion (0 paid): keep signup.js on every page; event listings as a second channel.
4. Social: maintain only what is automated.

## Fix first (quality bug found Dec 14)
- Capital cities that share a name with their region render "Nelson, Nelson", "Auckland, Auckland", "Wellington, Wellington", "Gisborne, Gisborne" in title, H1 and "only place in <region>" text. Fix in scripts/build_nz_cities.py (and check AU/UK/CA scripts for the same): when region == city, drop the region suffix and use "the <region> region". Regenerate ONLY those 4 brand-new NZ pages, nothing else.
- Read 3 random pages per run and check for this kind of repeated-name or odd-grammar slip.

## Guidance for the SEO workers
- Run task "Riside SEO authority builder (weekly)" (Mon/Thu). The twice-daily engine tasks are deleted.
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
