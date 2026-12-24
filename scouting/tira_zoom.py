# Como tira_banda.py pero ampliado: franja y0-y1, ventana de ANCHO px centrada en el movimiento
# (solo dentro de la franja), ampliada x2. 2 jugadas por hoja.
# uso: python tira_zoom.py <video> <cand.txt> <carpeta> <y0> <y1> <ancho> [dts]
import cv2, numpy as np, sys, os
src, cf, outd, y0, y1, AN = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6])
dts = [float(x) for x in sys.argv[7].split(',')] if len(sys.argv) > 7 else [-0.3, 2.0]
os.makedirs(outd, exist_ok=True)
ts = [float(l.split()[1]) for l in open(cf) if l.strip() and not l.startswith('#') and 'snaps' not in l]
cap = cv2.VideoCapture(src)
def fr(t):
    cap.set(cv2.CAP_PROP_POS_MSEC, t * 1000); ok, f = cap.read(); return f
OUTW = int(os.environ.get("OUTW", 1920))
W = None; tiles = []; centros = []
for i, t in enumerate(ts):
    g = lambda x: cv2.cvtColor(fr(x)[y0:y1], cv2.COLOR_BGR2GRAY)
    a, b = g(t - 0.5), g(t + 2)
    d = cv2.absdiff(a, b) > 25
    xs = np.nonzero(d)[1]
    W = a.shape[1]
    cx = int(np.median(xs)) if len(xs) > 30 else W // 2
    x0 = min(max(cx - AN // 2, 0), W - AN); centros.append(cx)
    col = []
    for dt in dts:
        f = fr(t + dt)[y0:y1, x0:x0+AN]
        f = cv2.resize(f, None, fx=OUTW/AN, fy=OUTW/AN, interpolation=cv2.INTER_CUBIC)
        lab = f'#{i+1}  {int(t//60)}:{t%60:04.1f}  {dt:+.1f}s  x{x0}'
        cv2.putText(f, lab, (8, 34), 0, 1.0, (0,0,0), 5); cv2.putText(f, lab, (8, 34), 0, 1.0, (255,255,255), 2)
        col.append(f)
    tiles.append(np.vstack(col + [np.zeros((10, OUTW, 3), np.uint8)]))
per = max(1, 1600 // tiles[0].shape[0])
for i in range(0, len(tiles), per):
    cv2.imwrite(f'{outd}/z{i//per+1:02d}.jpg', np.vstack(tiles[i:i+per]), [cv2.IMWRITE_JPEG_QUALITY, 85])
print(len(tiles), 'jugadas,', per, 'por hoja')
