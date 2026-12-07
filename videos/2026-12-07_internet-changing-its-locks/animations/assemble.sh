#!/usr/bin/env bash
# Concatenate rendered parts -> long-form MP4, then cut the vertical short from Section 5.
# Usage: ./assemble.sh <parts_dir> <renders_dir>
set -euo pipefail
P=$1; R=$2; mkdir -p "$R"
ls "$P"/p?.mp4 | sed "s#^#file '#; s#\$#'#" > "$P/list.txt"
ffmpeg -loglevel error -y -f concat -safe 0 -i "$P/list.txt" -f lavfi -i anullsrc=r=48000:cl=stereo \
  -map 0:v -map 1:a -c:v copy -c:a aac -b:a 64k -shortest -movflags +faststart "$R/locks_1080p.tmp.mp4"
mv "$R/locks_1080p.tmp.mp4" "$R/locks_1080p.mp4"

# Short: Section 5 'trace' starts at 186.25 s, 46 s long.
FONT=/usr/share/fonts/opentype/inter/Inter-Bold.otf
ffmpeg -loglevel error -y -ss 186.25 -t 46 -i "$R/locks_1080p.mp4" -filter_complex "
 [0:v]split[a][b];
 [a]scale=-2:1920,crop=1080:1920,boxblur=30:2,eq=brightness=-0.18[bg];
 [b]crop=1700:1080:110:0,scale=1080:-2[fg];
 [bg][fg]overlay=0:(H-h)/2,
 drawtext=fontfile=$FONT:text='YOUR BROWSER IS ALREADY':fontsize=62:fontcolor=white:x=(w-tw)/2:y=420,
 drawtext=fontfile=$FONT:text='POST-QUANTUM':fontsize=92:fontcolor=0xffb547:x=(w-tw)/2:y=500,
 drawtext=fontfile=$FONT:text='full episode on the channel':fontsize=48:fontcolor=0xb4b7e0:x=(w-tw)/2:y=1440[v]" \
 -map "[v]" -map 0:a -c:v libx264 -crf 19 -preset medium -pix_fmt yuv420p -c:a aac -b:a 64k -movflags +faststart "$R/locks_short_vertical.tmp.mp4"
mv "$R/locks_short_vertical.tmp.mp4" "$R/locks_short_vertical.mp4"
for f in "$R/locks_1080p.mp4" "$R/locks_short_vertical.mp4"; do ffprobe -v error -show_entries format=duration:stream=codec_name,width,height,r_frame_rate -of compact "$f"; done
