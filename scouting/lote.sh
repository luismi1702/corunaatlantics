#!/bin/bash
# Analiza una lista de snaps (mm:ss.s). Se ejecuta DENTRO de la carpeta del partido
# (partidos/<nombre>/), que debe tener url1080.txt y H.npy.
SD="$(cd "$(dirname "$0")" && pwd)"
URL=$(cat url1080.txt)
mkdir -p clips
for s in "$@"; do
  m=${s%%:*}; r=${s#*:}; t=$(python -c "print(round($m*60+$r-1.5,2))"); tag=${m}_${r}
  c=clips/p_$tag.mp4
  [ -f $c ] || ffmpeg -nostdin -loglevel error -ss $t -i "$URL" -t 9.5 -an -c:v libx264 -preset ultrafast -crf 20 -y $c
  [ -f rap_$tag.json ] || python "$SD/track_rapido.py" $c $tag 0 9.5 30 yolo11s.pt 1280 2>&1 | grep -v -i warn
  python "$SD/jugada2.py" rap_$tag.json 1.5 $tag $c 2>&1 | grep -v -i "warn\|persecucion"
  [ -f res_$tag.json ] && python "$SD/seg10.py" $tag >/dev/null 2>&1
done
