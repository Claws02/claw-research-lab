# CLAW video kit

Deterministic HTML → MP4 pipeline. Every frame is `render(t)` on a page. Playwright screenshots each frame, and ffmpeg encodes. The script is the clock: all animation times are section-local and keyed to the caption cue sheet.

| File | Does |
|---|---|
| `engine.js` | Timeline + crossfades + data-attribute animations (`data-in`, `data-out`, `data-grow`, `data-type`, `data-count`) + captions |
| `style.css`, `fonts/` | Look: indigo, IBM Plex (OFL). Amber = chosen/PQ, sky = data, coral = threat, mint = fix |
| `roundup.js` | **Daily roundup template**: `window.EDITION` (stories.js) → sections |
| `render.mjs` | `info` · `stills <dir> <t,…>` · `video <out.mp4> [from] [to]`. Page = `$PAGE` or `./index.html` |
| `vo.py`, `booth.py` | **Voiceover**: publish to the phone booth → pull takes → video re-timed to the voice (below) |
| `check_edition.py` + `check_layout.mjs` | **Gate**: `text` · `layout` (every frame: overlap/overflow/page errors + contact sheet) · `render` · `placement` · `all`. Scheduled runs must pass it |
| `render_all.sh` | 1080p (4 parts + silent audio) then shorts, one command |
| `shorts.mjs` + `short-card.html` | Vertical shorts: animated **Part N** intro card (series, hook, title) → crossfade → segment with Part/series band |

## Daily roundup ("What's new in tech")

One procedure, one home: [`prompts/daily-tech-roundup-runbook.md`](../../prompts/daily-tech-roundup-runbook.md). The scheduled task and manual runs both follow it, so its steps are not repeated here.

- **Status on disk:** the runbook's final gate runs `check_edition.py all <edition> --verdict`, which writes `<edition>/check.md` (first line `pass` or `fail: <n> fail`). Open that file to see whether an edition passed.
- **Full vertical:** only when Caleb asks. Run `shorts.mjs` with one part spanning the whole video.

## Voiceover: the video bends to the voice

Caleb narrates on his phone in the **booth**, a public GitHub Pages app at github.com/claws02/claw-voiceover-booth, cloned next to this repo as `../claw-voiceover-booth`. It's a karaoke teleprompter with no video:
- He picks a chunk (one section). The lines come up one at a time; he reads one and taps **Next**.
- A flubbed line gets **Again**, then he reads it once more.
- Each take is committed straight to this repo's **`vo-inbox`** branch at `vo-inbox/<edition-id>/<section>.wav`, plus `<section>.json` (the tap log `{t, line, kind: next|again|stop}`). It uses a fine-grained token stored only on his phone. Raw takes never touch the public repo.

Post-production fixes everything:
- **Cleaning.** Each take is cleaned into `vo/clean/<section>.wav`: every flubbed attempt is cut (from where that line's try began to the Again tap), interior pauses over 0.7 s shrink to 0.4 s, then a high-pass filter and light denoise.
- **Captions.** On-screen captions are rewritten to the words actually spoken, keeping a script highlight when those words were said. `--captions script` keeps the script wording; `--keep-pauses` leaves pauses alone.

The build then re-times each section to its cleaned take:
- the section's length becomes the take's length;
- captions appear when each line is spoken;
- every animation is time-warped so it lands on its line.

| Step | Command |
|---|---|
| Publish an edition to the booth (script only) | `python3 videos/_kit/booth.py publish <edition>`, then commit and push `../claw-voiceover-booth` |
| Pull Caleb's takes | `python3 videos/_kit/booth.py pull <edition>` (from `vo-inbox` into `<edition>/vo/takes/`) |
| Build the voiced cut | `python3 videos/_kit/vo.py build <edition> --render --shorts` |
| Keep it | Commit `vo/vo.js` to main. Put the voiced MP4s on the dated `videos/YYYY-MM-DD` branch (`git add -f`). |
| Clear it from the booth | `python3 videos/_kit/booth.py retire <edition>`, then commit and push the booth |
| Back to silent | `python3 videos/_kit/vo.py clear <edition>` |

What `vo.py build` does:
- cleans each take (above);
- transcribes each take (faster-whisper base.en) and aligns its words to the caption cues;
- writes `vo/vo.js` and adds its script tag to `index.html`;
- mixes `vo/mix.m4a` (high-pass, compression, −16 LUFS);
- renders `renders/vo_1080p.mp4`, then the shorts with voice into `renders/shorts_vo/`;
- prints, per section, the design vs. voice length and how many cues matched.

An `all.<ext>` take (the whole script in one file) also works; it's split per section by transcript.

Notes:
- Captions follow what was said, ad-libs included.
- A section without a take keeps design timing.
- An episode keeps its page in `animations/`. Pass that folder as `<edition>`; renders go to the episode folder.
- `shorts.json` parts map to body sections in order. Add `"section": "<id>"` to a part to override.
- `vo-inbox` never merges into main.
- The older artifact booth (`vo-recorder/`, "CLAW voiceover booth" artifact) is superseded. It can't use the mic because artifact frames block it.

## Rules carried over
- Never put an unverified number on screen as fact. "Reported" for [press]. Community lines are labeled "not verified".
- Employer line: no Re:Build, Dronecore, DoD drone-program or counter-UAS stories.
- Captions stay in the bottom band, and content stays above y≈830.
