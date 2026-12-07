# CLAW video kit

Deterministic HTML → MP4 pipeline. Every frame is `render(t)` on a page. Playwright screenshots each frame, and ffmpeg encodes. The script is the clock: all animation times are section-local and keyed to the caption cue sheet.

| File | Does |
|---|---|
| `engine.js` | Timeline + crossfades + data-attribute animations (`data-in`, `data-out`, `data-grow`, `data-type`, `data-count`) + captions |
| `style.css`, `fonts/` | Look: indigo, IBM Plex (OFL). Amber = chosen/PQ, sky = data, coral = threat, mint = fix |
| `roundup.js` | **Daily roundup template**: `window.EDITION` (stories.js) → sections |
| `render.mjs` | `info` · `stills <dir> <t,…>` · `video <out.mp4> [from] [to]`. Page = `$PAGE` or `./index.html` |
| `vo.py` + `vo-recorder/` | **Voiceover**: phone booth page → takes → video re-timed to the voice (below) |
| `shorts.mjs` + `short-card.html` | Vertical shorts: animated **Part N** intro card (series, hook, title) → crossfade → segment with Part/series band |

## Daily roundup ("What's new in tech")

1. **Window:** last 24 h. Widen to 48–72 h on weekends, or when fewer than 4 solid stories turn up. Say so on screen (`window`, `windowSay`). Monday = "the weekend".
2. **Research (light):** news scan → 4–6 stories → one primary source per story where one exists → HN reaction for the top 1–2 (HN Algolia API works from the cloud session). Brief → `briefs/YYYY-MM-DD_tech-<window>-roundup.md`. Keep labels: [fact] / [press] / [community].
3. **Edition folder:** copy `videos/2026-12-07_tech-weekend-roundup/` (keep `index.html`), then rewrite `stories.js`. A story is about 60 s (`dur`). Give big stories more time. Cues every 5–8 s, at most ~110 characters, with one `*highlight*`.
4. **Check stills before rendering:**
   ```bash
   cd videos/<edition>
   node ../_kit/render.mjs info                       # section starts + total
   node ../_kit/render.mjs stills /tmp/st 30,60,90    # global seconds
   ```
5. **Render** (4 parallel parts, then concat + silent audio):
   ```bash
   R=/tmp/r; mkdir -p $R
   T=$(node ../_kit/render.mjs info | python3 -c "import json,sys;print(json.load(sys.stdin)['total'])")
   Q=$(python3 -c "print(round($T/4,2))")
   for i in 0 1 2 3; do node ../_kit/render.mjs video $R/p$i.mp4 $(python3 -c "print(round($i*$Q,2), round(min($T,($i+1)*$Q),2))") & done; wait
   ls $R/p?.mp4 | sed "s#^#file '#; s#\$#'#" > $R/list.txt
   ffmpeg -f concat -safe 0 -i $R/list.txt -f lavfi -i anullsrc=r=48000:cl=stereo -map 0:v -map 1:a -c:v copy -c:a aac -shortest -movflags +faststart renders/roundup_1080p.mp4
   ```
   ~4 min for a 6-min edition on 4 vCPU.
6. **Shorts:** write `shorts.json`. Each part's `from`/`to` = section start + 0.35 s → start + dur − 0.35 s, from `info`. Then run `node ../_kit/shorts.mjs shorts.json`. About 40 s per short.
7. **Full vertical:** only when Caleb asks. Run `shorts.mjs` with one part spanning the whole video.

## Voiceover: the video bends to the voice

Caleb records on his phone, one take per section (or the whole script in one take). Each section then runs on the take's clock. Its length becomes the take's length, captions appear when each line is spoken, and every animation is time-warped so it lands on its line.

**Booth (phone):** the artifact "CLAW voiceover booth" (`vo-recorder/index.html`, slug `3fbf2335-4a05-4f83-aeb5-e62badc01fbd`). Artifact frames can't use the mic, so he records in Voice Memos or Recorder, then picks the file in the booth. The booth converts it in real time to a small WebM with a black video track (the asset store refuses audio-only files) and uploads it. Storage:
- `editions/<id>` is the script `{title, date, window, folder, sections:[{id,label,dur,lines}]}`
- `takes/<edition>__<section>` holds `{asset, url, dur, at}`

**Claude's steps:**
1. **Load the script into the booth:** `python3 videos/_kit/vo.py script <edition>`, add `title`/`date`/`window`/`folder`, then `db_write` it to `editions/<edition-id>`. This needs the claude-artifacts tools, which scheduled runs don't have. Do it when Caleb asks.
2. **Pull takes:** `db_list` the `takes` collection (filter by `edition`), then `read_asset` each `asset`. The file lands on disk at the path the tool prints. Copy it to `<edition>/vo/takes/<section>.webm` (`all.webm` for a whole-script take).
3. **Build:** `python3 videos/_kit/vo.py build <edition> --render --shorts`. It:
   - transcribes (faster-whisper base.en) and aligns words to cues;
   - writes `vo/vo.js` and adds its script tag to `index.html`;
   - mixes `vo/mix.m4a` (high-pass, compression, −16 LUFS);
   - renders `renders/vo_1080p.mp4`, then the shorts with voice into `renders/shorts_vo/`.

   The report prints each section's design vs. voice length and how many cues matched. About 1 min of transcription plus the usual render time.
4. `vo.py clear <edition>` goes back to the silent, design-timed cut.

Notes:
- Captions keep the script's wording; ad-libs are heard but not captioned.
- A section without a take keeps design timing.
- An episode keeps its page in `animations/`. Pass that folder as `<edition>`; renders go to the episode folder.
- `shorts.json` parts map to body sections in order. Add `"section": "<id>"` to a part to override.
- Takes and the mix are gitignored. Commit `vo/vo.js` to main, and the voiced MP4s with `git add -f` on the dated `videos/YYYY-MM-DD` branch.

## Rules carried over
- Never put an unverified number on screen as fact. "Reported" for [press]. Community lines are labeled "not verified".
- Employer line: no Re:Build, Dronecore, DoD drone-program or counter-UAS stories.
- Captions stay in the bottom band, and content stays above y≈830.
