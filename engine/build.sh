#!/bin/sh
# build.sh <scene_module> <prefix> <audio_module> "<Output Name>"
# Run from repo root. Renders all chunks (2 at a time), muxes, then makes a posting copy in out/.
set -e
mod="$1"; pre="$2"; aud="$3"; name="$4"
ROOT=$(pwd); W=$ROOT/work; mkdir -p $W $ROOT/out
export PYTHONPATH=$ROOT/engine:$ROOT/scenes
cd $W
sed "s/from film2 import \*/from $mod import */" $ROOT/engine/r2.py > r_$mod.py
chunks=$(python3 -c "import $mod; print(' '.join($mod.ORDER))")
n=$(echo $chunks | wc -w)
printf '%s\n' $chunks | xargs -P 2 -I{} python3 r_$mod.py {}
cp $ROOT/scenes/$aud.py . 2>/dev/null || true
sh $ROOT/engine/mux.sh "$name" "$pre" "$n" $ROOT/scenes/$aud.py
slug=$(echo "$name" | tr 'A-Z' 'a-z' | sed 's/[^a-z0-9]\+/-/g; s/^-//; s/-$//')
ffmpeg -loglevel error -y -i "$name.mp4" -c:v libx264 -preset medium -crf 21 -maxrate 6M -bufsize 12M -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart $ROOT/out/$slug.mp4
ffmpeg -loglevel error -y -ss 21 -i $ROOT/out/$slug.mp4 -frames:v 1 -q:v 3 $ROOT/out/$slug.jpg
echo "OUT $ROOT/out/$slug.mp4"
