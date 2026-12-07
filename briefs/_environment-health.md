---
title: Research environment health report
date: 2026-12-07
engine: last30days v4.9.0 (pinned, commit 7b4eb89)
environment: research (Claude Code cloud, network unrestricted)
---

# Research environment health: 2026-12-07

## Verdict: **READY WITH GAPS**

`/last30days` runs end-to-end here on free sources only. Preflight, doctor, mock and live runs all exit 0, and a real brief was produced. 9 sources return data. The gaps are on the sources' side or the session's, not in the repo:

- **Reddit:** reddit.com refuses this cloud IP (HTTP 403). Reddit still arrives through the Arctic Shift archive, but without live scores or comment pages.
- **GitHub:** this session's GitHub proxy only serves repos attached to the session. Topic search works; per-repo enrichment (stars, comments, releases) does not.
- **Keyless web floor:** DuckDuckGo throttles (202), Brave rate-limits (429), and Startpage is refused at the egress proxy. Host web search covers general web instead.

No forbidden keys are set: `GEMINI_API_KEY`, `GOOGLE_API_KEY`, `OPENAI_API_KEY`, `XAI_API_KEY` and `OPENROUTER_API_KEY` are all unset.

## 1. Environment check

| Check | Result |
|---|---|
| python3 ≥ 3.12 | ✓ 3.13.18 (`/usr/local/bin/python3`) |
| node / npx | ✓ node v22.23.5 (`/opt/node22/bin`) |
| yt-dlp | ✓ 2026.12.06 |
| digg-pp-cli / arxiv-pp-cli / techmeme-pp-cli | ✓ on PATH |
| news-rss-pp-cli | ✗ **missing at session start**, fixed (see Fixes) |
| `~/.config/last30days/.env` | ✓ exists, mode 600, `SETUP_COMPLETE=true`, `EXCLUDE_SOURCES=jobs,patents,yahoo_finance,stocktwits` |

**The step that failed:** step 2 of the setup script, the `news-rss` install. The setup script sent installer output to `/dev/null`, so the original error is lost. Re-running the installer inside the session failed differently: it sent the session's repo-scoped `GH_TOKEN` to `raw.githubusercontent.com` and got HTTP 404 ("failed to fetch registry"). Without the token it installed cleanly. When the fixed script ran here, all four CLIs installed in parallel (83 s, exit 0).

## 2. Engine preflight and doctor

- `--preflight`: "Ready to research with safe defaults". Browser cookies off. Available: reddit, tiktok, instagram, youtube, podcasts, hackernews, polymarket, github, digg, arxiv, techmeme, news_rss, grounding.
- `doctor` (live probe, 4.7 s): **WORKING** youtube, podcasts, hackernews, polymarket, github, digg, techmeme, news_rss, arxiv. **UNVERIFIED** reddit, tiktok, instagram. **NOT WORKING:** none.
- `--mock`: renders a full report (159 lines, 0.8 s, exit 0).
- The first live run auto-installed the engine's native Rust core (SHA-256-verified download from GitHub Releases).

## Source table

ON = returns data. OFF = off by design (expected). BROKEN = fails for a fixable or external reason. "Results" are from the default-depth planned runs (PX4 vs ArduPilot / ROS 2 Jazzy), with the brief run in brackets.

| Source | Status | Results in tests | Notes |
|---|---|---|---|
| Reddit | **ON, degraded** | 22 / 9 [3] | reddit.com returns **403 Blocked** for site search, subreddit listings and comment pages (cloud-IP block at Reddit's end). Threads come from the Arctic Shift archive (some 422s); the web-floor discovery is throttled. Known limitation. |
| Hacker News | ON | 0 / 2 [1] | Algolia + Firebase clean. PX4 hits were mostly filtered as false positives (PX4 is a common token). |
| YouTube | ON, degraded | 1 / 6 [1] | yt-dlp works. One search failed ("Requested format is not available"); transcripts hit "Sign in to confirm you're not a bot" and succeeded on retry. YouTube's bot-gating of cloud IPs. |
| Podcasts | ON | 0 / 0 [1] | Via yt-dlp. VTT fetches hit 429 under concurrent runs. |
| GitHub | **ON, partial** | 0 / 0 [5]; GitHub-only test: 12 | `search/issues` works with the session token. **Every `repos/{owner}/{name}` call returns 403**: "GitHub access to this repository is not enabled for this session." So comment and star enrichment fail, and `--github-repo` project mode returns 0 items. Without a token the engine's anon query returns 422 (upstream query bug), so the token stays. |
| arXiv | ON | 3 / 2 [10] | Rate-limited (CLI exit 7) when two runs overlap; retries recover. |
| News RSS | ON (after fix) | 3 / 1 [2] | `news-rss-pp-cli` installed during this session. |
| Digg | ON | 0 / 0 [0] | CLI returns 9–25 clusters; all dropped as off-topic. Clean "no results". |
| Techmeme | ON | 0 / 0 [0] | Clean "no results": niche topics aren't tech headlines. |
| Polymarket | ON | 0 / 0 [0] | Clean "no results" (no markets on these topics). |
| Web (keyless floor) | BROKEN, external | 5 / 5 (headless runs only) | DDG returns 202 (throttled), Brave 429, Startpage **"Blocked by egress policy"** from the session's egress proxy. Skipped when `LAST30DAYS_NATIVE_SEARCH=1`, which is the normal mode here because host web search covers it. |
| TikTok / Instagram | OFF (expected) | 0 | Need a ScrapeCreators key or host-passed `--shortform-urls`. No keys, by rule. |
| X | OFF (expected) | — | Needs cookies or a key. Off by rule. |
| Bluesky, Threads, LinkedIn, Pinterest, Telegram, Truth Social, Perplexity, Meta Ads | OFF (expected) | — | Need keys or logins. |
| Jobs, Patents, Yahoo Finance, StockTwits | OFF (expected) | — | Excluded in `.env`. |
| Trustpilot, Amazon | OFF (expected) | — | Opt-in; CLIs not installed (Amazon needs a Bright Data login). |
| devto, v2ex, juejin | OFF (expected) | — | Opt-in per run. |

## 3. Live tests: runtimes and HTTP errors

**`--quick` behaves differently than expected.** The engine caps quick runs to a **2-source budget** (`planner.py` `QUICK_SOURCE_PRIORITY`): Reddit + HN for comparison and concept intents. That holds even when a host plan lists every source. So `--quick` can never exercise GitHub, YouTube or arXiv. **Decision:** run each topic three ways: headless quick (the spec as written), planned quick (the skill's intended path), and planned default depth (to actually test every source).

| Run | Runtime | Sources with results (count) | HTTP errors by host |
|---|---|---|---|
| PX4 vs ArduPilot, `--quick --auto-resolve` (headless) | 2.7 s | Web 5. Reddit 0, HN 0 | www.reddit.com 403 ×2; www.startpage.com 403 (egress policy) ×1; html.duckduckgo.com 202 ×2; api.github.com 403 ×1 |
| ROS 2 Jazzy, `--quick --auto-resolve` (headless) | 1.8 s | Web 5, HN 1. Reddit 0 | html.duckduckgo.com 202 ×1; api.github.com 403 ×1 |
| PX4 vs ArduPilot, `--quick` + plan | 43.4 s | Reddit 5. HN 0 | www.reddit.com 403 ×20; arctic-shift 422 ×2; search.brave.com 429; other 429 ×3 (retried); DDG 202 |
| ROS 2 Jazzy, `--quick` + plan | 26.8 s | Reddit 2, HN 1 | www.reddit.com 403 ×6; arctic-shift 422 ×1; 429 ×1; DDG 202 |
| PX4 vs ArduPilot, default + plan | 63.4 s | Reddit 22, News RSS 3, arXiv 3, YouTube 1. Podcasts 0, HN 0, Digg 0, Techmeme 0, Polymarket 0, GitHub 0 | www.reddit.com 403 ×47; api.github.com 403 (repo calls); arctic-shift 422 ×4; brave 429; YouTube VTT 429; arXiv rate-limit (exit 7) |
| ROS 2 Jazzy, default + plan | 41.8 s | Reddit 9, YouTube 6, HN 2, arXiv 2, News RSS 1. Others 0 | www.reddit.com 403 ×26; api.github.com 403 ×3; arctic-shift 422 ×1; brave 429; YouTube bot-check (recovered) |
| GitHub-only, ROS 2 Jazzy | 3.8 s | GitHub 12 | api.github.com 403 ×14 (comment/star enrichment) |
| **Rerun after fixes:** PX4 vs ArduPilot `--quick` + plan | 44.7 s | Reddit 5. HN 0 | same pattern as above (Reddit 403 ×20) |
| **Brief:** PX4 vs ArduPilot, default, `--days=90` + plan | 89.9 s | arXiv 10, GitHub 5, Reddit 3, News RSS 2, YouTube 1, Podcasts 1, HN 1 | same pattern |

No timeouts. Every run exited 0. After the first 403, Reddit search sits in a 6-hour health cooldown (`RedditHealth`), so later runs skip it straight to the archive.

## 4. Diagnosis and fixes

| Problem | Cause | Fix |
|---|---|---|
| `news-rss-pp-cli` missing | Setup install failed silently (output discarded). In-session, the installer sends the session's repo-scoped `GH_TOKEN` to its public catalog URL and gets 404. | **`setup/cloud-setup.sh`:** L8 logs to `/tmp/cloud-setup.log`; L20–23 `pp_install()` runs the installer with `GH_TOKEN`/`GITHUB_TOKEN` unset and a 150 s timeout; L30–36 retries any missing CLI sequentially after the parallel pass; L58 logs the final CLI list. Tested here: exit 0, 83 s, all four CLIs. Installed manually for this session. |
| Skill would offer a Reddit browser-login every run (first-run gate printed `REDDIT_OFFER`) | `.env` had none of `REDDIT_SESSION_OFFERED` / `FROM_BROWSER=off` | **`setup/cloud-setup.sh` L53–54:** `FROM_BROWSER=off` (hard-disables cookie reads) and `REDDIT_SESSION_OFFERED=true`. The gate now prints `1`. Also applied to this session's `.env`. |
| `--quick` never touches GitHub, YouTube or arXiv | Upstream design: 2-source quick budget | **`CLAUDE.md` L8:** documented; briefs use default depth. |
| `--github-repo` yields 0 GitHub items | Project mode replaces topic search, and the session proxy blocks `repos/*` | **`CLAUDE.md` L9:** don't pass `--github-repo`/`--github-user` here. |
| Reddit 403, YouTube bot-check, DDG/Brave throttling, Startpage egress block | Blocked at the host's end (or by the platform's egress policy) | None. Known limitations; no proxies or tricks, per the rules. |
| GitHub `repos/*` 403 | Session GitHub proxy is scoped to attached repos | None in-repo. Known limitation of the cloud session. |

No file under `.claude/skills/last30days/` was changed.

### Manual actions in the Claude app

1. **Re-paste the setup script into the environment:** claude.ai/code → environment picker → **research** → Setup script → replace it with the contents of `setup/cloud-setup.sh`. Until you do, new sessions keep the old script (no retry, no logging, no `FROM_BROWSER=off`).

## Known limitations

- **Reddit:** no live search, scores or comment pages from cloud IPs. Archive-sourced threads only, and comment quotes are thin.
- **GitHub:** issue/PR search only. No stars, release lists, comment threads or per-repo project mode.
- **YouTube / podcasts:** intermittent bot-gating and 429s on transcript fetches. Results vary run to run.
- **Keyless web floor:** unusable here; host web search replaces it (`LAST30DAYS_NATIVE_SEARCH=1`).
- **Short-form video (TikTok/Instagram) and X:** off by rule.
- **Overlapping runs** trip arXiv, YouTube and Brave rate limits. Run one engine job at a time.
- **Keyword collisions:** generic tokens (e.g. "PX4", which also names a Hisense projector) let off-topic items through. Anchor plans with domain words and filter by hand.

## The one change that would most improve coverage

**A ScrapeCreators key** (the engine's Reddit backfill and comments, YouTube backstop, TikTok/Instagram). It would restore live Reddit threads, scores and top comments, which is the biggest hole in the "What practitioners are actually hitting" section, and it would add short-form video.
- **Cost:** a signup (the engine offers a free 10,000-call tier through a GitHub device flow; paid after that), and **every topic plus its queries would go to a third party (ScrapeCreators) on every run**. That runs against this repo's no-keys / no-paid-sources rule and the employer-line caution, so it's your call. I did not do it.
- **Status (2026-12-07):** approved in principle, but the key form was declined, so nothing is configured. When ready: add a network secret on the research environment (host `api.scrapecreators.com`, header `x-api-key`), plus the environment variable `SCRAPECREATORS_API_KEY=proxy-injected` as a placeholder. No `cloud-setup.sh` change is needed. See `DEBRIEF.md`.
- **Free alternative:** run `/last30days` from a machine on a residential IP (e.g. the desktop app on your own computer), where reddit.com doesn't 403. It costs nothing, but you lose the phone-started cloud workflow.
