#!/bin/bash
# Setup script for the "research" Claude Code cloud environment.
# Paste the whole file into: claude.ai/code -> environment picker -> research -> Setup script.
# Runs as root on Ubuntu 24.04 before Claude Code starts. Must exit 0 and finish in ~5 min.
# Free-only sources, no API keys, ranking stays local.
# Log: /tmp/cloud-setup.log (read it if a source shows up missing in `/last30days doctor`).

LOG=/tmp/cloud-setup.log
: > "$LOG"

# 1. Python 3.12+ (last30days engine requirement)
if ! python3 -c 'import sys; sys.exit(0 if sys.version_info >= (3, 12) else 1)' 2>/dev/null; then
  (uv python install 3.12 && ln -sf "$(uv python find 3.12)" /usr/local/bin/python3) >>"$LOG" 2>&1 || true
fi

# 2. YouTube search + transcripts, and the free keyless CLIs (Digg, arXiv, Techmeme, News RSS).
#    Run in parallel to stay under the 5-minute cache window.
#    The installer sends GH_TOKEN/GITHUB_TOKEN when fetching its public catalog; a
#    session-scoped token gets HTTP 404 there, so it runs without them (the catalog is public).
#    Installer pinned to 0.1.26: 0.1.27 (npm latest since 2026-10-28) ships without its dist/
#    build and fails every install with ERR_MODULE_NOT_FOUND. Re-test before unpinning.
PP_INSTALLER="@mvanhorn/printing-press-library@0.1.26"
pp_install() {
  env -u GH_TOKEN -u GITHUB_TOKEN timeout 150 \
    npx -y "$PP_INSTALLER" install "$1" --cli-only >>"$LOG" 2>&1
}
(pip install --break-system-packages -q yt-dlp || pip install -q yt-dlp) >>"$LOG" 2>&1 &
# faster-whisper: vo.py transcribes booth takes for the voiced cut (runbook step 9b).
(pip install --break-system-packages -q faster-whisper || pip install -q faster-whisper) >>"$LOG" 2>&1 &
for cli in digg arxiv techmeme news-rss; do
  (pp_install "$cli" || echo "[setup] $cli: parallel install failed" >>"$LOG") &
done
wait

# Retry, one at a time, any CLI the parallel pass missed (news-rss failed silently once
# while the four Go builds ran together).
for cli in digg arxiv techmeme news-rss; do
  if [ ! -x "$HOME/.local/bin/$cli-pp-cli" ]; then
    echo "[setup] retrying $cli" >>"$LOG"
    pp_install "$cli" || echo "[setup] $cli: retry failed" >>"$LOG"
  fi
done

# The CLIs land in ~/.local/bin; make sure the engine's subprocess PATH sees them.
for bin in "$HOME"/.local/bin/*-pp-cli; do
  [ -e "$bin" ] && ln -sf "$bin" /usr/local/bin/ || true
done

# 3. Engine config: skip first-run onboarding (no ScrapeCreators signup, no cookie prompts),
#    drop company-crawl and finance lanes that don't fit topic research.
#    FROM_BROWSER=off: never read browser cookies (there is no browser here, and logins are off-limits).
#    REDDIT_SESSION_OFFERED=true: the Reddit-login offer counts as answered (no), so the skill
#    doesn't stop to ask on every run.
mkdir -p "$HOME/.config/last30days"
cat > "$HOME/.config/last30days/.env" <<'EOF'
SETUP_COMPLETE=true
EXCLUDE_SOURCES=jobs,patents,yahoo_finance,stocktwits
FROM_BROWSER=off
REDDIT_SESSION_OFFERED=true
EOF
chmod 600 "$HOME/.config/last30days/.env"

echo "[setup] done; CLIs: $(ls "$HOME"/.local/bin/*-pp-cli 2>/dev/null | xargs -n1 basename | tr '\n' ' ')" >>"$LOG"
exit 0
