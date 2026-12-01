#!/bin/bash
# 클립을 같은 형식으로 맞춘 뒤 화별, 1편 전체로 이어 붙인다
set -e
cd "$(dirname "$0")"
mkdir -p norm
for i in $(seq -w 1 37); do
  ffmpeg -v error -y -i clips/c$i.mp4 -vf "scale=854:480,fps=30,setsar=1" -c:v libx264 -preset fast -crf 20 -pix_fmt yuv420p -c:a aac -ar 48000 -ac 2 -b:a 160k norm/c$i.mp4
done
mk(){ out=$1; shift; : > list.txt; for i in "$@"; do echo "file 'norm/c$i.mp4'" >> list.txt; done; ffmpeg -v error -y -f concat -safe 0 -i list.txt -c copy "$out"; }
mk 검으로마법을베다_1화_초안_v01.mp4 $(seq -w 1 16)
mk 검으로마법을베다_2화_초안_v01.mp4 $(seq -w 17 27)
mk 검으로마법을베다_3화_초안_v01.mp4 $(seq -w 28 37)
mk 검으로마법을베다_1편_초안_v01.mp4 $(seq -w 1 37)
rm list.txt
for f in 검으로마법을베다_*_v01.mp4; do echo "$f $(ffprobe -v error -show_entries format=duration -of csv=p=0 "$f")"; done
