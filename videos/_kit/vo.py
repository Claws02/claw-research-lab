#!/usr/bin/env python3
"""Voiceover: the video bends to Caleb's voice.

Takes go in <edition>/vo/takes/:
  <section>.<ext>   one take per section (cold, s1..sN, outro, or the episode's
                    section ids). Any format ffmpeg reads: m4a, webm, mp4, mov, wav, mp3.
  all.<ext>         optional: the whole script read top to bottom in one file.
                    It's split per section by matching the transcript to the
                    script. A per-section take overrides its part of all.<ext>.

  python3 vo.py script <edition>             teleprompter script as JSON: the booth's editions/<id> doc (add title, date, window)
  python3 vo.py build  <edition> [--render] [--shorts] [--model base.en]
  python3 vo.py clear  <edition>             back to the silent, design-timed version

build: transcribe each take (faster-whisper, word timestamps) → align words to the
section's caption cues → write vo/vo.js (per-section dur, spoken-time captions, and a
time warp so every animation lands on its line) → mix vo/mix.m4a placed at the new
section starts. --render renders renders/vo_1080p.mp4 with the voice. --shorts re-cuts
shorts.json's parts against the new timing into renders/shorts_vo/ with audio.
Each take is cleaned first (vo/clean/): flubbed attempts cut using the booth's "Again" taps
(<section>.json beside the take), long pauses tightened, high-pass + light denoise. Captions are
rewritten to what was actually said (--captions script keeps the script's wording).
"""
import argparse, json, os, re, shutil, subprocess, sys, tempfile
from difflib import SequenceMatcher
from pathlib import Path

KIT = Path(__file__).resolve().parent
LEAD, TAIL, TAIL_LAST = 0.5, 0.8, 1.6     # silence before / after the voice in each section
AUDIO_EXT = {'.m4a', '.webm', '.mp4', '.mov', '.wav', '.mp3', '.aac', '.ogg', '.opus', '.flac', '.caf', '.3gp', '.amr'}
TAG = '<script src="vo/vo.js"></script>'


def sh(*a, **kw):
    return subprocess.run(a, check=True, text=True, capture_output=True, **kw).stdout


def node(ed, *args):
    return json.loads(sh('node', str(KIT / 'render.mjs'), *args, cwd=ed, env={**os.environ, 'PAGE': str(ed / 'index.html')}))


def plain(txt):
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', txt.replace('*', ''))).strip()


def toks(txt):
    t = plain(txt).lower().replace('%', ' percent ').replace('&', ' and ')
    return re.findall(r"[a-z0-9]+(?:'[a-z]+)?", t)


def probe_dur(f):
    return float(sh('ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', str(f)).strip())


# ---------------------------------------------------------------- transcription
_model = None
def transcribe(src, prompt, model_name):
    global _model
    from faster_whisper import WhisperModel
    if _model is None:
        _model = WhisperModel(model_name, device='cpu', compute_type='int8')
    with tempfile.TemporaryDirectory() as td:
        wav = Path(td) / 'a.wav'
        sh('ffmpeg', '-y', '-loglevel', 'error', '-i', str(src), '-vn', '-ac', '1', '-ar', '16000', '-f', 's16le', str(wav))
        import numpy as np   # hand whisper raw samples: avoids its PyAV decoder (version-sensitive)
        pcm = np.frombuffer(wav.read_bytes(), np.int16).astype(np.float32) / 32768.0
        segs, _ = _model.transcribe(pcm, language='en', word_timestamps=True, beam_size=5,
                                    initial_prompt=prompt[-800:], condition_on_previous_text=True)
        words, raw = [], []
        for s in segs:
            for w in s.words or []:
                raw.append((w.word, w.start, w.end))      # keeps whisper's leading space: join with ''
                for k in toks(w.word):
                    words.append((k, w.start, w.end, len(raw) - 1))
    _voiced[str(src)] = voiced_frames(pcm)
    _raw[str(src)] = raw
    return words


_raw = {}


_voiced = {}
def voiced_frames(pcm, sr=16000, hop=0.02):
    import numpy as np
    n = int(sr * hop)
    fr = pcm[:len(pcm) // n * n].reshape(-1, n)
    rms = np.sqrt((fr ** 2).mean(axis=1) + 1e-12)
    floor = np.percentile(rms, 10)
    thr = max(floor * 4, rms.max() * 0.04)
    return rms > thr


def refine(src, s0, s1, hop=0.02):
    """Whisper often stamps the first word at 0.0 and stretches edges into silence.
    Snap the take's start/end to where the voice actually is (frame energy)."""
    v = _voiced.get(str(src))
    if v is None or not v.any():
        return s0, s1
    import numpy as np
    lo, hi = max(0, int((s0 - 0.3) / hop)), min(len(v), int((s1 + 0.6) / hop) + 1)
    idx = np.nonzero(v[lo:hi])[0]
    if not len(idx):
        return s0, s1
    a, b = (lo + idx[0]) * hop, (lo + idx[-1] + 1) * hop
    return max(s0, a - 0.05) if a > s0 else s0, min(s1, b + 0.1) if b < s1 else s1


def align(script_words, words):
    """script_words: [(token, cue_or_section_index)], words: [(token, start, end, raw_index)].
    Returns {script_index: word_index} for matched tokens."""
    sm = SequenceMatcher(None, [t for t, _ in script_words], [w[0] for w in words], autojunk=False)
    m = {}
    for b in sm.get_matching_blocks():
        for k in range(b.size):
            m[b.a + k] = b.b + k
    return m


def cue_times(cues, words, s0):
    """Spoken time (take clock) at which each cue starts, monotonic; None if unknown."""
    sw = [(t, i) for i, (_, txt) in enumerate(cues) for t in toks(txt)]
    m = align(sw, words)
    first = {}
    for si, (_, ci) in enumerate(sw):
        first.setdefault(ci, si)
    out, prev = [], s0 - 1
    for ci in range(len(cues)):
        t = None
        if ci in first:
            si = first[ci]
            k = 0
            while si < len(sw) and sw[si][1] == ci:
                if si in m:
                    t = words[m[si]][1] - 0.28 * k     # back off for unmatched leading words
                    break
                si += 1; k += 1
        if ci == 0:
            t = s0                                      # the first caption lands with the first word
        elif t is not None and t <= prev + 0.6:
            t = None                                    # out of order: let interpolation handle it
        out.append(t)
        if t is not None:
            prev = t
    return out


# ---------------------------------------------------------------- cleaning
def clean_take(src, out, marks=None, keep_pauses=False, sr=48000):
    """Make a take sound continuous before anything else reads it:
    - cut each flubbed attempt: the booth logs taps as {t, line, kind}; an 'again' at t on line k
      removes audio from where that attempt of line k began to t;
    - shorten pauses longer than 0.7 s to 0.4 s (unless keep_pauses);
    - high-pass, gentle denoise. Writes a 48 kHz mono WAV and returns the cut list."""
    import numpy as np
    pcm = np.frombuffer(subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', str(src), '-vn', '-ac', '1', '-ar', str(sr), '-f', 's16le', '-'],
                                       check=True, capture_output=True).stdout, np.int16).astype(np.float32) / 32768
    cuts, began, cur = [], 0.0, 0
    for m in (marks or []):
        k, t = int(m.get('line', 0)), float(m.get('t', 0))
        if m.get('kind') == 'next':
            cur, began = k + 1, t
        elif m.get('kind') == 'again':
            if t - began > 0.3:
                cuts.append((began, t))
            cur, began = k, t
    keep = np.ones(len(pcm), bool)
    for a, b in cuts:
        keep[int(a * sr):int(b * sr)] = False
    if not keep_pauses:
        hop = int(sr * 0.02)
        fr = pcm[:len(pcm) // hop * hop].reshape(-1, hop)
        rms = np.sqrt((fr ** 2).mean(axis=1) + 1e-12)
        thr = max(np.percentile(rms, 15) * 3, rms.max() * 0.03)
        quiet = rms < thr
        i = 0
        while i < len(quiet):
            if quiet[i]:
                j = i
                while j < len(quiet) and quiet[j]:
                    j += 1
                if (j - i) * 0.02 > 0.7 and i > 0 and j < len(quiet):       # interior pauses only
                    a, b = (i * hop) + int(0.2 * sr), (j * hop) - int(0.2 * sr)
                    keep[a:b] = False
                i = j
            else:
                i += 1
    # join the kept runs with 10 ms crossfades so cuts don't click
    runs, x = [], np.flatnonzero(np.diff(np.concatenate([[0], keep.astype(np.int8), [0]])))
    for a, b in zip(x[::2], x[1::2]):
        runs.append(pcm[a:b])
    f = int(sr * 0.01)
    y = runs[0] if runs else pcm[:0]
    for r in runs[1:]:
        if len(y) > f and len(r) > f:
            ramp = np.linspace(0, 1, f, dtype=np.float32)
            y = np.concatenate([y[:-f], y[-f:] * (1 - ramp) + r[:f] * ramp, r[f:]])
        else:
            y = np.concatenate([y, r])
    out.parent.mkdir(parents=True, exist_ok=True)
    raw = out.with_suffix('.raw.wav')
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 's16le', '-ar', str(sr), '-ac', '1', '-i', '-',
                    str(raw)], input=(np.clip(y, -1, 1) * 32767).astype(np.int16).tobytes(), check=True)
    sh('ffmpeg', '-y', '-loglevel', 'error', '-i', str(raw), '-af', 'highpass=f=80,afftdn=nf=-28', str(out))
    raw.unlink()
    return cuts, len(pcm) / sr, len(y) / sr


# ---------------------------------------------------------------- takes
def find_takes(ed, sections):
    td = ed / 'vo' / 'takes'
    files = {p.stem: p for p in sorted(td.glob('*')) if p.suffix.lower() in AUDIO_EXT} if td.exists() else {}
    ids = [s['id'] for s in sections]
    unknown = [k for k in files if k not in ids and k != 'all']
    if unknown:
        sys.exit(f'takes with unknown section ids: {unknown}. Sections are: {ids}')
    return files


def clean_all(ed, files, keep_pauses):
    cleaned = {}
    for sid, src in files.items():
        mp = src.with_suffix('.json')
        marks = json.loads(mp.read_text()).get('marks', []) if mp.exists() else []
        out = ed / 'vo' / 'clean' / f'{sid}.wav'
        cuts, d0, d1 = clean_take(src, out, marks, keep_pauses)
        note = f'{len(cuts)} retake(s) cut, ' if cuts else ''
        print(f'  {src.name:18} {d0:6.1f} s → {d1:6.1f} s ({note}pauses tightened)' if not keep_pauses else
              f'  {src.name:18} {d0:6.1f} s → {d1:6.1f} s ({note}pauses kept)')
        cleaned[sid] = out
    return cleaned


def section_takes(ed, sections, files, model):
    """→ {section_id: dict(src, s0, s1, words, raw)} with times on the (cleaned) source file's clock."""
    takes = {}
    if 'all' in files:
        src = files['all']
        prompt = ' '.join(plain(x) for s in sections for _, x in s['cues'])
        words = transcribe(src, prompt, model)
        sw = [(t, si) for si, s in enumerate(sections) for _, x in s['cues'] for t in toks(x)]
        m = align(sw, words)
        # section boundaries = first / last matched word of each section
        spans = {}
        for a, b in m.items():
            si = sw[a][1]
            lo, hi = spans.get(si, (b, b))
            spans[si] = (min(lo, b), max(hi, b))
        order = sorted(spans)
        for n, si in enumerate(order):
            lo, hi = spans[si]
            nxt = spans[order[n + 1]][0] if n + 1 < len(order) else len(words)
            ws = words[lo:max(hi + 1, min(nxt, hi + 4))]
            if ws:
                a0, a1 = refine(src, ws[0][1], ws[-1][2])
                takes[sections[si]['id']] = dict(src=src, s0=a0, s1=a1, words=ws, raw=_raw[str(src)])
        missing = [s['id'] for i, s in enumerate(sections) if i not in spans and s['id'] not in files]
        if missing:
            print(f'  all.{src.suffix[1:]}: no speech matched for {missing}', file=sys.stderr)
    for sid, src in files.items():
        if sid == 'all':
            continue
        sec = next(s for s in sections if s['id'] == sid)
        words = transcribe(src, ' '.join(plain(x) for _, x in sec['cues']), model)
        if not words:
            print(f'  {src.name}: no speech found, skipped', file=sys.stderr); continue
        a0, a1 = refine(src, words[0][1], words[-1][2])
        takes[sid] = dict(src=src, s0=a0, s1=a1, words=words, raw=_raw[str(src)])
    return takes


def spoken_cues(cues, words, raw, s0, s1):
    """Captions rewritten to what was actually said: each cue's text becomes the transcript words
    from where that cue's line starts to where the next one starts. A script *highlight* is kept when
    the same words were spoken. Over-long captions are split at the word nearest their middle.
    Returns [(take_time, text)]."""
    if not words:
        return None
    sw = [(t, i) for i, (_, txt) in enumerate(cues) for t in toks(txt)]
    m = align(sw, words)
    starts = []                                         # transcript token index where each cue starts
    for ci in range(len(cues)):
        cand = [m[si] for si, (_, c) in enumerate(sw) if c == ci and si in m]
        starts.append(min(cand) if cand else None)
    starts[0] = 0
    for i in range(1, len(starts)):                      # monotonic; unknown → no new caption there
        if starts[i] is not None and starts[i] <= max(x for x in starts[:i] if x is not None):
            starts[i] = None
    keep = [(i, st) for i, st in enumerate(starts) if st is not None]
    out = []
    for n, (ci, st) in enumerate(keep):
        en = keep[n + 1][1] if n + 1 < len(keep) else len(words)
        r0, r1 = words[st][3], (words[en][3] if en < len(words) else words[-1][3] + 1)
        seg = [w for w in raw[r0:r1] if w[0].strip()]
        if not seg:
            continue
        hl = re.findall(r'\*([^*]+)\*', cues[ci][1])
        def fmt(ws):
            txt = re.sub(r'\s+', ' ', ''.join(w[0] for w in ws)).strip()
            for h in hl:
                j = txt.lower().find(plain(h).lower())
                if j >= 0:
                    txt = txt[:j] + '*' + txt[j:j + len(plain(h))] + '*' + txt[j + len(plain(h)):]
                    break
            return txt
        if len(fmt(seg)) > 115 and len(seg) > 6:
            mid = len(seg) // 2
            out += [(seg[0][1], fmt(seg[:mid])), (seg[mid][1], fmt(seg[mid:]))]
        else:
            out.append((seg[0][1], fmt(seg)))
    if out:
        out[0] = (s0, out[0][1])
    return out


def plan(sections, takes, captions='spoken'):
    vo, report = {}, []
    last = sections[-1]['id']
    for s in sections:
        tk = takes.get(s['id'])
        if not tk:
            report.append((s['id'], s['dur'], None, 'design timing (no take)')); continue
        s0, s1 = tk['s0'], tk['s1']
        dur = round(LEAD + (s1 - s0) + (TAIL_LAST if s['id'] == last else TAIL), 2)
        ct = cue_times(s['cues'], tk['words'], s0)
        real = [None if t is None else round(max(0.05, LEAD + (t - s0) - 0.1), 2) for t in ct]
        # fill unknown cue times by interpolating between known neighbours (design proportions)
        dts = [c[0] for c in s['cues']]
        known = [(0.0, 0.0)] + [(d, r) for d, r in zip(dts, real) if r is not None] + [(s['dur'], dur)]
        for i, r in enumerate(real):
            if r is None:
                lo = max((k for k in known if k[0] <= dts[i]), key=lambda k: k[0])
                hi = min((k for k in known if k[0] > dts[i]), key=lambda k: k[0])
                f = (dts[i] - lo[0]) / max(1e-6, hi[0] - lo[0])
                real[i] = round(lo[1] + f * (hi[1] - lo[1]), 2)
        cues = [[r, txt] for r, (_, txt) in zip(real, s['cues'])]
        if captions == 'spoken':
            sc = spoken_cues(s['cues'], tk['words'], tk['raw'], s0, s1)
            if sc:
                cues = [[round(max(0.05, LEAD + (t - s0) - 0.1), 2), txt] for t, txt in sc]
        warp = [[0, 0]]
        for r, d in zip(real, dts):
            if r > warp[-1][0] + 0.05 and d > warp[-1][1] + 0.05:
                warp.append([r, d])
        if dur > warp[-1][0] and s['dur'] > warp[-1][1]:
            warp.append([dur, s['dur']])
        matched = sum(t is not None for t in ct)
        vo[s['id']] = dict(dur=dur, cues=cues, warp=warp,
                           take=dict(file=os.path.relpath(tk['src'], tk['src'].parents[2]), start=round(s0, 3), end=round(s1, 3)))
        report.append((s['id'], s['dur'], dur, f'{matched}/{len(ct)} cues matched'))
    return vo, report


def home(ed):
    """Where renders/ and shorts.json live: the episode folder (an episode keeps its page in animations/)."""
    return ed.parent if ed.name == 'animations' else ed


def patch_index(ed, on):
    p = ed / 'index.html'
    h = p.read_text()
    if on and TAG not in h:
        h, n = re.subn(r'(<script src="[^"]*engine\.js">)', TAG + r'\1', h, count=1)
        if not n:
            sys.exit('index.html: could not find the engine.js script tag')
    if not on:
        h = h.replace(TAG, '')
    p.write_text(h)


def mix(ed, vo, total):
    info = node(ed, 'info')
    starts = {sid: st for sid, st, _ in info['starts']}
    ins, flt = [], []
    for sid, v in vo.items():
        tk = v['take']
        a = max(0.0, tk['start'] - 0.12)
        b = tk['end'] + 0.3
        at = starts[sid] + LEAD - (tk['start'] - a)
        ins += ['-ss', f'{a:.3f}', '-t', f'{b - a:.3f}', '-i', str(ed / tk['file'])]
        n = len(flt)
        ms = int(round(at * 1000))
        flt.append(f'[{n}:a]aresample=48000,aformat=channel_layouts=mono,highpass=f=80,'
                   f'afade=t=in:d=0.04,afade=t=out:st={b - a - 0.08:.3f}:d=0.08,adelay={ms}[a{n}]')
    graph = ';'.join(flt) + ';' + ''.join(f'[a{i}]' for i in range(len(flt))) + \
        f'amix=inputs={len(flt)}:normalize=0,acompressor=threshold=-20dB:ratio=3:attack=5:release=120,' \
        f'loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000,apad,atrim=0:{total:.3f}[out]'
    out = ed / 'vo' / 'mix.m4a'
    sh('ffmpeg', '-y', '-loglevel', 'error', *ins, '-filter_complex', graph, '-map', '[out]',
       '-ac', '2', '-c:a', 'aac', '-b:a', '160k', str(out))
    return out, info


def render(ed, info, audio, out):
    total = info['total']
    with tempfile.TemporaryDirectory() as td:
        q = total / 4
        procs = [subprocess.Popen(['node', str(KIT / 'render.mjs'), 'video', f'{td}/p{i}.mp4', f'{i * q:.2f}', f'{min(total, (i + 1) * q):.2f}'],
                                  cwd=ed, env={**os.environ, 'PAGE': str(ed / 'index.html')}) for i in range(4)]
        if any(p.wait() for p in procs):
            sys.exit('render failed')
        Path(td, 'list.txt').write_text(''.join(f"file '{td}/p{i}.mp4'\n" for i in range(4)))
        out.parent.mkdir(parents=True, exist_ok=True)
        sh('ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', f'{td}/list.txt', '-i', str(audio),
           '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'copy', '-shortest', '-movflags', '+faststart', str(out))


def shorts(ed, info, video):
    spec_p = home(ed) / 'shorts.json'
    if not spec_p.exists():
        print('no shorts.json, skipping shorts'); return
    spec = json.loads(spec_p.read_text())
    starts = {sid: (st, d) for sid, st, d in info['starts']}
    ids = [sid for sid, _, _ in info['starts']]
    body = [i for i in ids if i not in ('cold', 'outro')]
    for k, p in enumerate(spec['parts']):
        sid = p.get('section') or (body[k] if k < len(body) else None)
        if sid not in starts:
            sys.exit(f"shorts.json part {p['n']}: add \"section\": one of {ids}")
        st, d = starts[sid]
        p['from'], p['to'] = round(st + 0.35, 2), round(st + d - 0.35, 2)
    spec['video'] = os.path.relpath(video, ed / 'vo')
    spec['outDir'] = os.path.relpath(home(ed) / 'renders' / 'shorts_vo', ed / 'vo')
    sp = ed / 'vo' / 'shorts_vo.json'
    sp.write_text(json.dumps(spec, indent=1))
    subprocess.run(['node', str(KIT / 'shorts.mjs'), str(sp)], check=True)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('cmd', choices=['script', 'build', 'clear'])
    ap.add_argument('edition')
    ap.add_argument('--render', action='store_true')
    ap.add_argument('--shorts', action='store_true')
    ap.add_argument('--model', default='base.en')
    ap.add_argument('--out', default='renders/vo_1080p.mp4')
    ap.add_argument('--captions', choices=['spoken', 'script'], default='spoken',
                    help='spoken: captions show what was actually said (default); script: keep the script wording')
    ap.add_argument('--keep-pauses', action='store_true', help="don't tighten long pauses")
    a = ap.parse_args()
    ed = Path(a.edition).resolve()

    if a.cmd == 'clear':
        patch_index(ed, False)
        (ed / 'vo' / 'vo.js').unlink(missing_ok=True)
        print('voiceover off: index.html is back on design timing'); return

    sections = node(ed, 'design')
    if a.cmd == 'script':
        print(json.dumps(dict(sections=[dict(id=s['id'], label=plain(s['label']), dur=s['dur'], lines=[plain(x) for _, x in s['cues']]) for s in sections]), indent=1))
        return

    files = find_takes(ed, sections)
    if not files:
        sys.exit(f'no takes in {ed / "vo" / "takes"}')
    print('cleaning takes …', flush=True)
    cleaned = clean_all(ed, files, a.keep_pauses)
    print(f'transcribing {len(files)} take(s) with {a.model} …', flush=True)
    takes = section_takes(ed, sections, cleaned, a.model)
    vo, report = plan(sections, takes, a.captions)
    if not vo:
        sys.exit('no usable takes')
    (ed / 'vo').mkdir(exist_ok=True)
    (ed / 'vo' / 'vo.js').write_text('// written by videos/_kit/vo.py — voiceover timing (delete with `vo.py clear`)\nwindow.VO = '
                                     + json.dumps(vo, indent=1) + ';\n')
    patch_index(ed, True)
    total = node(ed, 'info')['total']
    audio, info = mix(ed, vo, total)
    print(f'{"section":8} {"design":>7} {"voice":>7}  note')
    for sid, d, v, note in report:
        print(f'{sid:8} {d:7.1f} {("%.1f" % v) if v else "-":>7}  {note}')
    print(f'total {total:.1f} s · mix → {audio.relative_to(ed)}')
    if a.render or a.shorts:
        out = home(ed) / a.out
        print('rendering …', flush=True)
        render(ed, info, audio, out)
        print(f'video → {out.relative_to(home(ed))} ({probe_dur(out):.1f} s)')
        if a.shorts:
            shorts(ed, info, out)


if __name__ == '__main__':
    main()
