#!/usr/bin/env bash
# Render an edition end to end: 1080p (4 parallel parts → concat + silent audio
# track) and then the Part-numbered shorts from shorts.json.
#   bash videos/_kit/render_all.sh videos/<edition> [--no-shorts]
set -euo pipefail
ED=$(cd "$1" && pwd); KIT=$(cd "$(dirname "$0")" && pwd)
cd "$ED"; mkdir -p renders
R=$(mktemp -d); trap 'rm -rf "$R"' EXIT
T=$(node "$KIT/render.mjs" info | python3 -c "import json,sys;print(json.load(sys.stdin)['total'])")
Q=$(python3 -c "print($T/4)")
echo "rendering $T s in 4 parts…"
pids=()
for i in 0 1 2 3; do
  node "$KIT/render.mjs" video "$R/p$i.mp4" $(python3 -c "print(round($i*$Q,2), round(min($T,($i+1)*$Q),2))") > "$R/log$i.txt" 2>&1 & pids+=($!)
done
for i in 0 1 2 3; do
  if ! wait "${pids[$i]}"; then echo "part $i failed:"; tail -20 "$R/log$i.txt"; exit 1; fi
done
ls "$R"/p?.mp4 | sed "s#^#file '#; s#\$#'#" > "$R/list.txt"
ffmpeg -y -loglevel error -f concat -safe 0 -i "$R/list.txt" -f lavfi -i anullsrc=r=48000:cl=stereo \
  -map 0:v -map 1:a -c:v copy -c:a aac -shortest -movflags +faststart renders/roundup_1080p.mp4
echo "wrote renders/roundup_1080p.mp4"
if [ "${2:-}" != "--no-shorts" ]; then
  rm -rf renders/shorts
  node "$KIT/shorts.mjs" shorts.json
fi
