# Explorer experiments log

Owner: explorer agents (weekly cloud task). The Monday strategy review reads this file.
Rules: $0 spend, no posting as the user personally, never Thomas's or the edgeform Chrome, never risk Google, tag every link with ?src=<channel>. Only ask the user for logins.

## Channel queue (explorer runs Wednesdays, one per week, in order; listing upkeep runs Mon/Thu)
Each row: idea, how it brings traffic or sales, success signal.
1. Free event listings (Eventbrite, Meetup, AllEvents, Patch, Nextdoor, Craigslist): people searching "free AI class near me/online" find a dated event, click ?src=<site>, RSVP. Signal: 3+ signups/month from src.
2. Library and community-center virtual event calendars (form submissions, no account): trusted local sources with older, class-minded audiences. Signal: visits from ?src=libcal.
3. Local newsletters and Patch/community blogs: pitch a one-paragraph "free AI class for beginners" item with the city page link. Signal: referral visits plus city-page signups.
4. Partner a free "AI scam check" session with a senior center, church, or neighborhood group (they host the Zoom invite to their members). Signal: group signups with ?src=partner-<name>.
5. Reddit/Quora style helpful answers: value-first, link only where rules allow, never as Thomas. Signal: any src=reddit visits; stop if removed.
6. Free printable "AI cheat sheet" PDF lead magnet on riside.com, listed on resource directories and teacher/small-biz sites, email capture to class invite. Signal: downloads then signups.
7. Gift/referral loop: email existing signups "bring a friend free" with ?src=referral. Signal: referred signups.
8. Facebook Events for the Page and groups (TIGH Chrome): event pages get shared and surface in local searches. Signal: src=fbevent.
9. Teacher and small-business angle: free 30 min "AI for your classroom/shop" session offered to local chambers and school PTAs. Signal: src=chamber/pta signups.
10. Google Business Profile style local listings and free directories (needs verification; check cost first, $0 only).

## Log
| Date | Channel | What we did | Link used | Result (visits/signups) | Verdict |
|---|---|---|---|---|---|
| 2026-12-13 | Eventbrite | Checked Browser 1: logged out (accounts.eventbrite.com) | n/a | n/a | Waiting on login |
| 2026-12-13 | Meetup | Checked Browser 1: logged out | n/a | n/a | Waiting on login |
| 2026-12-16 | Lead magnet (#6) | Browser run BLOCKED: only Thomas's Chrome is connected (Google account thomaslancheros06), so no listings submitted and nothing done in it. Cloud-only instead: found /ai-cheat-sheet/ (printable, src=cheatsheet links) existed but was not in the sitemap; added it. | https://riside.com/ai-cheat-sheet/ | Eventbrite event live since Dec 13, no src=eventbrite data yet; 13 signups total, 0 paid | Pending; next run needs eckartig Chrome (Browser 1 deviceId 1226a35e) for libcal/Patch/AllEvents |
| 2026-12-23 | AllEvents (#1) + checklist asset (#14) | Browser 1 verified as eckartig0. AllEvents create-event redirects to Sign in, so BLOCKED (login needed; Patch same pattern, not tried). Cloud-only instead: built /scam-check/ (8-question client-side checklist, nothing stored, printable, in sitemap) as a linkable asset for library/senior-center resource pages and the authority builder. | https://riside.com/?src=scamcheck#reserve | New today, no data yet; 13 signups total, 0 paid | Pending: check src=scamcheck and backlinks in 1-2 weeks |
| 2026-12-30 | Free event/city calendars (#1/#2/#12) + homepage city link (#16) | Browser 1 verified eckartig0. Checked St. Louis city calendar: virtual events allowed but rules require non-commercial, so skipped (not eligible, would be spam). Found library/city calendars mostly need local presence or an account. Cloud-only instead: added a static "Classes near you" line on the home page that picks a nearest city page from the browser time zone (no tracking), tagged ?src=homecity. | https://riside.com/ai-classes/<city>/?src=homecity | New today, no data. Earlier src check: 15 signups, 0 paid, 17 real visitors/7d (riside.json); no src=eventbrite/scamcheck data visible yet | Pending: check src=homecity clicks Jan 6 |
| 2026-12-31 | Eventbrite | Browser 1 verified eckartig0. Event 2006639630151 is live ("Multiple dates", free tickets, organizer Riside Learning), dates run through early Feb 2027 so no renewal needed yet. | https://riside.com/?src=eventbrite | No src=eventbrite signups per DIRECTION.md | Keep as cheap upkeep; renew dates late Jan |
| 2026-12-31 | Craigslist, AllEvents, Nextdoor, Meetup, Patch | Not posted: DIRECTION.md says Eventbrite renewal and Craigslist only until Jan 14, AllEvents/Patch need logins, and no repost-limit window is open yet to add a non-duplicate post. | n/a | n/a | Skipped on purpose, judge src data Jan 14 |

## Ready-to-paste Eventbrite listing
- Title: Free Live AI Class for Beginners (Zoom, small group)
- Type: online, free, recurring Tue/Thu 7:00 pm ET and Sat 10:00 am ET, 12 seats
- Description: Learn to use AI for real tasks (email, research, planning) in a friendly small group on Zoom. First class free, no experience needed. Reserve a seat, then confirm at the link.
- Link: https://riside.com/?src=eventbrite

## Added by Dec 14 review (explorer queue, $0)
11. "Free AI scam check" one-pager for local news and Patch tip lines: pitch each outlet one real scam from our guides (e.g. USPS toll text) with a link to the matching guide, ?src=press. Signal: referral visits or a link.
12. Reply-with-value on public local-government and library Facebook event posts is out (comments policy), so instead submit the Sat 10am class to library virtual-event calendars (LibCal forms need no login) tagged ?src=libcal, one city per run, starting with the cities that already have a page.

## Added by Dec 21 review ($0)
13. Holiday scam-alert guides: Dec package, gift card, charity and "grandchild in trouble" scams get seasonal search spikes. Ship 3 sharply useful seasonal guides, share on the Eventbrite/Patch listings with ?src=seasonal. Signal: impressions and any signup with guide src within 2 weeks.
14. "Is this message a scam?" 8-question checklist page (client-side, no data stored) as a linkable asset, then pitch it to library and senior-center resource pages (ties to authority builder). Signal: backlinks logged in seo/backlinks-log.md plus src=scamcheck signups.

## Added by Dec 28 review ($0)
15. Personal first reply: every real signup gets a short human email from support@riside.com within a day with two concrete class times and "reply and I will run it even if you are the only one". Signal: first attended class and first paid member.
16. Most real visitors land on "/" not city pages. Add a small "Classes near you" line on the home page linking to the visitor's nearest city page (static list by US state, no tracking), tag with ?src=homecity. Signal: clicks from home to city pages and signup rate.

## Added by Dec 31 review ($0)
17. January "learn AI in the new year" guide set (3 pages: resolutions, scam-proofing, first 7 days) shared on Eventbrite/Craigslist posts with ?src=newyear. Signal: impressions Jan 14, src=newyear signups.
18. If Zoho stays signed out, send the personal first reply through the existing Resend setup from support@riside.com to each distinct signup. Signal: reply or first attended class.

## Added by Jan 1 review ($0)
19. Kickoff class: pick one named date (Sat Jan 10, 10 am ET), email every distinct signup via Resend/support@riside.com ("I will run it even for one person"), and list it as a separate one-off Eventbrite event titled for beginners who want a fresh start in 2027, tagged ?src=kickoff. Signal: first attended class.
20. Scam-focused listing variant: a second Eventbrite event "Free Live Scam-Proofing Class" (Sat slot), since scam guides and /scam-check/ are our most linkable content and ChatGPT sends some traffic. Tag ?src=scamclass. Signal: src signups by Jan 14.
