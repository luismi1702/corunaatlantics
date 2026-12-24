# Hojas compactas para revisar muchos candidatos: por jugada 3 fotogramas (640x360) en fila, 3 jugadas por hoja.
# uso: python tira3.py <video> <lista: m:ss.s segundos> <carpeta> [dts, por defecto -0.3,1.5,3.0]
import cv2, numpy as np, sys, os
src, cf, outd = sys.argv[1:4]
dts = [float(x) for x in sys.argv[4].split(',')] if len(sys.argv) > 4 else [-0.3, 1.5, 3.0]
os.makedirs(outd, exist_ok=True)
ts = [float(l.split()[1]) for l in open(cf) if l.strip() and not l.startswith('#')]
cap = cv2.VideoCapture(src)
def fr(t):
    cap.set(cv2.CAP_PROP_POS_MSEC, t * 1000); ok, f = cap.read()
    return cv2.resize(f, (640, 360), interpolation=cv2.INTER_AREA) if ok else np.zeros((360, 640, 3), np.uint8)
rows = []
for t in ts:
    row = []
    for dt in dts:
        f = fr(t + dt); lab = f'{int(t//60)}:{t%60:04.1f} {dt:+.1f}'
        cv2.putText(f, lab, (6, 24), 0, 0.7, (0, 0, 0), 4); cv2.putText(f, lab, (6, 24), 0, 0.7, (255, 255, 255), 2)
        row.append(f)
    rows.append(np.hstack(row))
for i in range(0, len(rows), 3):
    blk = rows[i:i + 3]
    while len(blk) < 3: blk.append(np.zeros_like(rows[0]))
    cv2.imwrite(f'{outd}/g{i//3+1:02d}.jpg', np.vstack(blk), [cv2.IMWRITE_JPEG_QUALITY, 82])
print(len(rows), 'jugadas,', (len(rows) + 2) // 3, 'hojas')
