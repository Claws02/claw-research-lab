#!/usr/bin/env python3
"""Gate for a daily roundup edition. The scheduled run must pass every stage
before it publishes; a human run can use it the same way.

  python3 videos/_kit/check_edition.py text      videos/<edition> [--date YYYY-MM-DD] [--no-net]
  python3 videos/_kit/check_edition.py layout    videos/<edition>     # browser: overlap/overflow/errors + contact sheet
  python3 videos/_kit/check_edition.py render    videos/<edition>     # MP4 + shorts after rendering
  python3 videos/_kit/check_edition.py placement videos/<edition> [--text-ref origin/main]
        [--video-ref origin/videos/DATE] [--booth-ref origin/main | --no-booth]
  python3 videos/_kit/check_edition.py all       videos/<edition> ...  # text + layout + render

Prints PASS / WARN / FAIL lines and exits 1 if anything FAILs. WARN is for things
a human should glance at (e.g. a news site that refuses bots); it doesn't block.
"""
import argparse, datetime as dt, json, os, re, subprocess, sys, urllib.request, urllib.error
from zoneinfo import ZoneInfo

KIT = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(KIT))
EMPLOYER = re.compile(r"re:build|dronecore|drone dominance|counter[- ]?uas|\bc-uas\b", re.I)
HEDGE = re.compile(r"report|\bsays?\b|\bsaid\b|claim|alleg|according|not (independently )?verified|researcher|filing", re.I)
COLORS = {"amber", "sky", "coral", "mint"}
MON = "JAN FEB MAR APR MAY JUN JUL AUG SEP OCT NOV DEC".split()

results = []
def rec(level, name, msg=""):
    results.append((level, name, msg))
def ok(name, cond, msg="", level="FAIL"):
    rec("PASS" if cond else level, name, "" if cond else msg)
    return cond

def sh(cmd, cwd=None):
    p = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True)
    return p.returncode, p.stdout, p.stderr

def load_edition(ed):
    js = ("const fs=require('fs');const window={};eval(fs.readFileSync(process.argv[1],'utf8'));"
          "console.log(JSON.stringify(window.EDITION))")
    rc, out, err = sh(["node", "-e", js, os.path.join(ed, "stories.js")])
    if rc:
        raise SystemExit(f"FAIL stories.js does not load: {err.strip()[:300]}")
    return json.loads(out)

BOOTH_WORDS = 550   # ~15 minutes in the booth, retakes included

def booth_words(ed):
    """Words Caleb reads in the booth: every caption cue of every section (cold open,
    stories, outro), as booth.py publishes them. Browser-free: roundup.js only needs EDITION."""
    js = ("const fs=require('fs');const window={};eval(fs.readFileSync(process.argv[1]+'/stories.js','utf8'));"
          "eval(fs.readFileSync(process.argv[2],'utf8'));"
          "console.log(JSON.stringify(window.EP.sections.map(s=>s.cues.map(c=>String(c[1])))))")
    rc, out, err = sh(["node", "-e", js, ed, os.path.join(KIT, "roundup.js")])
    if rc:
        raise SystemExit(f"FAIL roundup.js does not build: {err.strip()[:300]}")
    plain = lambda t: re.sub(r"<[^>]+>", "", t.replace("*", ""))
    return sum(len(plain(c).split()) for sec in json.loads(out) for c in sec)

def info(ed):
    rc, out, err = sh(["node", os.path.join(KIT, "render.mjs"), "info"], cwd=ed)
    if rc:
        raise SystemExit(f"FAIL render.mjs info: {err.strip()[:300]}")
    return json.loads(out.strip().splitlines()[-1])

def nums(text):
    """number-ish tokens worth sourcing: 2+ digits, or with % / $ / decimal."""
    out = set()
    for m in re.finditer(r"\$?\d[\d,]*(?:\.\d+)?%?", text):
        t = m.group(0)
        core = re.sub(r"[$,%]", "", t)
        if len(re.sub(r"\D", "", core)) >= 2 or "%" in t or "." in core:
            out.add(core)
    return out

def norm(text):
    text = re.sub(r"(?<=\d),(?=\d{3})", "", text.replace("−", "-"))
    # "$275k" also counts as 275000, "$1.9B" as 1900000000, so either spelling matches
    mult = {"k": 10**3, "K": 10**3, "M": 10**6, "B": 10**9}
    extra = [str(int(round(float(m.group(1)) * mult[m.group(2)]))) for m in re.finditer(r"(\d+(?:\.\d+)?)\s?([kKMB])\b", text)]
    return text + " " + " ".join(extra)

def mmss(sec):
    sec = int(round(sec)); return f"{sec // 60}:{sec % 60:02d}"

# ---------------------------------------------------------------- text stage
def stage_text(ed, args):
    name = os.path.basename(os.path.normpath(ed))
    m = re.match(r"(\d{4}-\d{2}-\d{2})_tech-(24h|48h|72h|weekend)-roundup(?:-[a-z0-9-]+)?$", name)
    if not ok("folder name", m, f"{name} should be YYYY-MM-DD_tech-<24h|48h|72h|weekend>-roundup"):
        return None
    date, kind = dt.date.fromisoformat(m.group(1)), m.group(2)
    want = dt.date.fromisoformat(args.date) if args.date else dt.datetime.now(ZoneInfo("America/New_York")).date()
    ok("edition date is today (ET)", date == want, f"folder says {date}, today is {want}")

    brief = os.path.join(REPO, "briefs", name + ".md")   # a -test edition has its own -test brief
    files = {f: os.path.join(ed, f) for f in ["index.html", "stories.js", "shorts.json", "script.md", "publish.md", "verification.md"]}
    files["brief"] = brief
    for k, p in files.items():
        ok(f"file: {k}", os.path.isfile(p) and os.path.getsize(p) > 50, f"missing or empty: {os.path.relpath(p, REPO)}")
    if not all(os.path.isfile(p) for p in files.values()):
        return None
    txt = {k: open(p, encoding="utf-8").read() for k, p in files.items()}

    html = txt["index.html"]
    ok("index.html: no vo.js", "vo/vo.js" not in html, "new editions start silent: remove the vo/vo.js script tag")
    ok("index.html: uses the shared kit", "_kit/engine.js" in html and "_kit/roundup.js" in html and "stories.js" in html,
       "index.html must load stories.js, ../_kit/roundup.js, ../_kit/engine.js")
    ok("index.html: title has the date", f"{MON[date.month-1].title()} {date.day}" in html or "weekend" in html.lower(),
       "<title> should name the edition date, e.g. \"What's new in tech: Dec 8\"")

    E = load_edition(ed)
    for k in ["series", "window", "windowSay", "stories"]:
        ok(f"EDITION.{k}", E.get(k), f"EDITION.{k} missing")
    S = E.get("stories", [])
    n = len(S)
    ok("4–6 stories", 4 <= n <= 6, f"{n} stories")

    # window rule
    W = E.get("window", "").upper()
    wd = date.weekday()  # Mon=0
    end = f"{MON[date.month-1]} {date.day}"
    ok("window names the end date", end in W, f"window '{E.get('window')}' should contain '{end}'")
    if wd == 0:
        ok("Monday = the weekend", kind == "weekend" and "WEEKEND" in W, "Monday editions cover the weekend: folder *_tech-weekend-roundup, window 'THE WEEKEND · FRI … – MON …'")
    else:
        hrs = {"24h": "24 HOURS", "48h": "48 HOURS", "72h": "72 HOURS"}.get(kind)
        ok("window matches folder", hrs and hrs in W, f"folder says {kind}; window should say '{hrs}'")
        if kind in ("48h", "72h"):
            ok("widened window explained in brief", re.search(r"widen", txt["brief"], re.I), "brief frontmatter 'window:' must say why it was widened")
    ok("windowSay names the window", re.search(r"24 hours|48 hours|72 hours|weekend", E.get("windowSay", ""), re.I), "windowSay should say the window out loud")

    brief_n = norm(txt["brief"])
    pub = txt["publish.md"]
    total_dur = 0
    for i, s in enumerate(S, 1):
        tag = f"s{i}"
        miss = [k for k in ["short", "cat", "color", "dur", "hook", "date", "headline", "stats", "why", "watch", "label", "source", "cues"] if not s.get(k)]
        if not ok(f"{tag}: fields", not miss, f"missing {miss}"):
            continue
        dur = s["dur"]; total_dur += dur
        ok(f"{tag}: color", s["color"] in COLORS, f"color '{s['color']}' not in {sorted(COLORS)}")
        ok(f"{tag}: dur 40–120 s", 40 <= dur <= 120, f"dur {dur}")
        ok(f"{tag}: short ≤ 34 chars", len(s["short"]) <= 34, f"'{s['short']}' is {len(s['short'])} (cold-open list and outro)")
        ok(f"{tag}: headline ≤ 80 chars", len(s["headline"]) <= 80, f"{len(s['headline'])} chars; long headlines push into the stats row")
        ok(f"{tag}: 1–3 stats", 1 <= len(s["stats"]) <= 3, f"{len(s['stats'])} stats")
        ok(f"{tag}: hook ≤ 90 chars", len(s["hook"]) <= 90, f"{len(s['hook'])} chars (shorts intro card)")
        lab = s["label"]
        tags = re.findall(r"\[(fact|press|community(?:, unverified)?)\]", lab)
        ok(f"{tag}: label has [fact]/[press]/[community]", tags, f"label '{lab}' needs a lane tag")

        # cues
        cues = s["cues"]
        ts = [c[0] for c in cues]
        ok(f"{tag}: ≥ 4 cues", len(cues) >= 4, f"{len(cues)} cues")
        ok(f"{tag}: cue times ascending", ts == sorted(ts) and len(set(ts)) == len(ts), f"times {ts}")
        ok(f"{tag}: first cue ≤ 1 s", ts and ts[0] <= 1.0, f"first cue at {ts[:1]}")
        ok(f"{tag}: last cue ≥ 4 s before end", ts and ts[-1] <= dur - 4, f"last cue at {ts[-1]} of {dur}")
        gaps = [b - a for a, b in zip(ts, ts[1:])] or [0]
        ok(f"{tag}: cue gaps ≤ 14 s", max(gaps) <= 14, f"largest gap {max(gaps):.1f} s (captions sit on screen too long)")
        ok(f"{tag}: last caption holds ≤ 20 s", dur - ts[-1] <= 20, f"last cue holds {dur - ts[-1]:.1f} s; add a closing cue")
        for t, c in cues:
            plain = c.replace("*", "")
            ok(f"{tag}@{t}: caption ≤ 110 chars", len(plain) <= 110, f"{len(plain)}: {plain[:60]}…")
            ok(f"{tag}@{t}: at most one *highlight*", c.count("*") in (0, 2), f"{c.count('*') / 2:g} highlights (unpaired * or more than one): {plain[:60]}")
        for k in ["why", "watch", "quote"]:
            if s.get(k):
                ok(f"{tag}: {k}.t inside story", 0 < s[k]["t"] < dur - 4, f"{k}.t={s[k]['t']} dur={dur}")
        for st in s["stats"]:
            ok(f"{tag}: stat t inside story", 0 < st["t"] < dur - 4, f"stat '{st['big']}' t={st['t']}")
            ok(f"{tag}: stat '{st['big']}' ≤ 11 chars", len(st["big"]) <= 11, "big stat text overflows its card")

        # sourcing: every number on screen must be in the brief
        onscreen = " ".join([s["headline"], s["hook"]] + [c for _, c in cues] + [st["big"] + " " + st["small"] for st in s["stats"]]
                            + [s[k]["text"] for k in ["why", "watch", "quote"] if s.get(k)])
        missing = sorted(x for x in nums(norm(onscreen)) if x not in brief_n)
        ok(f"{tag}: numbers on screen are in the brief", not missing, f"not in brief: {missing}")
        if "fact" not in tags:
            ok(f"{tag}: unverified story is hedged", HEDGE.search(" ".join(c for _, c in cues)),
               "no [fact] tag, so the captions must attribute (\"reports say\", \"they say\", \"not verified\")")
        if s.get("quote"):
            ok(f"{tag}: community quote is labeled", any(t.startswith("community") for t in tags),
               "a 'People are saying' quote needs [community] in the label")
        for dom in re.findall(r"[a-z0-9-]+(?:\.[a-z0-9-]+)+", s["source"].lower()):
            ok(f"{tag}: source {dom} in publish.md", dom in pub.lower(), f"{dom} is on screen but has no link in publish.md Sources")

    ok("total length 5–8 min", 300 <= total_dur + 30 <= 480, f"stories total {total_dur} s")

    words = booth_words(ed)
    print(f"booth read: {words} words (cap {BOOTH_WORDS})")
    ok(f"booth read ≤ {BOOTH_WORDS} words (~15 min)", words <= BOOTH_WORDS,
       f"{words} words to record; cut a story or trim cues (4 stories × ~110 words fits)")

    # employer line
    hits = [(k, mm.group(0)) for k, t in txt.items() for mm in EMPLOYER.finditer(t)]
    ok("employer line", not hits, f"found {hits}")

    # brief
    b = txt["brief"]
    fm = re.match(r"---\n(.*?)\n---", b, re.S)
    ok("brief: frontmatter", fm and all(f"{k}:" in fm.group(1) for k in ["title", "date", "window", "tags", "rigor"]),
       "frontmatter needs title, date, window, tags, rigor")
    ok("brief: one section per story", len(re.findall(r"^## \d+\.", b, re.M)) == n, f"{len(re.findall(r'^## \d+\.', b, re.M))} '## N.' sections for {n} stories")
    ok("brief: Cut / not used section", re.search(r"^## Cut", b, re.M), "add '## Cut / not used'")
    ok("brief: sources-ran footer", "<sub>" in b and re.search(r"HN|Hacker News", b), "footer <sub> must say which sources ran")
    ok("brief: lane labels", "[fact]" in b or "[press]" in b, "no [fact]/[press] labels")

    # timeline-dependent checks
    I = info(ed)
    st = {sid: (start, d) for sid, start, d in I["starts"]}
    ok("rendered length 5–8 min", 300 <= I["total"] <= 480, f"{I['total']:.1f} s")

    # shorts.json
    try:
        J = json.loads(txt["shorts.json"])
    except Exception as e:
        ok("shorts.json parses", False, str(e)); J = None
    if J:
        P = J.get("parts", [])
        ok("shorts: one part per story", len(P) == n, f"{len(P)} parts, {n} stories")
        ok("shorts: video path", J.get("video") == "renders/roundup_1080p.mp4" and J.get("outDir") == "renders/shorts", "video/outDir must be renders/roundup_1080p.mp4 and renders/shorts")
        for i, p in enumerate(P, 1):
            sid = p.get("section", f"s{i}")
            if sid not in st:
                ok(f"part {i}: section", False, f"no section {sid}"); continue
            a, d = st[sid]
            ok(f"part {i}: numbering", p.get("n") == i and p.get("of") == n, f"n={p.get('n')} of={p.get('of')}")
            ok(f"part {i}: from/to match {sid}", abs(p["from"] - (a + 0.35)) < 0.06 and abs(p["to"] - (a + d - 0.35)) < 0.06,
               f"from/to {p['from']}/{p['to']}, want {a + 0.35:.2f}/{a + d - 0.35:.2f}")
            ok(f"part {i}: title/hook", p.get("title") and p.get("hook"), "title and hook required")
            if i <= n and p.get("title") and S[i - 1].get("short"):
                ok(f"part {i}: title = story short", p["title"] == S[i - 1]["short"], f"'{p['title']}' vs '{S[i-1]['short']}'", level="WARN")

    # script.md
    sc = txt["script.md"]
    rows = re.findall(r"^\|\s*(Open|Outro|\d+)\s*\|", sc, re.M)
    ok("script.md: Open, 1..N, Outro rows", rows == ["Open"] + [str(i) for i in range(1, n + 1)] + ["Outro"], f"rows {rows}")

    # publish.md
    for h in ["## Titles", "## Thumbnail", "## Description", "## Tags"]:
        ok(f"publish.md: {h}", h in pub, f"missing {h}")
    chap = re.findall(r"^(\d+:\d\d) ", pub, re.M)
    want_ch = [mmss(st[sid][0]) for sid, *_ in I["starts"]]
    close = len(chap) == len(want_ch) and all(abs(int(a.split(':')[0]) * 60 + int(a.split(':')[1]) - (int(b.split(':')[0]) * 60 + int(b.split(':')[1]))) <= 1 for a, b in zip(chap, want_ch))
    ok("publish.md: chapters match sections", close, f"chapters {chap}, want {want_ch}")
    ok("publish.md: first chapter 0:00", chap[:1] == ["0:00"], "YouTube needs the first chapter at 0:00")
    urls = sorted(set(re.findall(r"https?://[^\s)>\]]+", pub)))
    ok("publish.md: has source links", len(urls) >= n, f"{len(urls)} links for {n} stories")
    ok("publish.md: not-investment-advice line", ("investment" not in " ".join(c for s in S for _, c in s["cues"]).lower()) or "investment advice" in pub.lower(),
       "a story says 'not investment advice'; publish.md should too")
    if not args.no_net:
        for u in urls:
            code = fetch_status(u)
            if code is None or code == 404 or code == 410 or code >= 500:
                rec("FAIL", f"link {u[:70]}", f"status {code}")
            elif code >= 400:
                rec("WARN", f"link {u[:70]}", f"status {code} (site may refuse bots; open it once by hand)")
            else:
                rec("PASS", f"link {u[:70]}")

    # verification.md
    v = txt["verification.md"]
    ok("verification.md: sections", "## Checked directly" in v and "## Not verified" in v, "needs '## Checked directly' and '## Not verified'")
    return {"E": E, "info": I, "date": date}

def fetch_status(u):
    req = urllib.request.Request(u, method="GET", headers={"User-Agent": "Mozilla/5.0 (link check)"})
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            return r.status
    except urllib.error.HTTPError as e:
        return e.code
    except Exception:
        return None

# ---------------------------------------------------------------- layout stage
def stage_layout(ed, args):
    rc, out, err = sh(["node", os.path.join(KIT, "check_layout.mjs"), "1"], cwd=ed)
    try:
        R = json.loads(out)
    except Exception:
        ok("layout check ran", False, (err or out)[-400:]); return
    ok(f"layout: {R['checked']} frames, no overlap/overflow/page errors", R["ok"], "; ".join(R["problems"][:12]))
    # contact sheet for a human (or the model) to look at: each story at its busiest moments
    E = load_edition(ed); I = info(ed)
    starts = {sid: a for sid, a, _ in I["starts"]}
    ts = [round(starts["cold"] + 9, 2)]
    for i, s in enumerate(E["stories"], 1):
        a = starts[f"s{i}"]
        last_stat = max(st["t"] for st in s["stats"])
        ts += [round(a + last_stat + 2, 2)] + [round(a + s[k]["t"] + 3, 2) for k in ["quote", "watch"] if s.get(k)]
    ts.append(round(starts["outro"] + 8, 2))
    outd = os.path.join(ed, "renders", "check")
    os.makedirs(outd, exist_ok=True)
    for f in os.listdir(outd):
        if f.startswith("t"): os.remove(os.path.join(outd, f))
    rc, _, err = sh(["node", os.path.join(KIT, "render.mjs"), "stills", os.path.abspath(outd), ",".join(map(str, ts))], cwd=ed)
    if not ok("stills rendered", rc == 0, err[-300:]):
        return
    try:
        from PIL import Image
        fs = sorted(f for f in os.listdir(outd) if f.startswith("t") and f.endswith(".png"))
        cols, w, h = 3, 640, 360
        rows = (len(fs) + cols - 1) // cols
        sheet = Image.new("RGB", (cols * w, rows * h))
        for k, f in enumerate(fs):
            sheet.paste(Image.open(os.path.join(outd, f)).resize((w, h)), ((k % cols) * w, (k // cols) * h))
        p = os.path.join(outd, "contact.png"); sheet.save(p)
        rec("PASS", "contact sheet", "")
        print(f"LOOK  open and check by eye: {os.path.relpath(p, REPO)} ({len(fs)} frames)")
    except Exception as e:
        rec("WARN", "contact sheet", f"PIL failed: {e}")

# ---------------------------------------------------------------- render stage
def probe(p):
    rc, out, _ = sh(["ffprobe", "-v", "error", "-show_entries", "stream=codec_type,width,height,r_frame_rate,nb_frames:format=duration", "-of", "json", p])
    return json.loads(out) if rc == 0 else None

def stage_render(ed, args):
    E = load_edition(ed); I = info(ed); n = len(E["stories"])
    mp4 = os.path.join(ed, "renders", "roundup_1080p.mp4")
    pr = probe(mp4) if os.path.isfile(mp4) else None
    if ok("render: roundup_1080p.mp4 exists", pr, "missing or unreadable"):
        v = next((s for s in pr["streams"] if s["codec_type"] == "video"), {})
        a = any(s["codec_type"] == "audio" for s in pr["streams"])
        d = float(pr["format"]["duration"])
        ok("render: 1920×1080 @ 30 fps", (v.get("width"), v.get("height"), v.get("r_frame_rate")) == (1920, 1080, "30/1"), f"{v.get('width')}×{v.get('height')} {v.get('r_frame_rate')}")
        ok("render: length = timeline", abs(d - I["total"]) < 0.25, f"{d:.2f} s vs timeline {I['total']:.2f} s")
        ok("render: frame count = length × 30", abs(int(v.get("nb_frames", 0)) - round(d * 30)) <= 2, f"{v.get('nb_frames')} frames for {d:.2f} s (a part dropped or doubled)")
        ok("render: has an audio track", a, "concat step must add the silent audio track (platforms reject video-only)")
    J = json.load(open(os.path.join(ed, "shorts.json")))
    intro = J.get("introSec", 4)
    for p in J["parts"]:
        f = os.path.join(ed, "renders", "shorts", f"part{p['n']:02d}.mp4")
        pr = probe(f) if os.path.isfile(f) else None
        if not ok(f"short part{p['n']:02d} exists", pr, "missing"):
            continue
        v = next((s for s in pr["streams"] if s["codec_type"] == "video"), {})
        d = float(pr["format"]["duration"])
        ok(f"short part{p['n']:02d}: 1080×1920", (v.get("width"), v.get("height")) == (1080, 1920), f"{v.get('width')}×{v.get('height')}")
        ok(f"short part{p['n']:02d}: length", abs(d - (intro + p["to"] - p["from"])) < 1.5, f"{d:.1f} s, want ≈ {intro + p['to'] - p['from']:.1f}")
        if d > 60:
            rec("WARN", f"short part{p['n']:02d}: {d:.0f} s", "over 60 s; fine where Shorts allow up to 3 min")
    extra = [f for f in os.listdir(os.path.join(ed, "renders", "shorts")) if f.endswith(".mp4") and not re.match(r"part\d\d\.mp4$", f)] if os.path.isdir(os.path.join(ed, "renders", "shorts")) else []
    ok("no full vertical / stray renders", not extra, f"unexpected: {extra}")

# ---------------------------------------------------------------- placement stage
def stage_placement(ed, args):
    rel = os.path.relpath(os.path.abspath(ed), REPO)
    name = os.path.basename(os.path.normpath(ed))
    date = name[:10]
    sh(["git", "fetch", "-q", "origin"], cwd=REPO)
    text_ref = args.text_ref or "origin/main"
    video_ref = args.video_ref or f"origin/videos/{date}"
    brief = f"briefs/{name}.md"
    for f in ["stories.js", "index.html", "shorts.json", "script.md", "publish.md", "verification.md"]:
        rc, _, _ = sh(["git", "cat-file", "-e", f"{text_ref}:{rel}/{f}"], cwd=REPO)
        ok(f"{text_ref} has {f}", rc == 0, "not pushed")
    rc, _, _ = sh(["git", "cat-file", "-e", f"{text_ref}:{brief}"], cwd=REPO)
    ok(f"{text_ref} has the brief", rc == 0, f"{brief} not pushed")
    rc, out, _ = sh(["git", "ls-tree", "-r", "--name-only", text_ref, "--", f"{rel}/renders"], cwd=REPO)
    if text_ref != video_ref:   # test/review runs keep both on one branch
        ok(f"{text_ref} has no MP4s", not out.strip(), "renders belong on the videos/ branch only")
    rc, out, _ = sh(["git", "ls-tree", "-r", "--name-only", video_ref, "--", f"{rel}/renders"], cwd=REPO)
    mp4s = [l for l in out.split() if l.endswith(".mp4")]
    n = len(load_edition(ed)["stories"])
    ok(f"{video_ref} has the 1080p + {n} shorts", rc == 0 and f"{rel}/renders/roundup_1080p.mp4" in mp4s and len(mp4s) == n + 1, f"found {len(mp4s)} MP4s on {video_ref}")
    # local copy must match what was pushed
    rc, out, _ = sh(["git", "diff", "--stat", text_ref, "--", rel, brief], cwd=REPO)
    ok("pushed text = local text", not out.strip(), f"local edits not pushed:\n{out.strip()[:300]}")
    if args.no_booth:
        rec("WARN", "booth", "skipped (--no-booth)")
        return
    booth = os.path.abspath(args.booth)
    bref = args.booth_ref or "origin/main"
    sh(["git", "fetch", "-q", "origin"], cwd=booth)
    rc, _, _ = sh(["git", "cat-file", "-e", f"{bref}:editions/{name}/edition.json"], cwd=booth)
    ok("booth has the edition", rc == 0, f"editions/{name}/edition.json not on {bref} in {booth}")
    rc, out, _ = sh(["git", "show", f"{bref}:editions.json"], cwd=booth)
    ok("booth index lists it", rc == 0 and name in out, "editions.json doesn't list the edition")
    if rc == 0:
        ids = [e.get("id", "") if isinstance(e, dict) else str(e) for e in (json.loads(out).get("editions", []) if out.strip().startswith("{") else json.loads(out))]
        today = dt.date.fromisoformat(date)
        old = [i for i in ids if re.match(r"\d{4}-\d{2}-\d{2}", i) and (today - dt.date.fromisoformat(i[:10])).days > 7]
        ok("booth: editions older than 7 days retired", not old, f"retire: {old}")

# ---------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("stage", choices=["text", "layout", "render", "placement", "all"])
    ap.add_argument("edition")
    ap.add_argument("--date"); ap.add_argument("--no-net", action="store_true")
    ap.add_argument("--text-ref"); ap.add_argument("--video-ref"); ap.add_argument("--booth-ref")
    ap.add_argument("--booth", default=os.path.join(REPO, "..", "claw-voiceover-booth")); ap.add_argument("--no-booth", action="store_true")
    ap.add_argument("--verdict", action="store_true",
                    help="also write <edition>/check.md: first line 'pass' or 'fail: <n> fail', then every non-PASS line")
    args = ap.parse_args()
    ed = os.path.abspath(args.edition)
    stages = ["text", "layout", "render"] if args.stage == "all" else [args.stage]
    for s in stages:
        print(f"== {s}")
        before = len(results)
        r = globals()[f"stage_{s}"](ed, args)
        for lvl, name, msg in results[before:]:
            if lvl != "PASS":
                print(f"{lvl}  {name}: {msg}")
        if s == "text" and r is None:
            break
    fails = sum(1 for r in results if r[0] == "FAIL"); warns = sum(1 for r in results if r[0] == "WARN")
    passes = sum(1 for r in results if r[0] == "PASS")
    print(f"\n{'FAILED' if fails else 'PASSED'}: {passes} pass, {warns} warn, {fails} fail")
    if args.verdict:
        # Status on disk: anyone (phone, GitHub, a later session) can read the gate result from the edition folder.
        lines = [f"fail: {fails} fail" if fails else "pass", "",
                 f"`check_edition.py {args.stage}` · {dt.datetime.now(ZoneInfo('America/New_York')):%Y-%m-%d %H:%M %Z} · "
                 f"{passes} pass, {warns} warn, {fails} fail", ""]
        lines += [f"- {lvl} {name}: {msg}" for lvl, name, msg in results if lvl != "PASS"] or ["- no FAIL or WARN lines"]
        with open(os.path.join(ed, "check.md"), "w", encoding="utf-8") as f:
            f.write("\n".join(lines) + "\n")
    sys.exit(1 if fails else 0)

if __name__ == "__main__":
    main()
