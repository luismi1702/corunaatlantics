# Hojas para revisar jugadas a ojo: por candidato, 4 fotogramas (snap-0.3, +1.5, +3, +5 s)
# recortados alrededor de donde hay movimiento. 3 jugadas por hoja.
# uso: python tira.py <video> <cand.txt> <carpeta> [poligono "x,y ..."] [ancho_recorte]
import cv2, numpy as np, sys, os
src, cf, outd = sys.argv[1], sys.argv[2], sys.argv[3]
pol = sys.argv[4] if len(sys.argv) > 4 else None
CW = int(sys.argv[5]) if len(sys.argv) > 5 else 640; CH = CW * 3 // 8
os.makedirs(outd, exist_ok=True)
ts = [float(l.split()[1]) for l in open(cf) if 'post' in l or l.strip().replace('.','').isdigit()]
cap = cv2.VideoCapture(src)
def fr(t):
    cap.set(cv2.CAP_PROP_POS_MSEC, t * 1000); ok, f = cap.read(); return f if ok else np.zeros((1080,1920,3),np.uint8)
mask = None
if pol:
    mask = np.zeros((1080,1920),np.uint8)
    cv2.fillPoly(mask,[np.int32([[float(v) for v in p.split(',')] for p in pol.split()])],1)
tiles = []
for t in ts:
    g = lambda x: cv2.cvtColor(fr(x), cv2.COLOR_BGR2GRAY)
    z, a, b = g(t - 4), g(t - 1), g(t + 2)
    ruido = cv2.dilate((cv2.absdiff(z, a) > 25).astype(np.uint8), np.ones((41,41),np.uint8)) > 0
    d = (cv2.absdiff(a, b) > 25) & ~ruido
    if mask is not None: d &= mask.astype(bool)
    ys, xs = np.nonzero(d)
    if len(xs) > 50: cx, cy = int(np.median(xs)), int(np.median(ys))
    else: cx, cy = 960, 600
    x0 = min(max(cx - CW//2, 0), 1920 - CW); y0 = min(max(cy - CH//2, 0), 1080 - CH)
    col = []
    for k, dt in enumerate((-0.3, 1.5, 3, 5)):
        f = fr(t + dt)[y0:y0+CH, x0:x0+CW].copy()
        if CW > 640: f = cv2.resize(f, (640, 240))
        lab = f'{int(t//60)}:{t%60:04.1f} {dt:+.1f}'
        cv2.putText(f, lab, (6, 22), 0, 0.7, (0,0,0), 4); cv2.putText(f, lab, (6, 22), 0, 0.7, (255,255,255), 2)
        col.append(f)
    tiles.append(np.vstack(col))
for i in range(0, len(tiles), 3):
    g = tiles[i:i+3]
    while len(g) < 3: g.append(np.zeros_like(tiles[0]))
    h = np.hstack([np.pad(x, ((0,0),(0,6),(0,0))) for x in g])
    cv2.imwrite(f'{outd}/h{i//3+1:02d}.jpg', h, [cv2.IMWRITE_JPEG_QUALITY, 88])
print(len(tiles), 'jugadas,', (len(tiles)+2)//3, 'hojas')
