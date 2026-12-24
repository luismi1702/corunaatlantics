# Hoja de detalle por jugada: 6 fotogramas (640x360) en rejilla 3x2, dos jugadas por hoja.
# uso: python tira6.py <video> <lista: m:ss.s segundos [etiqueta]> <carpeta> [dts]
import cv2, numpy as np, sys, os
src, cf, outd = sys.argv[1:4]
dts = [float(x) for x in sys.argv[4].split(',')] if len(sys.argv) > 4 else [-0.3, 0.8, 1.6, 2.4, 3.3, 4.6]
os.makedirs(outd, exist_ok=True)
rows = [l.split() for l in open(cf) if l.strip() and not l.startswith('#')]
cap = cv2.VideoCapture(src)
def fr(t):
    cap.set(cv2.CAP_PROP_POS_MSEC, t * 1000); ok, f = cap.read()
    return cv2.resize(f, (640, 360), interpolation=cv2.INTER_AREA) if ok else np.zeros((360, 640, 3), np.uint8)
blocks = []
for r in rows:
    t = float(r[1]); fs = []
    for dt in dts:
        f = fr(t + dt); lab = f'{r[0]} {dt:+.1f}' + (f' {r[2]}' if len(r) > 2 else '')
        cv2.putText(f, lab, (6, 26), 0, 0.8, (0, 0, 0), 4); cv2.putText(f, lab, (6, 26), 0, 0.8, (255, 255, 255), 2)
        fs.append(f)
    blocks.append(np.vstack([np.hstack(fs[:3]), np.hstack(fs[3:6])]))
for i in range(0, len(blocks), 2):
    b = blocks[i:i + 2]
    if len(b) < 2: b.append(np.zeros_like(b[0]))
    cv2.imwrite(f'{outd}/d{i//2+1:02d}.jpg', np.vstack([b[0], np.full((8, 1920, 3), 255, np.uint8), b[1]]), [cv2.IMWRITE_JPEG_QUALITY, 85])
print(len(blocks), 'jugadas')
