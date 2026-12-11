#!/usr/bin/env bash
# Render a vertical Short.  ./build_short.sh ShortTemplate [out-name]
set -euo pipefail
CLS="${1:?scene class in scenes/shorts.py}"; NAME="${2:-$CLS}"; Q="${QUALITY:-h}"
mkdir -p out/shorts
manim -q"$Q" -r 1080,1920 --disable_caching -o "$NAME" --media_dir out/shorts/media scenes/shorts.py "$CLS"
mp4=$(find out/shorts/media/videos -name "$NAME.mp4" | head -1)
if [ -f "out/shorts/$NAME.mp3" ]; then
  ffmpeg -y -i "$mp4" -i "out/shorts/$NAME.mp3" -map 0:v -map 1:a -c:v copy -c:a aac -shortest "out/shorts/$NAME.final.mp4"
  echo "done: out/shorts/$NAME.final.mp4"
else
  cp "$mp4" "out/shorts/$NAME.mp4"; echo "picture only: out/shorts/$NAME.mp4"
fi
