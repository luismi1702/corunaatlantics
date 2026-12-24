# Por jugada: fotograma entero (960x540) en snap-0.3 y +2 s, lado a lado. 2 jugadas por hoja.
# uso: python tira_full.py <video> <lista> <carpeta> [dts] ; lista: segundos en la 2a columna
import cv2, numpy as np, sys, os
src, cf, outd = sys.argv[1], sys.argv[2], sys.argv[3]
dts = [float(x) for x in sys.argv[4].split(',')] if len(sys.argv) > 4 else [-0.3, 2.0]
os.makedirs(outd, exist_ok=True)
ts = [float(l.split()[1]) for l in open(cf) if l.strip() and not l.startswith('#') and 'snaps' not in l]
cap = cv2.VideoCapture(src)
def fr(t):
    cap.set(cv2.CAP_PROP_POS_MSEC, t * 1000); ok, f = cap.read(); return cv2.resize(f, (960, 540), interpolation=cv2.INTER_AREA)
rows = []
for i, t in enumerate(ts):
    row = []
    for dt in dts:
        f = fr(t + dt); lab = f'#{i+1}  {int(t//60)}:{t%60:04.1f}  {dt:+.1f}s'
        cv2.putText(f, lab, (8, 30), 0, 0.9, (0,0,0), 5); cv2.putText(f, lab, (8, 30), 0, 0.9, (255,255,255), 2)
        row.append(f)
    rows.append(np.hstack(row))
for i in range(0, len(rows), 2):
    cv2.imwrite(f'{outd}/f{i//2+1:02d}.jpg', np.vstack(rows[i:i+2]), [cv2.IMWRITE_JPEG_QUALITY, 85])
print(len(rows), 'jugadas')
