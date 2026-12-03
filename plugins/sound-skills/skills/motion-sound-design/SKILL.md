---
name: motion-sound-design
description: Give every motion design, animation or code-made video a professional sound layer using the Freesound and Openverse libraries (real recorded SFX, foley, ambiences and Jamendo music, licence-checked and credited). Use automatically whenever a motion design, animated logo, product or launch video, showreel, social video, UI animation, GSAP, Remotion, three.js or After Effects style render is made or reviewed, or when the user asks for sound, SFX, whooshes, music or a more premium, qualitative render.
---

# Motion sound design (Freesound + Openverse)

Sound is half of a premium motion piece. When you make or review a motion design, plan its sound layer by default, source it from real recordings, and deliver a mixed render. Never generate placeholder beeps when a real recording exists.

## 1. Cue list from the picture
List every visual event with its time (frame / fps): cuts, element entrances and exits, text reveals, logo resolve, camera moves, impacts, UI taps. Mark the hero moment (usually the logo or product reveal). For each cue decide the role: `whoosh`, `swish`, `hit`, `click`, `pop`, `riser`, `impact`, `ambience`, `music`, or nothing. Restraint: a sound only where something visible causes it.

## 2. Source from the libraries
Run the bundled script once per role (it searches Openverse, which also indexes 590k+ Freesound sounds and 640k+ Jamendo tracks, plus the Freesound API directly when `FREESOUND_API_KEY` is set; it keeps commercial-use licences only, downloads HQ previews and writes `audio/assets/manifest.json` with the credit line of each file):

```
python3 -I <skill>/scripts/fetch_sounds.py "soft air whoosh" --role whoosh --source freesound --max-dur 3 --n 6
python3 -I <skill>/scripts/fetch_sounds.py "deep cinematic impact" --role impact --source freesound --max-dur 4 --n 5
python3 -I <skill>/scripts/fetch_sounds.py "minimal ambient electronic" --role music --source jamendo --max-dur 240 --n 4
```

Query tips: describe material + motion + size ("soft felt mallet hit", "short bright UI pop", "dark sub riser 2 seconds", "paper swipe"). Ask for 4 to 6 candidates per role. Openverse anonymous access is rate limited: space calls, and if it times out wait a minute and retry. If the script is unavailable, call the APIs as in the `openverse-search` and `freesound-search` skills.

## 3. Choose by listening, not by title
With earshot installed (`earshot` skill), shortlist with `earshot rank "<what the cue needs>" audio/assets/<role>/`, take the cleanest trim with `earshot find`, and check `earshot realness`. Without earshot, prefer short files, high ratings, and one consistent material palette (all soft and rounded, or all crisp and metallic, never mixed).

## 4. Place and mix
- Sync: hits and clicks on the exact frame; whooshes peak on the cut (start them 100 to 300 ms before); risers end on the hero moment.
- Music: one track, edited at bar lines, its drop or main entry on the hero reveal, ducked 3 to 6 dB under key SFX, a fade or tail into silence at the end.
- Levels: SFX peaks around -12 to -6 dBFS, ambience low; master the final mix to about -14 LUFS integrated for social/web, true peak at or below -1 dBTP.
- Mix and mux with ffmpeg (`adelay`, `volume`, `afade`, `amix`, `loudnorm`), or with the `real-sound` skill for a full deterministic mixer, QA and critique.

## 5. Deliver
Render the video with its soundtrack, and also give the audio stem. Always add a credits block built from `manifest.json` (`credit` field) for every non-CC0 sound and track, and tell the user which licences are share-alike (`by-sa`). Never use a non-commercial licence for client or Primway work.

Related skills: `real-sound` (full pipeline), `earshot` (listening), `gsap`, `motion-design`, `motion-showreel`, `react-bits` (the picture side).
