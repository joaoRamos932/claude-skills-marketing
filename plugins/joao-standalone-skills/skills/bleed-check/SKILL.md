---
name: "bleed-check"
description: "Catch Meta ad sets that are bleeding budget. They spend over your limit while bringing in none of the conversion you pick (purchases, signups, leads, link clicks…) in a short recent window. The skill shows you the full list and, only on your go-ahead, pauses them and posts a Slack alert. If your Meta account is connected it reads spend and pauses through the API. Use to stop losers draining budget between your manual check-ins."
---


name: bleed-check
description: Catch Meta ad sets that are bleeding budget. They spend over your limit while bringing in none of the conversion you pick (purchases, signups, leads, link clicks…) in a short recent window. The skill shows you the full list and, only on your go-ahead, pauses them and posts a Slack alert. If your Meta account is connected it reads spend and pauses through the API. Use to stop losers draining budget between your manual check-ins.
---

# Performance Bleed Detector

## What it does
Watches your live Meta ad sets for "bleeding," meaning they spend real money over a short recent window while delivering no purchases, and stops the drain before it adds up. It pulls the last few hours of spend and purchase data for every active ad set, flags the ones over your spend limit with conversions at or below your floor, and shows you the full list with the numbers. Then, **only after you say go**, it pauses each bleeder through the API and posts a Slack alert so the team sees what happened. Run it on a schedule between your manual check-ins and losers never bleed overnight. (An ad set is "bleeding" when it's burned past your spend threshold in the window with nothing to show for it: no purchases.)

**Safety-first (non-negotiable):** by default this skill **detects and reports only**. It never pauses an ad set or sends an alert until you've seen the list and explicitly approved it. Pausing real ad sets affects live spend, so it's always show-first, confirm, then act. A scheduled/automated run must be explicitly set to auto-pause; otherwise it reports and waits.

## What you give it
Answer in plain words and it'll ask for any you skip:
- Your Meta ad account (required): connect it and the skill reads spend and pauses through the API
- The spend limit: pause an ad set if it spends more than this in the window (default: $50)
- The conversion that counts: the event an ad set is judged on, such as purchases / link clicks / landing-page views / leads / signups. Default: purchases, but pick what your account actually optimizes for (a traffic or lead account doesn't track purchases, so judging it on purchases would flag everything)
- The conversions floor: pause only if that chosen conversion is at or below this in the window (default: 0)
- The window: how many recent hours to look at (default: 6)
- Where to alert: the Slack channel (default: #meta-alerts), or "no Slack" for report-only
- Whether to actually pause, or just detect: detect-and-report is the default, and pausing needs your explicit go

## What you need first
- A connected Meta ad account with active ad sets, and permission to manage ads (`ads_management`). That's the minimum. No MCP? It falls back to the Graph API using `$META_ACCESS_TOKEN` (needs `ads_management`) + `$META_ACCOUNT_ID`.
- A Slack webhook (`$SLACK_WEBHOOK_URL`) only if you want the alert posted. Without it, the skill still detects, reports, and logs.
- A window long enough to judge fairly. Too short and a healthy ad set with lumpy conversions looks like a bleeder. Default 6h suits steady spenders; widen it for low-volume accounts.

## How it works
**Before anything else (required): ask every question under "What you give it" and WAIT for the answers.** Confirm the account, the spend limit, the conversions floor, the window, the alert channel, and, most importantly, whether this run is allowed to pause or detect-only. Never pull or pause on partial inputs.

1. **Pull active ad sets:** read every currently-active ad set on the account (id, name, status, daily budget, campaign). Page through all of them.
   - *Meta connected:* reads through the Meta MCP.
   - *No MCP:* falls back to `GET {account_id}/adsets?...&filtering=[effective_status IN ["ACTIVE"]]`, paginating every page.
2. **Pull spend + the chosen conversion for the window:** for each ad set, read spend, the conversion you picked (purchases / link clicks / landing-page views / leads / signups), impressions, and clicks over the last *window* hours. **If that conversion isn't tracked on the account**, meaning every ad set returns "Not available" or zero for it, STOP and warn: don't flag everything; ask the user to point at a conversion the account actually tracks.
3. **Identify the bleeders:** spend **above** the spend limit AND the chosen conversion **at or below** the floor. Build the list with each ad set's name, spend, impressions, clicks, the conversion count, and campaign.
4. **Show you the list and STOP:** present the bleeders with their numbers and the Ads Manager link for each. This is where a default run ends: nothing is paused yet.
5. **Pause, only on your explicit go:** once you confirm (or the run was pre-authorised to auto-pause), set each bleeding ad set to PAUSED, one at a time, with a brief pause between calls. If a pause fails, mark it "PAUSE FAILED" and keep going, and never let one failure stop the rest.
6. **Alert:** if Slack is configured, post a message: a header ("Meta Bleed Alert: N ad sets paused"), the account, and a line per ad set (name, spend, impressions, clicks, purchases, Ads Manager link). No Slack? Skip it and say so.
7. **Log:** always append to `./logs/bleed-check.log`: timestamp, ad sets checked, how many paused, and their names, even if the Slack post failed, so the record is never lost.

## What you get back
- **A bleed report:** the ad sets over the limit with no conversions, each with spend / impressions / clicks / purchases / Ads Manager link, plus the total spend they're draining.
- **What was paused** (only if you approved): the confirmed list, with any "PAUSE FAILED" flagged.
- **A Slack alert** in your channel (if configured).
- **A log line** in `./logs/bleed-check.log` for the record.

## Output formatting: make it easy to read
Readable, user-friendly spacing is part of the deliverable, not an afterthought.
- Give every section its own **bold heading** with a blank line before and after it.
- Put the bleeding ad sets in a proper table; one ad set per row, and never cram fields onto one line with `·`, `/`, or `|` separators inside a cell.
- Make the "what was paused" list visually distinct from the "detected" list, so it's never ambiguous what actually changed.
- Use blank lines generously between sections so it's easy to scan; never wall-of-text.

## Safety
- **Detect-only by default.** Pausing real ad sets is never done without an explicit go. Show the list first, every time.
- **No fabricated numbers.** Every spend and conversion figure comes straight from the account; if data is missing, the ad set is skipped, not guessed.
- **Wrong-metric guard.** If the chosen conversion isn't tracked on the account (e.g. judging a traffic/lead account on purchases), every ad set looks like a bleeder. The skill detects this, with all values "Not available" or zero, and warns you to switch the metric, instead of flagging or pausing everything.
- **A too-short window is the main false-positive risk.** A healthy low-volume ad set can show 0 purchases in 6 hours. The skill flags when an ad set's window spend is small or its conversions are lumpy, and suggests widening the window before pausing.
- **Scheduled runs** must be explicitly configured to auto-pause; an unattended run defaults to report-and-wait, not silent pausing.

## If something's missing
- **No Meta connection and no token:** explains it needs the Meta MCP connected or `$META_ACCESS_TOKEN` + `$META_ACCOUNT_ID` set, and stops cleanly.
- **No active ad sets:** logs it and exits cleanly, since there's nothing to check.
- **A pause call fails:** logs the error, marks "PAUSE FAILED" in the report and Slack, and continues with the rest.
- **Slack webhook not set or failing:** skips the alert but still writes the log, so the record is never lost.
- **An ad set returns no insights for the window:** skips it (can't judge it fairly) rather than pausing on no data.

## Example
> /bleed-check: "Account 227424026. Pause anything that's spent over $75 with zero purchases in the last 6 hours, alert #meta-alerts. Show me first before pausing."

→ It pulls your active ad sets, reads the last 6 hours, and finds 3 bleeding: "Cold – UGC Hook B" ($88, 0 purchases), "Retargeting – Static V2" ($79, 0), "Lookalike 3% – Carousel" ($76, 0), with $243 draining and nothing back. It shows the table with Ads Manager links and stops. You reply "pause them" and it pauses all 3, posts the Slack alert, and logs the run. (Add `--dry-run` / "just detect" and it stops at the table and never pauses.)

---

# Pause + alert: the live action (MCP procedure)
This is what runs when you approve a pause. Take the confirmed bleed list and act through the Meta MCP (or Graph API fallback). **Never run this step without explicit approval, or an explicit pre-authorised auto-pause setting.**

1. Read active ad sets and their window insights (spend, the chosen conversion, impressions, clicks) via Meta MCP insights, or `GET {account_id}/adsets` + per-ad-set `/insights` on the fallback. If the chosen conversion isn't tracked (all "Not available" / zero), stop and warn rather than proceeding.
2. Compute the bleed list: spend > limit AND the chosen conversion ≤ floor. Present it and get the user's go (unless pre-authorised).
3. For each confirmed bleeder, set status PAUSED via `ads_update_entity` (MCP) or `POST {adset_id} {"status":"PAUSED"}` (fallback). Brief gap between calls. On failure, mark "PAUSE FAILED" and continue.
4. Post the Slack alert to the configured webhook/channel (header + account + per-ad-set line + Ads Manager links). Confirm a 200 "ok". If it fails, carry on to the log.
5. Append the run to `./logs/bleed-check.log`: timestamp, ad sets checked, number paused, names. Always, even if Slack failed.
6. Return a clear summary: what was detected, what was actually paused, what failed, and the total spend stopped.