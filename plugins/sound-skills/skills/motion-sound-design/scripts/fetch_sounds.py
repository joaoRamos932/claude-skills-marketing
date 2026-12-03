#!/usr/bin/env python3
"""Search Freesound and Openverse for sounds and download HQ previews with a licence manifest.

  python3 -I fetch_sounds.py "soft whoosh" --role whoosh --n 5 --out audio/assets
  python3 -I fetch_sounds.py "ambient cinematic piano" --role music --source jamendo --max-dur 240 --n 4

Sources: Openverse (no key; covers Freesound, Jamendo, Wikimedia audio) and, when FREESOUND_API_KEY is set,
the Freesound API directly. Only licences that allow commercial use are kept unless --any-licence is given.
Writes <out>/<role>/<file> and appends to <out>/manifest.json (id, title, creator, licence, source page, credit).
"""
import argparse, json, os, re, sys, time, urllib.parse, urllib.request

UA = {"User-Agent": "motion-sound-design/0.1"}
OK_LIC = {"cc0", "pdm", "by", "by-sa"}          # commercial use allowed (by-sa: share-alike, flag it)


def get(url, tries=5):
    for k in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
                return r.read()
        except Exception as e:                       # rate limits (429) and hiccups: back off
            if k == tries - 1:
                raise
            time.sleep(2 * (k + 1))


def openverse(q, source, n, max_dur, any_lic):
    p = {"q": q, "page_size": min(50, n * 4), "mature": "false"}
    if source:
        p["source"] = source
    if not any_lic:
        p["license_type"] = "commercial"
    out = []
    for r in json.loads(get("https://api.openverse.org/v1/audio/?" + urllib.parse.urlencode(p)))["results"]:
        dur = (r.get("duration") or 0) / 1000
        if max_dur and dur > max_dur:
            continue
        lic = (r.get("license") or "").lower()
        if not any_lic and lic not in OK_LIC:
            continue
        out.append({"id": "ov-" + r["id"], "title": r.get("title", ""), "creator": r.get("creator", ""),
                    "licence": f"{lic} {r.get('license_version') or ''}".strip(), "licence_url": r.get("license_url", ""),
                    "page": r.get("foreign_landing_url", ""), "file_url": r.get("url", ""), "duration_s": round(dur, 2),
                    "provider": r.get("source", ""), "credit": r.get("attribution", "")})
    return out


def freesound(q, n, max_dur, any_lic, key):
    flt = [] if any_lic else ['license:("Creative Commons 0" OR "Attribution")']
    if max_dur:
        flt.append(f"duration:[0 TO {max_dur}]")
    p = {"query": q, "filter": " ".join(flt), "sort": "score", "page_size": min(50, n * 3), "token": key,
         "fields": "id,name,username,license,duration,previews,url"}
    out = []
    for r in json.loads(get("https://freesound.org/apiv2/search/text/?" + urllib.parse.urlencode(p)))["results"]:
        lic = r["license"].rstrip("/").split("/")[-2] if "creativecommons" in r["license"] else r["license"]
        out.append({"id": f"fs-{r['id']}", "title": r["name"], "creator": r["username"], "licence": lic,
                    "licence_url": r["license"], "page": r["url"], "file_url": r["previews"]["preview-hq-mp3"],
                    "duration_s": round(r["duration"], 2), "provider": "freesound",
                    "credit": f"\"{r['name']}\" by {r['username']} ({r['url']}), licensed under {r['license']}"})
    return out


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("query"); a.add_argument("--role", default="sfx"); a.add_argument("--n", type=int, default=5)
    a.add_argument("--source", default="", help="openverse source filter: freesound, jamendo, wikimedia_audio")
    a.add_argument("--max-dur", type=float, default=0, help="max seconds (0 = no limit)")
    a.add_argument("--any-licence", action="store_true", help="also keep non-commercial licences")
    a.add_argument("--out", default="audio/assets"); a.add_argument("--dry", action="store_true")
    o = a.parse_args()
    key = os.environ.get("FREESOUND_API_KEY")
    hits = []
    if key and o.source in ("", "freesound"):
        try:
            hits += freesound(o.query, o.n, o.max_dur, o.any_licence, key)
        except Exception as e:
            print(f"freesound api: {e}", file=sys.stderr)
    if len(hits) < o.n:
        try:
            hits += openverse(o.query, o.source, o.n, o.max_dur, o.any_licence)
        except Exception as e:
            print(f"openverse: {e} (rate limited or slow: wait a minute and retry)", file=sys.stderr)
    seen, picked = set(), []
    for h in hits:
        k = re.sub(r"\D", "", h["file_url"].split("/")[-1].split("_")[0]) or h["id"]
        if k in seen or not h["file_url"]:
            continue
        seen.add(k); picked.append(h)
        if len(picked) == o.n:
            break
    d = os.path.join(o.out, o.role); os.makedirs(d, exist_ok=True)
    mpath = os.path.join(o.out, "manifest.json")
    man = json.load(open(mpath)) if os.path.exists(mpath) else []
    for h in picked:
        ext = os.path.splitext(urllib.parse.urlparse(h["file_url"]).path)[1] or ".mp3"
        name = re.sub(r"[^a-z0-9]+", "-", h["title"].lower()).strip("-")[:40] or "sound"
        h["file"] = os.path.join(d, f"{name}_{h['id'][-8:]}{ext}"); h["role"] = o.role; h["query"] = o.query
        if not o.dry:
            open(h["file"], "wb").write(get(h["file_url"]))
            time.sleep(0.5)
        man = [m for m in man if m["id"] != h["id"]] + [h]
        print(f"{h['licence']:<8} {h['duration_s']:>7}s  {h['title'][:50]}  ({h['provider']})  -> {h['file']}")
    if not o.dry:
        json.dump(man, open(mpath, "w"), indent=1, ensure_ascii=False)
    print(f"{len(picked)} sound(s); manifest: {mpath}")


if __name__ == "__main__":
    main()
