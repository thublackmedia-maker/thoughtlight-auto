#!/bin/sh
# mux.sh name prefix nchunks audio_script
name="$1"; pre="$2"; n="$3"; aud="$4"
rm -f list_$pre.txt; i=0; while [ $i -lt $n ]; do echo "file '$pre$i.mp4'" >> list_$pre.txt; i=$((i+1)); done
ffmpeg -v error -y -f concat -safe 0 -i list_$pre.txt -c copy v_$pre.mp4 || exit 1
[ -n "$SKIPAUD" ] || { OUT=a_$pre.wav python3 $aud | tail -1; NOMUSIC=1 OUT=an_$pre.wav python3 $aud | tail -1; }
for pass in main nm; do
  if [ $pass = main ]; then src=a_$pre.wav; out="$name.mp4"; else src=an_$pre.wav; out="$name - no music.mp4"; fi
  L=$(ffmpeg -hide_banner -i $src -af ebur128 -f null - 2>&1 | grep -E "^\s+I:" | tail -1 | awk '{print $2}')
  G=$(python3 -c "print(round(-15.0-($L)+1.0,2))")
  ffmpeg -v error -y -i v_$pre.mp4 -i $src -map 0:v -map 1:a -c:v copy -af "acompressor=threshold=-20dB:ratio=2.5:attack=10:release=200,volume=${G}dB,alimiter=limit=0.8:level=false" -c:a aac -b:a 192k -shortest "$out"
  L2=$(ffmpeg -hide_banner -i "$out" -af ebur128 -f null - 2>&1 | grep -E "^\s+I:" | tail -1 | awk '{print $2}')
  G=$(python3 -c "print(round($G+(-15.0-($L2)),2))")
  ffmpeg -v error -y -i v_$pre.mp4 -i $src -map 0:v -map 1:a -c:v copy -af "acompressor=threshold=-20dB:ratio=2.5:attack=10:release=200,volume=${G}dB,alimiter=limit=0.8:level=false" -c:a aac -b:a 192k -shortest "$out"
  ffmpeg -hide_banner -i "$out" -af ebur128=peak=true -f null - 2>&1 | grep -E "^\s+(I|Peak):" | tail -2 | tr '\n' ' '; echo " $out"
done
