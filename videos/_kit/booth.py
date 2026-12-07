#!/usr/bin/env python3
"""Voiceover booth bridge (github.com/claws02/claw-voiceover-booth, a public GitHub Pages site).

  python3 booth.py publish <edition> [--booth DIR]   720p silent video + script → booth repo (then commit/push it)
  python3 booth.py pull    <edition>                 takes from the vo-inbox branch → <edition>/vo/takes/
  python3 booth.py retire  <edition> [--booth DIR]   drop an edition from the booth once its voiced cut is safe here
  python3 booth.py list    [--booth DIR]

<edition> is the edition folder (videos/YYYY-MM-DD_slug, or an episode's animations/ folder).
Its booth id is the folder name (the episode folder's name for animations/).
The phone commits each take to this repo's `vo-inbox` branch at vo-inbox/<id>/<section>.<ext>.
Default --booth: ../claw-voiceover-booth next to this repo.
"""
import argparse, json, os, re, shutil, subprocess, sys
from pathlib import Path

KIT = Path(__file__).resolve().parent
REPO = KIT.parents[1]
XF = 0.35
INBOX = 'vo-inbox'


def sh(*a, cwd=None):
    return subprocess.run(a, check=True, text=True, capture_output=True, cwd=cwd).stdout


def node(ed, *args):
    return json.loads(subprocess.run(['node', str(KIT / 'render.mjs'), *args], cwd=ed, check=True, text=True,
                                     capture_output=True, env={**os.environ, 'PAGE': str(ed / 'index.html')}).stdout)


def ed_id(ed):
    return ed.parent.name if ed.name == 'animations' else ed.name


def home(ed):
    return ed.parent if ed.name == 'animations' else ed


def plain(t):
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', str(t).replace('*', ''))).strip()


def manifest(booth):
    p = booth / 'editions.json'
    return json.loads(p.read_text()) if p.exists() else []


def save_manifest(booth, m):
    m.sort(key=lambda e: (e.get('date', ''), e['id']), reverse=True)
    (booth / 'editions.json').write_text(json.dumps(m, indent=1, ensure_ascii=False) + '\n')


def publish(ed, booth):
    eid = ed_id(ed)
    secs = node(ed, 'design')
    meta = node(ed, 'meta')
    renders = sorted(p for p in (home(ed) / 'renders').glob('*_1080p.mp4') if not p.name.startswith('vo_'))
    if not renders:
        sys.exit(f'no renders/*_1080p.mp4 in {home(ed)}: render the edition first')
    t, out = 0.0, []
    for i, s in enumerate(secs):                      # design timing = what the silent video shows
        out.append(dict(id=s['id'], label=plain(s['label']), start=round(t, 2), dur=s['dur'],
                        lines=[[c[0], plain(c[1])] for c in s['cues']]))
        t += s['dur'] - (XF if i < len(secs) - 1 else 0)
    date = eid[:10] if re.match(r'\d{4}-\d{2}-\d{2}', eid) else ''
    d = booth / 'editions' / eid
    d.mkdir(parents=True, exist_ok=True)
    sh('ffmpeg', '-y', '-loglevel', 'error', '-i', str(renders[0]), '-vf', 'scale=-2:720', '-c:v', 'libx264',
       '-crf', '30', '-preset', 'slow', '-tune', 'stillimage', '-g', '90', '-keyint_min', '90', '-sc_threshold', '0', '-pix_fmt', 'yuv420p', '-an', '-movflags', '+faststart', str(d / 'video.mp4'))
    title = meta['title'] or eid
    ed_doc = dict(id=eid, title=title, date=date, window=meta.get('window', ''), video='video.mp4',
                  total=round(t, 2), sections=out)
    (d / 'edition.json').write_text(json.dumps(ed_doc, indent=1, ensure_ascii=False) + '\n')
    m = [e for e in manifest(booth) if e['id'] != eid]
    m.append(dict(id=eid, title=title, date=date, window=ed_doc['window'], sections=len(out), total=ed_doc['total']))
    save_manifest(booth, m)
    mb = (d / 'video.mp4').stat().st_size / 1e6
    print(f'published {eid}: {len(out)} sections, {t:.0f} s, video {mb:.1f} MB → {d.relative_to(booth)}')
    print(f'next: cd {booth} && git add -A && git commit -m "Add {eid}" && git push')


def pull(ed):
    eid = ed_id(ed)
    sh('git', 'fetch', '-q', 'origin', INBOX, cwd=REPO)
    names = [n for n in sh('git', 'ls-tree', '--name-only', 'FETCH_HEAD', f'{INBOX}/{eid}/', cwd=REPO).split() if n]
    if not names:
        sys.exit(f'no takes for {eid} on the {INBOX} branch yet')
    td = ed / 'vo' / 'takes'
    td.mkdir(parents=True, exist_ok=True)
    for n in names:
        f = Path(n)
        for old in td.glob(f.stem + '.*'):           # one take per section: newest format wins
            old.unlink()
        data = subprocess.run(['git', 'show', f'FETCH_HEAD:{n}'], cwd=REPO, check=True, capture_output=True).stdout
        (td / f.name).write_bytes(data)
        print(f'  {f.name:24} {len(data) / 1e3:8.0f} KB')
    print(f'{len(names)} take(s) → {td.relative_to(REPO)}. Next: python3 videos/_kit/vo.py build {ed.relative_to(REPO)} --render --shorts')


def retire(ed_or_id, booth):
    eid = ed_id(Path(ed_or_id).resolve()) if Path(ed_or_id).exists() else ed_or_id
    shutil.rmtree(booth / 'editions' / eid, ignore_errors=True)
    save_manifest(booth, [e for e in manifest(booth) if e['id'] != eid])
    print(f'retired {eid} from the booth (commit + push the booth repo)')


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('cmd', choices=['publish', 'pull', 'retire', 'list'])
    ap.add_argument('edition', nargs='?')
    ap.add_argument('--booth', default=str(REPO.parent / 'claw-voiceover-booth'))
    a = ap.parse_args()
    booth = Path(a.booth).resolve()
    if a.cmd == 'list':
        for e in manifest(booth):
            print(f"{e['id']:45} {e['sections']:3} sections  {e['total']:6.0f} s  {e['title']}")
        return
    if not a.edition:
        sys.exit('which edition?')
    if a.cmd == 'retire':
        return retire(a.edition, booth)
    ed = Path(a.edition).resolve()
    if a.cmd == 'publish':
        if not (booth / 'index.html').exists():
            sys.exit(f'booth repo not found at {booth} (clone github.com/claws02/claw-voiceover-booth there)')
        publish(ed, booth)
    else:
        pull(ed)


if __name__ == '__main__':
    main()
