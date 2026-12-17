#!/bin/sh
# usage: sheet.sh module times cols out
rm -f bs_*.png; python3 still.py $1 $2 || exit 1
ffmpeg -v error -y -pattern_type glob -i 'bs_*.png' -vf "crop=1080:1300:0:350,scale=300:-1,tile=$3" -frames:v 1 $4
