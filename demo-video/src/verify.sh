#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
FILE=out/sigil-demo.mp4
ffprobe -v error -show_format -show_streams -of json "$FILE" > out/ffprobe.json
ffmpeg -v error -i "$FILE" -f null -
echo "Full decode passed"
ffmpeg -hide_banner -i "$FILE" -vf "blackdetect=d=0.2:pix_th=0.02" -an -f null - 2>&1 | grep black_ || echo "No black frames detected"
ffmpeg -hide_banner -i "$FILE" -af ebur128=peak=true -f null - 2>&1 | tail -14
