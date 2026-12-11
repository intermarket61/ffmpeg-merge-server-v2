#!/usr/bin/env bash
# Render every scene, join them, lay the narration under, and (optionally) mux through your merge server.
#   ./build.sh 001            -> renders at 1080p60 into out/001/final.mp4
#   QUALITY=l ./build.sh 001  -> fast 480p preview
set -euo pipefail
EP="${1:?episode id, e.g. 001}"
Q="${QUALITY:-h}"            # l = 480p15 preview, h = 1080p60, k = 4k
OUT="out/$EP"; mkdir -p "$OUT"
SCENES=("opener.py:Opener" "ledger.py:Ledger" "counter.py:Counter")   # order = the cut

: > "$OUT/list.txt"
for s in "${SCENES[@]}"; do
  file="${s%%:*}"; cls="${s##*:}"
  manim -q"$Q" --disable_caching -o "$cls" --media_dir "$OUT/media" "scenes/$file" "$cls"
  mp4=$(find "$OUT/media/videos" -name "$cls.mp4" | head -1)
  echo "file '$(realpath "$mp4")'" >> "$OUT/list.txt"
done

ffmpeg -y -f concat -safe 0 -i "$OUT/list.txt" -c copy "$OUT/picture.mp4"

if [ -f "$OUT/voice.mp3" ]; then
  # narration at full level, optional drone bed 14 dB under it
  if [ -f assets/drone.mp3 ]; then
    ffmpeg -y -i "$OUT/picture.mp4" -i "$OUT/voice.mp3" -stream_loop -1 -i assets/drone.mp3 \
      -filter_complex "[2:a]volume=-14dB[d];[1:a][d]amix=inputs=2:duration=first:dropout_transition=2[a]" \
      -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k -shortest "$OUT/final.mp4"
  else
    ffmpeg -y -i "$OUT/picture.mp4" -i "$OUT/voice.mp3" -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest "$OUT/final.mp4"
  fi
  echo "done: $OUT/final.mp4"
else
  echo "no voice.mp3 yet; picture-only at $OUT/picture.mp4 (run voice.py first for the final)"
fi

# Or hand the mux to your deployed merge server instead of local ffmpeg:
# curl -s -H "x-merge-secret: $MERGE_SECRET" -F video=@"$OUT/picture.mp4" -F audio=@"$OUT/voice.mp3" https://YOUR-RENDER-URL/merge -o "$OUT/final.mp4"
