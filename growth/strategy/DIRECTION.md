# Riside strategic direction (read this before doing any growth work)

Owner: the weekly strategy review task (Mondays). Worker tasks (daily SEO pages, etc.) read this first and follow it. Workers never edit this file; they may append observations to growth/strategy/worker-notes.md.

Last reviewed: 2026-12-28 (Monday review)

## Where we are
- 15 real signups total (2 this week), 0 paid. Real visitors 22 in 7d (4 the week before, 28 before that), 86 all time, 42 in 30d. Visitors are no longer under 10, so the batch task stays ON. Most real visitors land on "/" (44 of 55 pageviews), few on city pages; referrers are mostly none, plus Bing, DuckDuckGo, Yahoo, ChatGPT, one Craigslist.
- Search Console (Dec 21): 0 clicks, 109 impressions/28d, avg position 37.7, 1.41K indexed, 844 discovered-not-indexed, 13 crawled-not-indexed (no spike). No newer check: the eckartig Chrome has not been connected on any authority run. Workers log "no spike" without data, so treat that as unverified.
- Sitemap 2,681 URLs, 2,066 city dirs. UK is exhausted (London districts skipped). Canada started Dec 28 via scripts/build_ca_towns.py + ca_town_notes.py (TOWN_NOTES gates builds).
- Backlinks earned: 0. The authority builder fired Dec 21 and Dec 24 but was blocked both times (wrong Chrome). It was recreated Dec 28 with cloud-first work (outreach queue in seo/outreach-queue.md) so it produces something with the PC off.

## OWNER DIRECTIVE (updated Dec 20, from Ovoa, supersedes the Dec 18 authority-first pause)
- Dec 20: after the Dec 6-14 signup run (about 6 people, mostly from new city/state/guide pages found via Bing/Yahoo/ChatGPT plus one Craigslist post), Ovoa said "scale what's working" and "ok go" to turning the daily page batches back on.
- Pace: daily page batches RESUME at ~30 unique pages/day, up to ~50/day only if a weekly Search Console check in seo/weekly-log.md shows no crawled-not-indexed spike. Every page needs real local data or genuinely unique content, reviewed twice. Pause immediately if indexing drops.
- Keep the authority work running alongside (Mon/Thu "SEO authority builder"): free legitimate backlinks, improve pages with impressions, Search Console check.
- Also push listings with their own ?src tags (Craigslist weekly in a few cities, Eventbrite, Patch, AllEvents) and Bing sitemap submission. IndexNow is blocked in the container, skip silently.
- NEVER Google Business Profile, Bing Places, Apple Maps or Yelp (lead-gen ban). No paid links, swaps or comment spam.
- Markets: ONLY US, Canada, UK, Ireland, Australia, New Zealand.
- Never change URLs of existing pages. Keep signup.js on every page. Workers merge their own PRs.

## Priorities (in order)
1. First paid member: every signup is a real person. Reply personally from support@riside.com and make sure the next class runs even with 1 attendee (nobody joined the Dec 15/17 classes).
2. Backlinks and citations (cloud outreach queue first, browser sends when eckartig Chrome is up).
3. Keep ~30 unique pages/day with per-town NOTES (CA next, then IE/AU/NZ gaps, then US with real notes). No name-swapped pages.
4. Lift existing pages with impressions (home, /ai-classes/san-jose-ca/).
5. Listings with ?src tags; social only what is automated.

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

## Guardrails
- Never risk a Google penalty. $0 spend. Never post as the user personally. Additive PRs only.

## Open questions for next review
- Did seo/outreach-queue.md fill and did any backlink land (seo/backlinks-log.md)?
- Is Search Console reachable? If still no check by Jan 4, hold at 30/day and do not raise.
- Any paid signup or class attendee? If not by Jan 4, ask the owner one sentence about running a class for a single attendee.
- Pause the batch task if real visitors fall under 10/week again or indexing drops.
