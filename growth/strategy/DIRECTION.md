# Riside strategic direction (read this before doing any growth work)

Owner: the weekly strategy review task (Mondays). Worker tasks (daily SEO pages, etc.) read this first and follow it. Workers never edit this file; they may append observations to growth/strategy/worker-notes.md.

Last reviewed: 2026-12-21 (Monday review)

## Where we are
- Google SEO (city pages /ai-classes/<city>, /guides/*) drives nearly all signups. 13 real signups total (1 this week vs 6 the week before), 0 paid. Real visitors 4 in 7d (28 the week before), 65 all time by the stricter rule. Social sends almost no visitors (YouTube 9.2k views, ~0 visits). Holiday week may explain part of the dip, so watch Dec 28.
- Sitemap 2,469 URLs (was 2,180), 1,855 city dirs. Last week added ~70 UK towns plus guides. US 30-50k pages are name-swapped templates (e.g. fountain-co, el-paso-tx have generic prompts): do not make more of those without per-town notes.
- No Search Console data since Nov 15, and seo/weekly-log.md and seo/backlinks-log.md do not exist yet. The authority builder (Mon/Thu) has never fired since Dec 18, so 0 backlinks earned. Indexing health is unverified: stay at ~30/day, do NOT raise toward 50 until a check is logged.

## OWNER DIRECTIVE (updated Dec 20, from Ovoa, supersedes the Dec 18 authority-first pause)
- Dec 20: after the Dec 6-14 signup run (about 6 people, mostly from new city/state/guide pages found via Bing/Yahoo/ChatGPT plus one Craigslist post), Ovoa said "scale what's working" and "ok go" to turning the daily page batches back on.
- Pace: daily page batches RESUME at ~30 unique pages/day, up to ~50/day only if a weekly Search Console check in seo/weekly-log.md shows no crawled-not-indexed spike. Every page needs real local data or genuinely unique content, reviewed twice. Pause immediately if indexing drops.
- Keep the authority work running alongside (Mon/Thu "SEO authority builder"): free legitimate backlinks, improve pages with impressions, Search Console check.
- Also push listings with their own ?src tags (Craigslist weekly in a few cities, Eventbrite, Patch, AllEvents) and Bing sitemap submission. IndexNow is blocked in the container, skip silently.
- NEVER Google Business Profile, Bing Places, Apple Maps or Yelp (lead-gen ban). No paid links, swaps or comment spam.
- Markets: ONLY US, Canada, UK, Ireland, Australia, New Zealand.
- Never change URLs of existing pages. Keep signup.js on every page. Workers merge their own PRs.

## Priorities (in order)
1. Backlinks and citations from real, relevant sites.
2. Lift near-page-1 existing pages.
3. Conversion (0 paid): keep signup.js on every page; event listings as a second channel.
4. Social: maintain only what is automated.

## Quality rules (from review slips)
- Fixed Dec 21 (PR 80): stray Beaumont TX JSON-LD removed from the CA/IE/AU/NZ hub pages. Nelson/Auckland repeats were fixed earlier.
- Read 3 random pages per run and check repeated names, odd grammar, wrong time zone, generic copy-pasted prompts.
- Prefer UK/IE/AU/NZ/CA towns with hand-written NOTES and guide families over name-swapped US pages.

## Guidance for the SEO workers
- Run task "Riside SEO authority builder (weekly)" (Mon/Thu) and the daily "Riside SEO page batch" task (resumed Dec 20).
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
- Did the authority builder fire (check seo/backlinks-log.md exists)? If not Mon Dec 22 or Thu Dec 25, recreate it as a new task.
- Is Search Console reachable (Sunday PC check)? Without it, judge by signups and riside.json. If visitors stay under 10/week through Dec 28 despite 2,400+ pages, pause the batch task and review.
- Do signups keep coming from /ai-classes and /guides, and do any come from non-US pages?
- Any paid signup yet? If not by Dec 28, run a conversion review of the first-class-to-paid flow.
