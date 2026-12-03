---
name: openverse-search
description: Search openly licensed images and audio on Openverse (WordPress, 800M+ works from Flickr, Wikimedia, Freesound, Jamendo...) through its free API, with licence filters and ready-made attribution. Use when the user needs free-to-use photos, illustrations, music or sounds, Creative Commons or public domain media, or asks for Openverse.
---

# Openverse search

Openverse (openverse.org) indexes CC-licensed and public domain images and audio. The API works without a key (anonymous requests are rate limited).

## Search
- Images: `GET https://api.openverse.org/v1/images/?q=<terms>&page_size=20`
- Audio: `GET https://api.openverse.org/v1/audio/?q=<terms>&page_size=20`
- Useful parameters: `license=cc0,pdm,by` (exact licences), `license_type=commercial` and/or `modification` (allowed uses), `source=flickr,wikimedia` (images) or `jamendo,freesound,wikimedia_audio` (audio), `category`, `extension`, `aspect_ratio` / `size` (images), `length=short|medium|long` (audio), `mature=false`, `page`.
- Each result gives `title`, `creator`, `license`, `license_version`, `license_url`, `url` (the file), `foreign_landing_url` (source page), `thumbnail`, `tags`, and a ready-made `attribution` sentence.
- Detail: `GET https://api.openverse.org/v1/images/<id>/` or `/v1/audio/<id>/`.

## Rules
1. For commercial or client work, filter with `license_type=commercial` (and `modification` if the media will be edited); prefer CC0 / PDM when no credit is possible.
2. Check the licence on `foreign_landing_url` before final use: Openverse mirrors data that can be outdated.
3. Credit every non-CC0 work with its `attribution` text, and keep a list of what was used.
4. Show the user a short list (thumbnail or title, creator, licence, link) and let them choose before downloading many files.
