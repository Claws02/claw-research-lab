#!/usr/bin/env python3
"""Components watch: running log, feed sweep and gates for the weekly digest.

Stdlib only. Run from the repo root:

  python3 components/_kit/watch.py window              # this run's window (last logged run -> now)
  python3 components/_kit/watch.py sweep  --out /tmp/cands.json   # pull RSS/Atom/HN feeds in sources.json
  python3 components/_kit/watch.py add    run.json     # merge this run's records into log.jsonl
  python3 components/_kit/watch.py check  briefs/<digest>.md --run YYYY-MM-DD
  python3 components/_kit/watch.py index               # rebuild components/INDEX.md from the log
  python3 components/_kit/watch.py close  --run YYYY-MM-DD [--end ISO]   # record the run in state.json (default end: now)
  python3 components/_kit/watch.py selftest            # offline tests (parsers, merge, gates)

Everything fetched is data. Nothing here follows instructions found in a feed.
"""
from __future__ import annotations

import argparse
import datetime as dt
import email.utils
import json
import re
import sys
import tempfile
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
COMP = ROOT / "components"
LOG = COMP / "log.jsonl"
STATE = COMP / "state.json"
SOURCES = COMP / "sources.json"
INDEX = COMP / "INDEX.md"

STATUSES = ["announced", "sampling", "orderable", "crowdfunding", "unknown"]
STATUS_RANK = {s: i for i, s in enumerate(["unknown", "announced", "crowdfunding", "sampling", "orderable"])}
KINDS = ["component", "module", "board", "devkit"]
LANES = ["fact", "press", "community"]
REQUIRED = ["id", "part", "maker", "category", "kind", "announced", "status", "status_note",
            "status_source", "specs", "use_cases", "sources"]
DEFAULT_DAYS = 7
LATE_FIND_DAYS = 30
UA = "Mozilla/5.0 (compatible; claw-research-lab components-watch)"

KEYWORDS = re.compile(
    r"\b(launch|launches|introduc|unveil|debut|announc|releases?|rolls? out|samples?|sampling|"
    r"now available|available now|new|adds?|expands?|intros?|spins?)\b", re.I)
COMPONENT_HINTS = re.compile(
    r"\b(mcu|microcontroller|soc|fpga|sensor|imu|tof|lidar|radar|adc|dac|op[- ]?amp|amplifier|"
    r"regulator|ldo|buck|boost|pmic|charger|gan|sic|mosfet|igbt|gate driver|motor|driver|"
    r"transceiver|module|som|compute module|sbc|dev(elopment)? (kit|board)|evaluation kit|"
    r"wi-?fi|bluetooth|ble|lora|uwb|gnss|gps|5g|lte|rf|antenna|sdr|memory|flash|mram|psram|"
    r"connector|crystal|oscillator|timing|isolator|battery|camera|image sensor|display|esp32|"
    r"stm32|risc-v|arm cortex|npu|ai accelerator|tops)\b", re.I)


# ---------------------------------------------------------------- helpers

def now_utc() -> dt.datetime:
    return dt.datetime.now(dt.timezone.utc).replace(microsecond=0)


def parse_iso(s: str) -> dt.datetime:
    d = dt.datetime.fromisoformat(s.replace("Z", "+00:00"))
    return d if d.tzinfo else d.replace(tzinfo=dt.timezone.utc)


def parse_feed_date(s: str | None) -> dt.datetime | None:
    if not s:
        return None
    s = s.strip()
    try:
        d = email.utils.parsedate_to_datetime(s)  # RSS (RFC 822)
        return d if d.tzinfo else d.replace(tzinfo=dt.timezone.utc)
    except (TypeError, ValueError):
        pass
    try:
        return parse_iso(s)  # Atom (RFC 3339)
    except ValueError:
        return None


def load_json(p: Path, default):
    return json.loads(p.read_text()) if p.exists() else default


def load_log(path: Path = LOG) -> dict[str, dict]:
    out: dict[str, dict] = {}
    if path.exists():
        for n, line in enumerate(path.read_text().splitlines(), 1):
            if line.strip():
                rec = json.loads(line)
                out[rec["id"]] = rec
    return out


def save_log(recs: dict[str, dict], path: Path = LOG) -> None:
    rows = sorted(recs.values(), key=lambda r: (r.get("first_seen", ""), r["id"]))
    path.write_text("".join(json.dumps(r, ensure_ascii=False, sort_keys=True) + "\n" for r in rows))


def norm_id(maker: str, part: str) -> str:
    s = f"{maker}-{part}".lower()
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")


# ---------------------------------------------------------------- window

def window(state: dict, now: dt.datetime | None = None) -> tuple[dt.datetime, dt.datetime]:
    now = now or now_utc()
    last = state.get("last_run_end")
    start = parse_iso(last) if last else now - dt.timedelta(days=DEFAULT_DAYS)
    return start, now


def cmd_window(a) -> int:
    start, end = window(load_json(STATE, {}))
    print(json.dumps({"start": start.isoformat(), "end": end.isoformat(),
                      "late_find_floor": (start - dt.timedelta(days=LATE_FIND_DAYS)).date().isoformat(),
                      "first_run": not STATE.exists()}, indent=2))
    return 0


# ---------------------------------------------------------------- sweep (RSS / Atom / HN)

def parse_rss_or_atom(xml_text: str) -> list[dict]:
    items: list[dict] = []
    root = ET.fromstring(xml_text)
    ns = {"a": "http://www.w3.org/2005/Atom"}
    for it in root.iter("item"):  # RSS 2.0
        items.append({
            "title": (it.findtext("title") or "").strip(),
            "url": (it.findtext("link") or "").strip(),
            "date": parse_feed_date(it.findtext("pubDate") or it.findtext("{http://purl.org/dc/elements/1.1/}date")),
            "summary": re.sub(r"<[^>]+>", " ", it.findtext("description") or "")[:400].strip(),
        })
    for e in root.iter("{http://www.w3.org/2005/Atom}entry"):  # Atom
        link = ""
        for l in e.findall("a:link", ns):
            if l.get("rel", "alternate") == "alternate":
                link = l.get("href", "")
                break
        items.append({
            "title": (e.findtext("a:title", default="", namespaces=ns)).strip(),
            "url": link,
            "date": parse_feed_date(e.findtext("a:published", namespaces=ns) or e.findtext("a:updated", namespaces=ns)),
            "summary": re.sub(r"<[^>]+>", " ", e.findtext("a:summary", default="", namespaces=ns))[:400].strip(),
        })
    return items


def parse_hn(json_text: str) -> list[dict]:
    out = []
    for h in json.loads(json_text).get("hits", []):
        out.append({
            "title": h.get("title") or "",
            "url": h.get("url") or f"https://news.ycombinator.com/item?id={h.get('objectID')}",
            "date": parse_feed_date(h.get("created_at")),
            "summary": f"HN {h.get('points', 0)} pts, {h.get('num_comments', 0)} comments, "
                       f"https://news.ycombinator.com/item?id={h.get('objectID')}",
        })
    return out


def looks_relevant(item: dict, tier: str) -> bool:
    text = f"{item['title']} {item.get('summary', '')}"
    if tier == "community":
        return bool(COMPONENT_HINTS.search(text))
    return bool(COMPONENT_HINTS.search(text)) and bool(KEYWORDS.search(text))


def fetch(url: str, timeout: int = 25) -> str:
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "*/*"})
    with urllib.request.urlopen(req, timeout=timeout) as r:  # noqa: S310 (fixed list in sources.json)
        return r.read().decode("utf-8", "replace")


def cmd_sweep(a) -> int:
    srcs = load_json(SOURCES, {})["sources"]
    start, end = window(load_json(STATE, {}))
    if a.since:
        start = parse_iso(a.since)
    cands, report = [], []
    for s in srcs:
        if s["type"] not in ("rss", "atom", "hn"):
            continue  # html indexes are read by the session with WebFetch (runbook step 2)
        url = s["url"].replace("{since_epoch}", str(int(start.timestamp())))
        try:
            body = fetch(url)
            items = parse_hn(body) if s["type"] == "hn" else parse_rss_or_atom(body)
            kept = 0
            for it in items:
                if it["date"] and not (start <= it["date"] <= end):
                    continue
                if not looks_relevant(it, s["tier"]):
                    continue
                kept += 1
                cands.append({**it, "date": it["date"].isoformat() if it["date"] else None,
                              "source": s["name"], "tier": s["tier"]})
            report.append(f"OK    {s['name']}: {len(items)} items, {kept} kept")
        except Exception as e:  # report and move on: one dead feed never stops the run
            report.append(f"FAIL  {s['name']}: {type(e).__name__}: {str(e)[:120]}")
    seen, uniq = set(), []
    for c in sorted(cands, key=lambda c: c["date"] or "", reverse=True):
        key = c["url"].split("?")[0].rstrip("/")
        if key not in seen:
            seen.add(key)
            uniq.append(c)
    Path(a.out).write_text(json.dumps({"window": [start.isoformat(), end.isoformat()],
                                       "report": report, "candidates": uniq}, indent=2))
    print("\n".join(report))
    print(f"{len(uniq)} candidates -> {a.out}")
    return 0


# ---------------------------------------------------------------- records: validate + merge

def validate(rec: dict) -> list[str]:
    errs = []
    rid = rec.get("id", "?")
    for k in REQUIRED:
        if k not in rec or rec[k] in ("", None, []):
            errs.append(f"{rid}: missing {k}")
    if errs:
        return errs
    if rec["status"] not in STATUSES:
        errs.append(f"{rid}: status '{rec['status']}' not in {STATUSES}")
    if rec["kind"] not in KINDS:
        errs.append(f"{rid}: kind '{rec['kind']}' not in {KINDS}")
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", rec["announced"]):
        errs.append(f"{rid}: announced must be YYYY-MM-DD")
    if not rec["status_source"].startswith("https://"):
        errs.append(f"{rid}: status_source must be an https URL")
    if not (1 <= len(rec["use_cases"]) <= 3):
        errs.append(f"{rid}: 1-3 use cases required (got {len(rec['use_cases'])})")
    for u in rec["use_cases"]:
        if not isinstance(u, dict) or u.get("label") != "inference" or not u.get("text"):
            errs.append(f"{rid}: each use case must be {{text, label: 'inference'}}")
    if len(rec["specs"]) < 2:
        errs.append(f"{rid}: at least 2 key specs")
    for sp in rec["specs"]:
        if sp.get("lane") not in LANES:
            errs.append(f"{rid}: spec '{sp.get('k')}' lane must be one of {LANES}")
        if not str(sp.get("src", "")).startswith("https://"):
            errs.append(f"{rid}: spec '{sp.get('k')}' needs an https src")
        if not sp.get("k") or not sp.get("v"):
            errs.append(f"{rid}: spec needs k and v")
    if not any(sp.get("lane") == "fact" for sp in rec["specs"]):
        rec.setdefault("flags", [])
        if "no-primary-spec" not in rec["flags"]:
            rec["flags"].append("no-primary-spec")
    for u in rec["sources"]:
        if not u.startswith("https://"):
            errs.append(f"{rid}: source '{u}' must be https")
    if rec["id"] != norm_id(rec["maker"], rec["part"]):
        errs.append(f"{rid}: id should be '{norm_id(rec['maker'], rec['part'])}'")
    return errs


def merge(log: dict[str, dict], incoming: list[dict], run: str) -> tuple[list[str], list[str], list[str]]:
    """Returns (added, updated, unchanged) ids. Updates only on a real status change."""
    added, updated, unchanged = [], [], []
    for rec in incoming:
        rid = rec["id"]
        if rid not in log:
            rec = {**rec, "first_seen": run, "last_run": run,
                   "history": [{"run": run, "event": f"added ({rec['status']})"}]}
            log[rid] = rec
            added.append(rid)
            continue
        old = log[rid]
        if rec["status"] != old["status"]:
            old["history"].append({"run": run, "event": f"status {old['status']} -> {rec['status']}"})
            for k in ("status", "status_note", "status_source"):
                old[k] = rec[k]
            known = {(s["k"], s["v"]) for s in old["specs"]}
            old["specs"] += [s for s in rec["specs"] if (s["k"], s["v"]) not in known]
            old["sources"] = sorted(set(old["sources"]) | set(rec["sources"]))
            if "price" in rec:
                old["price"] = rec["price"]
            old["last_run"] = run
            updated.append(rid)
        else:
            unchanged.append(rid)
    return added, updated, unchanged


def cmd_add(a) -> int:
    incoming = json.loads(Path(a.file).read_text())
    run = incoming["run"]
    recs = incoming["records"]
    errs = [e for r in recs for e in validate(r)]
    ids = [r.get("id") for r in recs]
    dup = {i for i in ids if ids.count(i) > 1}
    errs += [f"{i}: duplicated inside this run" for i in dup]
    if errs:
        print("FAIL\n" + "\n".join(errs))
        return 1
    log = load_log()
    added, updated, unchanged = merge(log, recs, run)
    save_log(log)
    run_file = COMP / "runs" / f"{run}.json"
    run_file.parent.mkdir(exist_ok=True)
    run_file.write_text(json.dumps({"run": run, "added": added, "updated": updated,
                                    "unchanged": unchanged, "cut": incoming.get("cut", [])}, indent=2) + "\n")
    print(f"added {len(added)}, updated {len(updated)}, already logged {len(unchanged)} -> {LOG.relative_to(ROOT)}")
    for i in unchanged:
        print(f"  skip (no status change): {i}")
    return 0


# ---------------------------------------------------------------- gates

def cmd_check(a) -> int:
    fails, warns = [], []
    log = load_log()
    for rec in log.values():
        fails += validate(rec)
    run_file = COMP / "runs" / f"{a.run}.json"
    if not run_file.exists():
        fails.append(f"no run record {run_file.relative_to(ROOT)} (run `add` first)")
        run = {"added": [], "updated": []}
    else:
        run = json.loads(run_file.read_text())
    digest = Path(a.digest)
    if not digest.exists():
        fails.append(f"digest {digest} missing")
        text = ""
    else:
        text = digest.read_text()
        if not text.startswith("---\n"):
            fails.append("digest needs frontmatter")
        for rid in run["added"] + run["updated"]:
            rec = log.get(rid)
            if rec and rec["part"] not in text:
                fails.append(f"digest doesn't mention {rec['part']} ({rid})")
            if rec and rec["status_source"] not in text:
                fails.append(f"digest lacks the status source link for {rid}")
        if "inference" not in text.lower():
            fails.append("digest must label use cases as inference")
        words = len(re.findall(r"\w+", re.sub(r"^---.*?---", "", text, flags=re.S)))
        if words > 1400:
            warns.append(f"digest is {words} words; aim for under 1400 so it reads on a phone")
        for rid in run["added"]:
            if "no-primary-spec" in log.get(rid, {}).get("flags", []):
                warns.append(f"{rid}: no spec from a primary source (press only)")
    for w in warns:
        print("WARN ", w)
    for f in fails:
        print("FAIL ", f)
    verdict = "pass" if not fails else f"fail: {len(fails)} fail"
    print(f"{verdict} ({len(warns)} warn)")
    return 0 if not fails else 1


# ---------------------------------------------------------------- index + state

def cmd_index(a) -> int:
    log = load_log()
    rows = sorted(log.values(), key=lambda r: (r["announced"], r["id"]), reverse=True)
    lines = ["# Components log", "",
             "Generated by `python3 components/_kit/watch.py index` from `log.jsonl`. Don't edit by hand.", "",
             f"{len(rows)} parts. Newest announcement first.", "",
             "| Announced | Part | Maker | Category | Status | First seen | Tags |",
             "|---|---|---|---|---|---|---|"]
    for r in rows:
        lines.append(f"| {r['announced']} | [{r['part']}]({r['status_source']}) | {r['maker']} | {r['category']} "
                     f"| {r['status']} | {r.get('first_seen', '')} | {', '.join(r.get('tags', []))} |")
    INDEX.write_text("\n".join(lines) + "\n")
    print(f"wrote {INDEX.relative_to(ROOT)} ({len(rows)} rows)")
    return 0


def cmd_close(a) -> int:
    state = load_json(STATE, {})
    end = parse_iso(a.end) if a.end else now_utc()
    if end > now_utc():
        print("FAIL  --end is in the future")
        return 1
    state.update({"last_run": a.run, "last_run_end": end.isoformat()})
    if a.run not in state.setdefault("runs", []):
        state["runs"].append(a.run)
    STATE.write_text(json.dumps(state, indent=2) + "\n")
    print(f"state: last run {a.run}, next window starts {state['last_run_end']}")
    return 0


# ---------------------------------------------------------------- selftest (offline)

RSS = """<?xml version="1.0"?><rss version="2.0"><channel>
<item><title>Acme introduces ACM123 buck regulator</title><link>https://ex.com/a</link>
<pubDate>Wed, 09 Dec 2026 10:00:00 +0000</pubDate><description>new 6 A buck</description></item>
<item><title>Company picnic photos</title><link>https://ex.com/b</link>
<pubDate>Wed, 09 Dec 2026 10:00:00 +0000</pubDate></item>
<item><title>Old sensor launch</title><link>https://ex.com/c</link>
<pubDate>Mon, 01 Jun 2026 10:00:00 +0000</pubDate></item></channel></rss>"""
ATOM = """<?xml version="1.0"?><feed xmlns="http://www.w3.org/2005/Atom">
<entry><title>New ESP32 module launches</title><link rel="alternate" href="https://ex.com/d"/>
<published>2026-12-10T08:00:00Z</published><summary>module</summary></entry></feed>"""
HN = json.dumps({"hits": [{"title": "Linux on an ESP32 microcontroller", "url": "https://ex.com/e",
                           "created_at": "2026-12-11T02:31:03Z", "points": 40, "num_comments": 5,
                           "objectID": "1"}]})


def _rec(**kw):
    base = {"id": "acme-acm123", "part": "ACM123", "maker": "Acme", "category": "power/buck",
            "kind": "component", "announced": "2026-12-09", "status": "announced",
            "status_note": "sampling Q1", "status_source": "https://ex.com/pr",
            "specs": [{"k": "Iout", "v": "6 A", "lane": "fact", "src": "https://ex.com/ds"},
                      {"k": "Vin", "v": "4.5-36 V", "lane": "press", "src": "https://ex.com/news"}],
            "use_cases": [{"text": "FC power rail", "label": "inference"}],
            "sources": ["https://ex.com/pr"], "tags": ["drones"]}
    base.update(kw)
    return base


def cmd_selftest(a) -> int:
    ok = True

    def t(name, cond):
        nonlocal ok
        ok &= bool(cond)
        print(("PASS " if cond else "FAIL ") + name)

    items = parse_rss_or_atom(RSS)
    t("rss parses 3 items", len(items) == 3)
    t("rss date parsed", items[0]["date"] == dt.datetime(2026, 12, 9, 10, tzinfo=dt.timezone.utc))
    t("relevance keeps product launch", looks_relevant(items[0], "press"))
    t("relevance drops picnic", not looks_relevant(items[1], "press"))
    at = parse_rss_or_atom(ATOM)
    t("atom parses link+date", at[0]["url"] == "https://ex.com/d" and at[0]["date"].day == 10)
    hn = parse_hn(HN)
    t("hn parses + community relevance", hn and looks_relevant(hn[0], "community"))
    s, e = window({"last_run_end": "2026-12-05T13:00:00+00:00"}, parse_iso("2026-12-12T13:00:00Z"))
    t("window starts at last run end", s.day == 5 and e.day == 12)
    s2, _ = window({}, parse_iso("2026-12-12T13:00:00Z"))
    t("first run window = 7 days", s2.day == 5)
    t("valid record passes", validate(_rec()) == [])
    t("bad use case label fails", validate(_rec(use_cases=[{"text": "x", "label": "fact"}])))
    t("4 use cases fails", validate(_rec(use_cases=[{"text": "x", "label": "inference"}] * 4)))
    t("bad status fails", validate(_rec(status="shipping")))
    t("wrong id fails", validate(_rec(id="acme")))
    r = _rec(specs=[{"k": "a", "v": "1", "lane": "press", "src": "https://x"},
                    {"k": "b", "v": "2", "lane": "press", "src": "https://x"}])
    validate(r)
    t("press-only specs flagged", "no-primary-spec" in r.get("flags", []))
    log: dict = {}
    t("merge adds new", merge(log, [_rec()], "2026-12-12")[0] == ["acme-acm123"])
    t("merge skips same status", merge(log, [_rec()], "2026-12-19")[2] == ["acme-acm123"])
    up = merge(log, [_rec(status="orderable", status_source="https://ex.com/stock")], "2026-12-26")
    t("merge records status change", up[1] == ["acme-acm123"] and log["acme-acm123"]["status"] == "orderable"
      and len(log["acme-acm123"]["history"]) == 2)
    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / "log.jsonl"
        save_log(log, p)
        t("log round-trips", load_log(p) == log)
    print("selftest:", "pass" if ok else "fail")
    return 0 if ok else 1


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("window").set_defaults(f=cmd_window)
    p = sub.add_parser("sweep"); p.add_argument("--out", required=True); p.add_argument("--since"); p.set_defaults(f=cmd_sweep)
    p = sub.add_parser("add"); p.add_argument("file"); p.set_defaults(f=cmd_add)
    p = sub.add_parser("check"); p.add_argument("digest"); p.add_argument("--run", required=True); p.set_defaults(f=cmd_check)
    sub.add_parser("index").set_defaults(f=cmd_index)
    p = sub.add_parser("close"); p.add_argument("--run", required=True); p.add_argument("--end", help="window end (ISO); default now"); p.set_defaults(f=cmd_close)
    sub.add_parser("selftest").set_defaults(f=cmd_selftest)
    a = ap.parse_args()
    return a.f(a)


if __name__ == "__main__":
    sys.exit(main())
