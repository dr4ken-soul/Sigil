#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
FREE_KB=$(df -k . | awk 'NR==2 {print $4}')
if [ "$FREE_KB" -lt 2097152 ]; then
  echo "Less than 2 GB free. Stop before rendering." >&2
  exit 1
fi
node src/render.mjs
.venv/bin/python src/mix_audio.py
mkdir -p out
ffmpeg -y -loglevel error -framerate 30 -i frames/%05d.jpg -i out/final-mix.wav \
  -c:v libx264 -preset slow -crf 18 -pix_fmt yuv420p \
  -c:a aac -b:a 192k -shortest -movflags +faststart out/sigil-demo.mp4
ffprobe -v error -show_format -show_streams -of json out/sigil-demo.mp4 > out/ffprobe.json
printf 'Rendered: %s\n' "$(realpath out/sigil-demo.mp4)"
