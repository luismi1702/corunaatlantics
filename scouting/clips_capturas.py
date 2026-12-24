# Clips y capturas para la página de capturas, desde lista.txt ([[tag, snap_s, 'ata'|'def'], ...]).
# Clip: desde 1 s antes del snap, DUR s, 1280 px, sin audio. Capturas: tag_a.jpg en el snap y tag_b.jpg 2,5 s después.
# uso: python clips_capturas.py <video> <lista.txt> <carpeta_salida> [dur=9] [tags separados por comas]
import json, subprocess, sys, os
src, lf, out = sys.argv[1:4]
dur = float(sys.argv[4]) if len(sys.argv) > 4 else 9
solo = set(sys.argv[5].split(',')) if len(sys.argv) > 5 else None
os.makedirs(f'{out}/clips', exist_ok=True); os.makedirs(f'{out}/img', exist_ok=True)
for tag, t, _ in json.load(open(lf)):
    if solo and tag not in solo: continue
    c = f'{out}/clips/{tag}.mp4'
    if not os.path.exists(c):
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{max(0, t-1):.2f}', '-i', src, '-t', str(dur), '-an',
                        '-vf', 'scale=1280:-2', '-c:v', 'libx264', '-crf', '28', '-preset', 'veryfast', '-movflags', '+faststart', c])
    for suf, dt in (('a', 0), ('b', 2.5)):
        p = f'{out}/img/{tag}_{suf}.jpg'
        if not os.path.exists(p):
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{t+dt:.2f}', '-i', src, '-frames:v', '1', '-vf', 'scale=1280:-2', '-q:v', '4', p])
    print(tag, flush=True)
