---
name: "spy"
description: "Pull every active ad your competitors are running from the Meta Ad Library, diff against last week to surface only what's new, classify the hooks, offers and angles, and output a structured intelligence report. If your Meta account is connected it reads the Ad Library directly. Use when you want to track what creative competitors are testing and scaling."
---


name: spy
description: Pull every active ad your competitors are running from the Meta Ad Library, diff against last week to surface only what's new, classify the hooks, offers and angles, and output a structured intelligence report. If your Meta account is connected it reads the Ad Library directly. Use when you want to track what creative competitors are testing and scaling.
---

# Competitor Ad Intelligence Scraper

## What it does
Watches your competitors' Meta ads for you. It pulls every ad they're currently running from the public Meta Ad Library, compares it to last week's pull so you only see what's **new**, works out what each new ad is doing (the hook, the offer, the angle, how long it's been running), spots patterns 2+ competitors share, and hands you a clean intelligence report. Run it weekly and you see exactly what the competition is testing and what they're scaling, without scrolling the Ad Library by hand.

## What you give it
Answer in plain words, and it'll ask for any you skip:
- The competitors to watch, as **Meta page IDs or Ad Library URLs** (one or many). A friendly name (e.g. "Billo") works only if it is already saved in the competitor registry; the Meta tools cannot turn a bare name into a page ID, so for anything new, paste its page ID or its Ad Library URL (the skill reads the `view_all_page_id=` number from the URL)
- The market: which country's ads to read (default: US)
- How you want it back: a readable report (default) or raw JSON
- Whether to save this pull as next week's baseline (so the diff works going forward)

## What you need first
- A list of competitors to watch, given as page IDs or Ad Library URLs. That's the minimum.
- A competitor registry at `.claude/skills/spy/competitors.json` mapping friendly names to page IDs, so you can say "Billo" on later runs instead of re-pasting the ID. The skill creates and updates it for you.
- A connected Meta account is recommended, since it lets the skill read the Ad Library directly. No connection? It falls back to the public Graph API using an access token in `$META_ACCESS_TOKEN`.
- A previous baseline (`./reports/spy-last.json`) for the week-over-week diff. On the first run there's no baseline yet, so it just reports everything as new and offers to save the baseline.

## How it works
**Before anything else (required): ask every question under "What you give it" and WAIT for the answers.** Never start a pull with partial inputs. Confirm the competitors, the market, how the user wants it back, and whether to save the baseline first. If the user only named competitors, ask the rest and stop until they reply. Only the explicit competitor list lets you skip a question (the others have defaults, but you still confirm them before running).

1. **Resolve the competitors to page IDs (no guessing).** The Meta tools filter the Ad Library by numeric `page_ids` only. There is no reliable name-to-ID lookup, and `search_terms` is a keyword match across all advertisers (searching "Billo" returns any ad mentioning "billo", not the Billo page), so it is never used to identify a competitor. Resolve each input in this order:
   - **A page ID** (all digits): use as-is.
   - **An Ad Library URL**: extract the `view_all_page_id=<digits>` value from it.
   - **A friendly name**: look it up in `.claude/skills/spy/competitors.json`. If found, use its saved `page_id`.
   - **A name not in the registry**: stop and ask the user for that competitor's page ID or Ad Library URL (tell them: open facebook.com/ads/library, search the brand, click the page, copy the `view_all_page_id` number from the URL). Never guess an ID, and never fall back to `search_terms` to identify the page.
   - **Confirm before the full pull**: for each resolved page, pull one ad and echo the page name back to the user to confirm it is the right company. Once confirmed, offer to save any new name-to-ID pairs to the registry so future runs accept the friendly name.
2. **Pull active ads:** for each competitor, read all their currently-active ads from the Meta Ad Library (page name, hook/body, link title + caption, CTA, start/stop dates, the ad snapshot link). Read every page of results, not just the first.
   - *Meta connected:* uses the Ad Library search through the Meta MCP.
   - *No MCP:* falls back to the public `ads_archive` Graph API endpoint, paginating the `next` cursor. On HTTP 429, wait 60s and retry (up to 3×).
3. **Diff against last week:** load `./reports/spy-last.json`, keep only ad IDs that weren't there before, and note which ads have **stopped** running.
4. **Classify each new ad:**
   - **Hook:** the opening line or headline
   - **CTA:** the button text
   - **Offer type:** Discount / Free shipping / Free trial / Social proof / Problem-solution / Product demo / Testimonial / Urgency / Other
   - **Creative angle:** Problem-aware / Solution-aware / Product-aware / Brand awareness / Retargeting
   - **Run length:** New (0–7d) / Testing (8–30d) / Winner (30d+)
5. **Spot the trends:** count offer types across all competitors; flag any used by 2+ as a **Market Trend**.
6. **Write the report:** save `./reports/spy-{YYYY-MM-DD}.md` (and `.json` if JSON was requested).
7. **Save baseline:** if asked, overwrite `./reports/spy-last.json` with the full current pull so next week's diff is accurate.

## What you get back
A dated markdown report with:
- **Summary:** how many new ads, how many stopped, across how many competitors
- **New Ads table:** Page · Hook · CTA · Offer Type · Angle · Running (run-length bucket)
- **Stopped Ads:** what dropped off since last week (a signal it stopped working, or won)
- **Market Trends:** offer types / angles 2+ competitors are leaning on
- **Recommended Creative Angles to Test:** the gaps and the proven patterns worth trying yourself

## Output formatting: make it easy to read
Readable, user-friendly spacing is part of the deliverable, not an afterthought.
- Give every report section its own **bold heading** with a blank line before and after it.
- Put the New Ads and Stopped Ads in proper tables; one ad per row, never cramming fields onto one line with separators inside a cell.
- Use blank lines generously between sections so the report is easy to scan; never wall-of-text.

## If something's missing
- **No baseline yet (first run):** notes "First run, no diff available" and reports everything as new.
- **A competitor returns 0 ads:** logs it and moves on, never breaking the whole run.
- **Invalid page ID:** skips that competitor and notes it in the report.
- **A name with no saved page ID:** asks for that competitor's page ID or Ad Library URL and stops until it is given. It never resolves a competitor by `search_terms`, because that keyword-matches unrelated advertisers, not the page.
- **Rate limited (HTTP 429):** waits 60s and retries up to 3 times.
- **No Meta connection and no token:** explains it needs either the Meta MCP connected or `$META_ACCESS_TOKEN` set, and stops cleanly.

## Competitor registry
The skill keeps a small JSON registry at `.claude/skills/spy/competitors.json` so you resolve each competitor's page ID once, then refer to them by name forever. Each entry looks like: `"billo": { "name": "Billo", "page_id": "", "handle": "billoglobal" }`.

Fill `page_id` once (open facebook.com/ads/library, search the brand, click the page, copy the `view_all_page_id` number). After that, "watch Billo" just works. The skill adds new entries here whenever you resolve a competitor it has not seen.

## Example
> /spy: "Watch page 123456789, this Ad Library URL (…view_all_page_id=987654321…), and Billo (already saved), in the UK, and save this as the new baseline."

→ It reads the first as a page ID, pulls the page ID out of the URL for the second, and looks Billo up in the registry for the third. It confirms each page name back to you, pulls their active UK ads from the Ad Library, compares against last week, and returns a report: 12 new ads, 4 stopped, with a table of each new ad's hook/CTA/offer/angle/run-length, flagging that 3 of them lean on a "free shipping" offer (Market Trend), plus a short list of angles worth testing yourself. Then it saves the pull as next week's baseline.