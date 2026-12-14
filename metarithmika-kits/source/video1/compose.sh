#!/bin/bash
# Usage: compose.sh presenter.mp4 [offset_seconds] -> final_video1.mp4
# Puts the presenter clip full-frame (9:16), layers the animated overlay on top, keeps the presenter's voice.
set -e
IN="$1"; OFF="${2:-0}"
cd "$(dirname "$0")"
ffmpeg -loglevel error -y -ss "$OFF" -i "$IN" -i overlay_alpha.mov -filter_complex \
 "[0:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,fps=25,tpad=stop_mode=clone:stop_duration=30[bg];\
  [bg][1:v]overlay=0:0:shortest=1,format=yuv420p[v]" \
 -map "[v]" -map 0:a? -c:v libx264 -crf 19 -c:a aac -b:a 160k -movflags +faststart -t 28.1 final_video1.mp4
echo "done: $(pwd)/final_video1.mp4"
