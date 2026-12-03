---
name: freesound-search
description: Search and fetch Creative Commons sound effects, foley and ambiences from Freesound.org through its API, with licence checks and attribution. Use when the user needs a real recorded sound (whoosh, click, rain, crowd, door...), asks for Freesound, or a video or game needs free SFX.
---

# Freesound search

Freesound (freesound.org) hosts 600k+ user-recorded sounds under CC0, CC BY or CC BY-NC. Its API needs a key.

## Key (once)
The user creates a free API key at https://freesound.org/apiv2/apply (logged in) and stores it as the environment variable `FREESOUND_API_KEY`. Never ask the user to paste the key in chat and never print it. Without a key, search the website (`https://freesound.org/search/?q=<terms>&f=license:"Creative Commons 0"`) and read sound pages instead.

## Search
`GET https://freesound.org/apiv2/search/text/?query=<terms>&filter=<filter>&sort=<sort>&fields=id,name,username,license,duration,previews,url,tags,avg_rating,num_downloads&page_size=15&token=$FREESOUND_API_KEY`
- Filters (Solr syntax): `license:"Creative Commons 0"` (or `"Attribution"`), `duration:[0.2 TO 3]`, `tag:whoosh`, `samplerate:48000`, combined with spaces.
- Sorts: `score` (default), `rating_desc`, `downloads_desc`, `created_desc` (newest first).
- Details: `GET https://freesound.org/apiv2/sounds/<id>/?token=...`.

## Download
- Previews need only the token: `previews.preview-hq-mp3` / `preview-hq-ogg` (HQ ~128-192 kbps), enough for most edits.
- Original files need OAuth2 (the user logs in); if the original is required, give the user the sound page URL to download it themselves.

## Licence and credit
- Read the licence on each sound's own page or API result; avoid `Attribution NonCommercial` for client or commercial work.
- For CC BY, credit: `"<name>" by <username> (https://freesound.org/s/<id>/), licensed under CC BY 4.0`.
- Keep a manifest of id, URL, licence and credit line for every file used.
- With earshot installed, rank and check candidates (`earshot rank`, `earshot find`, `earshot realness`); the `real-sound` skill covers full soundtrack work.
