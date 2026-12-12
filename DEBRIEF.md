# 🧪 Lab Debrief

Running log of what changed in the research lab, newest first. Each entry is the 2-minute version; links go to the deep dives.

---

## 2026-12-12 · Components watch: a weekly "what's new in parts" digest 🔩

**Did:** added a components lane. `components/` holds the running log (`log.jsonl`, one line per part: specs with source and lane, status, 1–3 use cases marked inference), a generated table (`INDEX.md`), the source list (`sources.json`, free only) and `_kit/watch.py` (window, feed sweep, merge/dedupe, gates, index, close). Runbook, by-hand prompt and scheduled prompt in `prompts/components-watch*`. First digest: `briefs/2026-12-12_components-watch.md` (9 parts: 7 new, 2 late finds). Branch `claude/components-watch`.

**Verified:** `watch.py selftest` 18/18 (parsers, window, merge, gates, offline). `watch.py check` on the first digest: pass, 4 WARN (press-only specs). The gate caught one real miss (a part number abbreviated in the digest).

**Not verified:** the RSS/HN sweep against live feeds (the session that built it had no network to those hosts; it read pages with WebFetch instead). `/last30days` wasn't run. Several `sources.json` URLs have `checked: null` until a run reads them.

**Next:** merge the PR, then the weekly schedule (Mondays 8 AM ET) runs `prompts/components-watch-scheduled-prompt.md`. First scheduled run: check which feeds fail and set their `checked` field.

---

## 2026-12-07 · Commissioning day: "Does the robot actually do research?" 🤖🔬

**Verdict: 🟡 READY WITH GAPS.** `/last30days` runs start to finish here on free sources only, and it produced a real brief. Nine sources return data. Reddit and GitHub work with one hand tied behind their back.

### 🏆 The scoreboard

| | Source | How it's doing | Real numbers from the tests |
|---|---|---|---|
| 🟢 | Hacker News | Solid | 0–2 stories per topic ("PX4" causes a lot of false positives) |
| 🟢 | arXiv | Solid | 3 / 2 papers; 10 in the 90-day brief run |
| 🟢 | News RSS | Fixed today ✅ | 3 / 1 stories |
| 🟢 | Digg · Techmeme · Polymarket | Run clean, little on these topics | 0 kept (Digg found 9–25 clusters, all off-topic) |
| 🟢 | Podcasts | Fine | 1 episode in the brief run |
| 🟡 | Reddit | Works through a side door | 22 / 9 threads, but **reddit.com returns 403 to cloud IPs**, so they come from an archive with no live scores or comments |
| 🟡 | YouTube | Moody | 1 / 6 videos; YouTube's "are you a bot?" check, which clears on retry |
| 🟡 | GitHub | Half works | Topic search ✅ (12 results when run alone); per-repo lookups ❌, because this session's GitHub proxy only serves attached repos |
| 🔴 | No-key web search | Blocked at their end | DuckDuckGo throttles, Brave 429s, Startpage is blocked by the egress proxy. Claude's own web search covers it. |
| ⚪ | TikTok · Instagram · X · logins | Off on purpose | Need keys or logins |

*(Numbers are PX4 vs ArduPilot / ROS 2 Jazzy at default depth.)*

### ⏱️ How fast?

- Quick pass: **2–45 s**
- Full run: **42–63 s**
- The brief's 90-day run: **90 s**
- Every run exited 0, with zero timeouts.

### 🔧 What got fixed

1. **The missing News RSS tool.** 🕵️ Its installer quietly broke whenever this session's GitHub token was around (catalog fetch → 404), and the setup script had hidden the error. Now it installs without the token, logs to `/tmp/cloud-setup.log`, and retries anything that failed. Tested: all 4 tools, 83 s, exit 0.
2. **No more login nag.** 🔒 The skill would have offered to read your browser's Reddit login on every run. The config now says `FROM_BROWSER=off` and treats the offer as answered.
3. **Two gotchas written into CLAUDE.md.** 📝
   - `--quick` only ever checks **2 sources** (usually Reddit + HN). It's an engine design choice, so briefs use default depth.
   - Don't pass `--github-repo` here: it swaps the working GitHub search for a per-repo one this session can't reach.

### 🛸 The test brief: PX4 vs ArduPilot for a custom research quad

- **PX4 = strongest fit** for a ROS 2 research stack. ROS 2 support is documented (uXRCE-DDS), there are official Gazebo Harmonic + Jazzy sim images, and it's what r/ROS builders actually post with (75 / 43 / 32 upvotes).
- **ArduPilot = workable.** It has great in-flight AutoTune, but ROS 2 (DDS) needs a **custom firmware build** and **doesn't run on F4/F7 boards**.
- Current versions: **PX4 v1.17.0** and **Copter 4.7.3** (vibration-failsafe fix; upgrade if you're on 4.7.0–4.7.2).
- Licenses: **BSD-3** (PX4) vs **GPLv3** (ArduPilot). It only matters once firmware ships to someone else.
- 😂 Bonus: "PX4" is also a Hisense projector, and the engine dutifully found a podcast about it.

### ✋ Your to-do list

- [ ] **Re-paste `setup/cloud-setup.sh`** into claude.ai/code → environment picker → **research** → Setup script. Until then, new sessions run the old script.
- [ ] **Optional Reddit upgrade (ScrapeCreators): not done yet.** You declined the key form. See below.

### 🔑 The Reddit upgrade, when you want it

- **What it gets you:** live Reddit threads, scores and top comments (the meat of "What practitioners are actually hitting"), plus TikTok/Instagram and a YouTube backstop.
- **What it costs:** a free tier of 10,000 calls, paid after that. **Every topic goes to ScrapeCreators on every run**, so the employer line matters even more.
- **How it'd work here:** the key is saved as a network secret on the research environment (Settings → Network secrets, host `api.scrapecreators.com`, header `x-api-key`). The proxy adds it to requests, so it never sits in the repo or the chat. The engine also needs `SCRAPECREATORS_API_KEY` set to any placeholder (e.g. `proxy-injected`) so it switches the lanes on. Add that as a plain environment variable in the same settings page.
- **Does `cloud-setup.sh` change?** No. Nothing changes until the key exists. A placeholder without a real key would make every ScrapeCreators call fail.
- **Free alternative:** run `/last30days` from your own computer (residential IP), where Reddit doesn't block.

### 🔍 Dive deeper

- Full health report: [`briefs/_environment-health.md`](briefs/_environment-health.md) (source-by-source table, every HTTP error by host, fixes with line numbers)
- The brief: [`briefs/2026-12-07_px4-vs-ardupilot-research-quadcopter.md`](briefs/2026-12-07_px4-vs-ardupilot-research-quadcopter.md)
- Setup script: [`setup/cloud-setup.sh`](setup/cloud-setup.sh)
