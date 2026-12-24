#!/bin/bash
# Paso a paso de un partido nuevo. Ejecutar dentro de partidos/<nombre>/ con H.npy ya hecho (ver LEEME.md).
# uso: bash ../../partido.sh <url de YouTube>
set -e
SD="$(cd "$(dirname "$0")" && pwd)"
yt-dlp --no-warnings -f 230 -g "$1" 2>/dev/null > url360.txt
yt-dlp --no-warnings -f 270 -g "$1" 2>/dev/null > url1080.txt
[ -f full360.mp4 ] || ffmpeg -nostdin -loglevel error -i "$(cat url360.txt)" -c copy -y full360.mp4
python "$SD/mov.py" full360.mp4 mov_full.npy
python "$SD/snaps_mov.py" mov_full.npy 0 > snaps_full.txt
echo "snaps: $(grep -c post snaps_full.txt)"
bash "$SD/lote.sh" $(grep post snaps_full.txt | cut -d' ' -f1) > lote.log 2>&1
echo "hecho: $(ls res2_*.json | wc -l) jugadas analizadas"
