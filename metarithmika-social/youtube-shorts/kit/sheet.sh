#!/bin/bash
# sheet.sh <short_dir> <out.png> t1 t2 ... : contact sheet of frames at given seconds
d=$1; out=$2; shift 2; tmp=$(mktemp -d); i=0
for t in "$@"; do ffmpeg -v error -y -ss $t -i $d/raw.mp4 -frames:v 1 -vf "scale=360:640,drawtext=text='$t':fontcolor=yellow:fontsize=26:x=8:y=8:box=1:boxcolor=black" $tmp/$(printf %02d $i).png; i=$((i+1)); done
ffmpeg -v error -y -pattern_type glob -i "$tmp/*.png" -vf tile=6x2 $out; rm -rf $tmp
