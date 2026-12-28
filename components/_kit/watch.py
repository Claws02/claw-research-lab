#!/usr/bin/env python3
"""Components watch: running log, feed sweep and gates for the weekly digest.

Stdlib only. Run from the repo root:

  python3 components/_kit/watch.py window              # this run's window (last logged run -> now)
  python3 components/_kit/watch.py sweep  --out /tmp/cands.json   # pull RSS/Atom/HN feeds in sources.json
  python3 components/_kit/watch.py add    run.json     # merge this run's records into log.jsonl
  python3 components/_kit/watch.py check  briefs/<digest>.md --run YYYY-MM-DD
  python3 components/_kit/watch.py index               # rebuild components/INDEX.md from the log
  python3 components/_kit/watch.py close  --run YYYY-MM-DD [--end ISO]   # record the run in state.json (default end: now)
  python3 components/_kit/watch.py export --db ../electronics-workstation/data/parts.jsonl
                                                      # write the log to the workstation's data/watch.jsonl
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

STATUSES = ["announced", "sampling", "orderable", "crowdfunding", "nrnd", "eol", "unknown"]
STATUS_RANK = {s: i for i, s in enumerate(["unknown", "announced", "crowdfunding", "sampling", "orderable", "nrnd", "eol"])}
KINDS = ["component", "module", "board", "devkit"]
LANES = ["fact", "press", "community"]
# Parts DB groups: keep in step with PART_GROUPS in electronics-workstation src/domain/partsdb/types.ts
GROUPS = ["mcu", "rf", "sensor", "imu", "power", "motor-driver", "mosfet", "fpga-soc", "compute",
          "passive", "interconnect", "other"]
REQUIRED = ["id", "part", "maker", "category", "kind", "announced", "status", "status_note",
            "status_source", "specs", "use_cases", "sources", "what", "grp"]
DB_KIND = {"component": "chip", "module": "module", "board": "board", "devkit": "kit"}
LANE_LETTER = {"fact": "f", "press": "p", "community": "c"}
MAX_ROW_BYTES = 3000
WATCH_FILE = "watch.jsonl"  # the workstation file the export writes, next to data/parts.jsonl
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


def load_log(path: Path | None = None) -> dict[str, dict]:
    path = path or LOG
    out: dict[str, dict] = {}
    if path.exists():
        for n, line in enumerate(path.read_text().splitlines(), 1):
            if line.strip():
                rec = json.loads(line)
                out[rec["id"]] = rec
    return out


def save_log(recs: dict[str, dict], path: Path | None = None) -> None:
    path = path or LOG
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
    if rec["grp"] not in GROUPS:
        errs.append(f"{rid}: grp '{rec['grp']}' not in {GROUPS}")
    errs += validate_offers(rid, rec.get("offers", []))
    errs += validate_quiz(rid, rec)
    return errs


def validate_offers(rid: str, offers: list) -> list[str]:
    """Price / stock / lead-time snapshots. Read values exactly as the page shows them."""
    errs = []
    for i, o in enumerate(offers):
        at = f"{rid}: offers[{i}]"
        if not isinstance(o, dict):
            errs.append(f"{at} must be an object"); continue
        if not o.get("v"):
            errs.append(f"{at}.v (seller) missing")
        if "p" in o and not (isinstance(o["p"], (int, float)) and o["p"] > 0):
            errs.append(f"{at}.p must be a positive number")
        if "p" in o and not re.fullmatch(r"[A-Z]{3}", str(o.get("cur", ""))):
            errs.append(f"{at}.cur must be a 3-letter currency code")
        if "q" in o and not (isinstance(o["q"], int) and o["q"] > 0):
            errs.append(f"{at}.q must be a positive integer (leave it out for a 'from' price)")
        if "stk" in o and not (isinstance(o["stk"], int) and o["stk"] >= 0):
            errs.append(f"{at}.stk must be a whole number")
        if "lt" in o and not (isinstance(o["lt"], (int, float)) and o["lt"] >= 0):
            errs.append(f"{at}.lt must be weeks")
        if not any(k in o for k in ("p", "lt", "stk")):
            errs.append(f"{at} has no price, lead time or stock")
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", str(o.get("at", ""))):
            errs.append(f"{at}.at must be YYYY-MM-DD (a cached copy's own date when the tool shows one)")
        if o.get("c") not in (None, 1):
            errs.append(f"{at}.c must be 1 when present")
        if o.get("lane") not in LANES:
            errs.append(f"{at}.lane must be one of {LANES}")
        if not str(o.get("src", "")).startswith("https://"):
            errs.append(f"{at}.src must be an https URL")
    return errs


def quiz_ground(rec: dict) -> str:
    return " | ".join([rec.get("what", ""), rec.get("maker", ""), rec.get("part", "")] +
                      [f"{s.get('k', '')} {s.get('v', '')}" for s in rec.get("specs", [])]).lower()


def validate_quiz(rid: str, rec: dict) -> list[str]:
    """Quiz items are [question, answer, wrong, wrong]; the answer must be copied from a spec or the one-liner."""
    errs = []
    quiz = rec.get("quiz", [])
    if len(quiz) > 3:
        errs.append(f"{rid}: at most 3 quiz items")
    ground = quiz_ground(rec)
    for i, q in enumerate(quiz):
        if not (isinstance(q, list) and len(q) == 4 and all(isinstance(x, str) and x.strip() for x in q)):
            errs.append(f"{rid}: quiz[{i}] must be [question, answer, wrong, wrong]"); continue
        if len({x.lower() for x in q[1:]}) != 3:
            errs.append(f"{rid}: quiz[{i}] options must differ")
        if q[1].lower() not in ground:
            errs.append(f"{rid}: quiz[{i}] answer '{q[1]}' isn't in the specs or 'what'")
    return errs


def merge_offers(old: list[dict], new: list[dict]) -> bool:
    """Add a snapshot when a seller's price or lead time changed; otherwise refresh stock and date in place."""
    changed = False
    for o in new:
        same = [x for x in old if x["v"] == o["v"] and x.get("sku") == o.get("sku")]
        latest = max(same, key=lambda x: x["at"]) if same else None
        key = lambda x: (x.get("p"), x.get("cur"), x.get("q"), x.get("lt"))
        if latest and key(latest) == key(o):
            if o["at"] >= latest["at"]:
                for k in ("stk", "at", "c", "src", "lane", "note"):
                    if k in o:
                        latest[k] = o[k]
                    elif k in ("stk", "c"):
                        latest.pop(k, None)
                changed = True
        else:
            old.append(dict(o))
            changed = True
    return changed


def merge(log: dict[str, dict], incoming: list[dict], run: str) -> tuple[list[str], list[str], list[str]]:
    """Returns (added, updated, unchanged) ids. A status change or new price/lead-time snapshot counts as updated."""
    added, updated, unchanged = [], [], []
    for rec in incoming:
        rid = rec["id"]
        if rid not in log:
            rec = {**rec, "first_seen": run, "last_run": run, "last_checked": run,
                   "history": [{"run": run, "event": f"added ({rec['status']})"}]}
            log[rid] = rec
            added.append(rid)
            continue
        old = log[rid]
        old["last_checked"] = run
        changed = False
        if rec["status"] != old["status"]:
            old["history"].append({"run": run, "event": f"status {old['status']} -> {rec['status']}"})
            for k in ("status", "status_note", "status_source"):
                old[k] = rec[k]
            known = {(s["k"], s["v"]) for s in old["specs"]}
            old["specs"] += [s for s in rec["specs"] if (s["k"], s["v"]) not in known]
            old["sources"] = sorted(set(old["sources"]) | set(rec["sources"]))
            if "price" in rec:
                old["price"] = rec["price"]
            changed = True
        if rec.get("offers"):
            before = json.dumps(old.get("offers", []), sort_keys=True)
            merge_offers(old.setdefault("offers", []), rec["offers"])
            if json.dumps(old["offers"], sort_keys=True) != before:
                old["history"].append({"run": run, "event": "price/lead time checked"})
                changed = True
        for k in ("quiz", "ws"):
            if rec.get(k) and not old.get(k):
                old[k] = rec[k]
        if changed:
            old["last_run"] = run
            updated.append(rid)
        else:
            unchanged.append(rid)
    return added, updated, unchanged


def reprice(log: dict[str, dict], items: list[dict], run: str) -> tuple[list[str], list[str]]:
    """Fresh price / lead-time reads for parts already logged (no status change needed)."""
    done, errs = [], []
    for it in items:
        rid = it.get("id")
        if rid not in log:
            errs.append(f"{rid}: reprice for a part that isn't logged"); continue
        e = validate_offers(rid, it.get("offers", []))
        if e:
            errs += e; continue
        old = log[rid]
        merge_offers(old.setdefault("offers", []), it["offers"])
        old["history"].append({"run": run, "event": "price/lead time checked"})
        old["last_checked"] = run
        done.append(rid)
    return done, errs


def cmd_add(a) -> int:
    incoming = json.loads(Path(a.file).read_text())
    run = incoming["run"]
    recs = incoming.get("records", [])
    errs = [e for r in recs for e in validate(r)]
    ids = [r.get("id") for r in recs]
    dup = {i for i in ids if ids.count(i) > 1}
    errs += [f"{i}: duplicated inside this run" for i in dup]
    log = load_log()
    for it in incoming.get("reprice", []):
        if it.get("id") not in log:
            errs.append(f"{it.get('id')}: reprice for a part that isn't logged")
        errs += validate_offers(it.get("id", "?"), it.get("offers", []))
    if errs:
        print("FAIL\n" + "\n".join(errs))
        return 1
    added, updated, unchanged = merge(log, recs, run)
    repriced, _ = reprice(log, incoming.get("reprice", []), run)
    save_log(log)
    run_file = COMP / "runs" / f"{run}.json"
    run_file.parent.mkdir(exist_ok=True)
    run_file.write_text(json.dumps({"run": run, "added": added, "updated": updated, "repriced": repriced,
                                    "unchanged": unchanged, "cut": incoming.get("cut", [])}, indent=2) + "\n")
    print(f"added {len(added)}, updated {len(updated)}, repriced {len(repriced)}, "
          f"already logged {len(unchanged)} -> {LOG.relative_to(ROOT)}")
    for i in unchanged:
        print(f"  skip (no change): {i}")
    return 0


# ---------------------------------------------------------------- Parts DB export

def to_db_row(r: dict) -> dict:
    """One log record -> one compact Parts DB row (format: electronics-workstation docs/PARTS_DB.md)."""
    src: list[str] = []

    def idx(u: str) -> int:
        if u not in src:
            src.append(u)
        return src.index(u)

    idx(r["status_source"])
    for u in r["sources"]:
        idx(u)
    sp = [[s["k"], s["v"], LANE_LETTER[s["lane"]], idx(s["src"])] for s in r["specs"]]
    buy = []
    for o in r.get("offers", []):
        b = {k: o[k] for k in ("v", "sku", "p", "cur", "q", "stk", "lt", "at", "c") if k in o}
        b["l"] = LANE_LETTER[o["lane"]]
        b["s"] = idx(o["src"])
        if o.get("note"):
            b["note"] = o["note"]
        buy.append(b)
    row = {"id": r["id"], "mpn": r["part"], "mfr": r["maker"], "grp": r["grp"], "kind": DB_KIND[r["kind"]],
           "what": r["what"], "st": r["status"], "ann": r["announced"], "seen": r.get("first_seen", r["announced"]),
           "chk": r.get("last_checked", r.get("last_run", r["announced"])), "o": "watch"}
    if r.get("ws"):
        row["ws"] = r["ws"]
    row.update({"src": src, "sp": sp, "use": [u["text"] for u in r["use_cases"]]})
    if buy:
        row["buy"] = buy
    if r.get("quiz"):
        row["q"] = r["quiz"]
    return row


def dump_row(row: dict) -> str:
    return json.dumps(row, ensure_ascii=False, separators=(",", ":"))


def cmd_export(a) -> int:
    """Write the log to the workstation's watch file (data/watch.jsonl, next to --db).

    --db is the hand-made file (data/parts.jsonl). Its base and design rows are kept as they are;
    any watch row still in it (the old layout) is moved out. A logged part whose id matches a
    hand-made row is skipped, so the hand-checked copy wins.
    """
    db = Path(a.db)
    if not db.parent.is_dir():
        print(f"FAIL: {db.parent} not found (clone electronics-workstation next to this repo)")
        return 1
    out = db.with_name(WATCH_FILE)
    keep, kept_ids, moved = [], set(), 0
    if db.exists():
        for line in db.read_text().splitlines():
            if not line.strip():
                continue
            row = json.loads(line)
            if row.get("o") == "watch":
                moved += 1
            else:
                keep.append(row)
                kept_ids.add(row["id"])
    rows, problems = [], []
    for r in load_log().values():
        problems += validate(r)
        if r["id"] in kept_ids:
            print(f"  keep hand-made row, skip watch copy: {r['id']}")
            continue
        rows.append(to_db_row(r))
    for row in rows:
        size = len(dump_row(row).encode())
        if size > MAX_ROW_BYTES:
            problems.append(f"{row['id']}: row is {size} bytes (limit {MAX_ROW_BYTES})")
    if problems:
        print("FAIL\n" + "\n".join(problems))
        return 1
    rows.sort(key=lambda x: x["id"])
    text = "\n".join(dump_row(x) for x in rows) + "\n"
    out.write_text(text)
    if moved:
        keep.sort(key=lambda x: x["id"])
        db.write_text("\n".join(dump_row(x) for x in keep) + "\n")
        print(f"moved {moved} watch rows out of {db}")
    print(f"wrote {out} ({len(rows)} rows, {len(text.encode())} bytes); {db} keeps {len(keep)} hand-made rows")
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

def price_cell(r: dict) -> tuple[str, str]:
    """Newest snapshot per seller -> (cheapest qty-1 price, shortest lead time)."""
    latest: dict[str, dict] = {}
    for o in r.get("offers", []):
        if o["v"] not in latest or o["at"] > latest[o["v"]]["at"]:
            latest[o["v"]] = o
    ones = sorted((o for o in latest.values() if "p" in o and o.get("q") == 1), key=lambda o: o["p"])
    price = f"{ones[0]['p']:,.2f} {ones[0]['cur']} ({ones[0]['v']}, {ones[0]['at']})" if ones else ""
    lts = [o["lt"] for o in latest.values() if "lt" in o]
    return price, (f"{min(lts):g} wk" if lts else "")


def cmd_index(a) -> int:
    log = load_log()
    rows = sorted(log.values(), key=lambda r: (r["announced"], r["id"]), reverse=True)
    lines = ["# Components log", "",
             "Generated by `python3 components/_kit/watch.py index` from `log.jsonl`. Don't edit by hand.",
             "The browsable copy, with go-to parts and the Learn deck, is the Parts DB in electronics-workstation.", "",
             f"{len(rows)} parts. Newest announcement first.", "",
             "| Announced | Part | Maker | Category | Status | Price @1 | Lead | First seen |",
             "|---|---|---|---|---|---|---|---|"]
    for r in rows:
        price, lead = price_cell(r)
        lines.append(f"| {r['announced']} | [{r['part']}]({r['status_source']}) | {r['maker']} | {r['category']} "
                     f"| {r['status']} | {price} | {lead} | {r.get('first_seen', '')} |")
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
            "sources": ["https://ex.com/pr"], "tags": ["drones"],
            "what": "6 A buck regulator", "grp": "power"}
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
    # Parts DB: offers, quiz, export
    off = {"v": "DigiKey", "p": 7.28, "cur": "USD", "q": 1, "stk": 100, "lt": 16, "at": "2026-12-12",
           "lane": "fact", "src": "https://ex.com/dk"}
    t("valid offer passes", validate(_rec(offers=[off])) == [])
    t("offer without currency fails", validate(_rec(offers=[{**off, "cur": "$"}])))
    t("offer with nothing to record fails", validate(_rec(offers=[{"v": "X", "at": "2026-12-12", "lane": "fact",
                                                                   "src": "https://ex.com"}])))
    t("bad grp fails", validate(_rec(grp="chips")))
    t("grounded quiz passes", validate(_rec(quiz=[["Max output?", "6 A", "3 A", "10 A"]])) == [])
    t("ungrounded quiz fails", validate(_rec(quiz=[["Max output?", "9 A", "3 A", "10 A"]])))
    t("quiz with repeated options fails", validate(_rec(quiz=[["Max output?", "6 A", "6 a", "10 A"]])))
    offers = [dict(off)]
    merge_offers(offers, [{**off, "stk": 50, "at": "2026-12-19"}])
    t("same price refreshes in place", len(offers) == 1 and offers[0]["stk"] == 50 and offers[0]["at"] == "2026-12-19")
    merge_offers(offers, [{**off, "p": 6.9, "at": "2026-12-26"}])
    t("price change adds a snapshot", len(offers) == 2)
    lg = {"acme-acm123": _rec(first_seen="2026-12-12", history=[])}
    done, errs = reprice(lg, [{"id": "acme-acm123", "offers": [off]}], "2026-12-19")
    t("reprice adds offers to a logged part", done == ["acme-acm123"] and not errs and lg["acme-acm123"]["offers"])
    t("reprice of unknown part is an error", reprice(lg, [{"id": "nope", "offers": [off]}], "x")[1])
    row = to_db_row({**_rec(offers=[off], quiz=[["Max output?", "6 A", "3 A", "10 A"]]), "first_seen": "2026-12-12",
                     "last_checked": "2026-12-19"})
    t("export row has compact keys and indexed sources",
      row["mpn"] == "ACM123" and row["kind"] == "chip" and row["sp"][0][2] == "f"
      and row["src"][row["sp"][0][3]] == "https://ex.com/ds" and row["buy"][0]["s"] == row["src"].index("https://ex.com/dk")
      and row["chk"] == "2026-12-19" and row["q"])
    with tempfile.TemporaryDirectory() as d:
        dbp = Path(d) / "parts.jsonl"
        dbp.write_text(dump_row({"id": "base-row", "o": "base"}) + "\n" + dump_row({"id": "old-watch", "o": "watch"}) + "\n")
        global LOG
        saved, LOG = LOG, Path(d) / "log.jsonl"
        try:
            save_log({"acme-acm123": {**_rec(), "first_seen": "2026-12-12"}}, LOG)
            rc = cmd_export(argparse.Namespace(db=str(dbp)))
        finally:
            LOG = saved
        hand = [json.loads(x)["id"] for x in dbp.read_text().splitlines()]
        watch_ids = [json.loads(x)["id"] for x in (Path(d) / WATCH_FILE).read_text().splitlines()]
        t("export writes watch rows to watch.jsonl", rc == 0 and watch_ids == ["acme-acm123"])
        t("export moves old watch rows out and keeps hand-made rows", hand == ["base-row"])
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
    p = sub.add_parser("export"); p.add_argument("--db", required=True, help="path to electronics-workstation/data/parts.jsonl; the watch rows go to watch.jsonl beside it"); p.set_defaults(f=cmd_export)
    sub.add_parser("selftest").set_defaults(f=cmd_selftest)
    a = ap.parse_args()
    return a.f(a)


if __name__ == "__main__":
    sys.exit(main())
