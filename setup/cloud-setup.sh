#!/bin/bash
# Setup script for the "research" Claude Code cloud environment.
# Paste the whole file into: claude.ai/code -> environment picker -> research -> Setup script.
# Runs as root on Ubuntu 24.04 before Claude Code starts. Must exit 0 and finish in ~5 min.
# Free-only sources, no API keys, ranking stays local.

# 1. Python 3.12+ (last30days engine requirement)
if ! python3 -c 'import sys; sys.exit(0 if sys.version_info >= (3, 12) else 1)' 2>/dev/null; then
  (uv python install 3.12 && ln -sf "$(uv python find 3.12)" /usr/local/bin/python3) || true
fi

# 2. YouTube search + transcripts, and the free keyless CLIs (Digg, arXiv, Techmeme, News RSS).
#    Run in parallel to stay under the 5-minute cache window.
(pip install --break-system-packages -q yt-dlp || pip install -q yt-dlp) &
for cli in digg arxiv techmeme news-rss; do
  (npx -y @mvanhorn/printing-press-library install "$cli" --cli-only >/dev/null 2>&1 || true) &
done
wait

# The CLIs land in ~/.local/bin; make sure the engine's subprocess PATH sees them.
for bin in "$HOME"/.local/bin/*-pp-cli; do
  [ -e "$bin" ] && ln -sf "$bin" /usr/local/bin/ || true
done

# 3. Engine config: skip first-run onboarding (no ScrapeCreators signup, no cookie prompts),
#    drop company-crawl and finance lanes that don't fit topic research.
mkdir -p "$HOME/.config/last30days"
cat > "$HOME/.config/last30days/.env" <<'EOF'
SETUP_COMPLETE=true
EXCLUDE_SOURCES=jobs,patents,yahoo_finance,stocktwits
EOF
chmod 600 "$HOME/.config/last30days/.env"

exit 0
