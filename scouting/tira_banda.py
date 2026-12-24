# Hojas para revisar quien ataca: por jugada, la franja del campo en el snap-0.3 y +2 s. 2 jugadas por hoja.
# uso: python tira_banda.py <video> <cand.txt> <carpeta> <y0> <y1> [dts]
import cv2, numpy as np, sys, os
src, cf, outd, y0, y1 = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4]), int(sys.argv[5])
dts = [float(x) for x in sys.argv[6].split(',')] if len(sys.argv) > 6 else [-0.3, 2.0]
os.makedirs(outd, exist_ok=True)
ts = [float(l.split()[1]) for l in open(cf) if l.strip() and not l.startswith('#') and 'snaps' not in l]
cap = cv2.VideoCapture(src)
def fr(t):
    cap.set(cv2.CAP_PROP_POS_MSEC, t * 1000); ok, f = cap.read(); return f
tiles = []
for i, t in enumerate(ts):
    col = []
    for dt in dts:
        f = fr(t + dt)[y0:y1].copy()
        lab = f'#{i+1}  {int(t//60)}:{t%60:04.1f}  {dt:+.1f}s'
        cv2.putText(f, lab, (8, 30), 0, 0.9, (0,0,0), 5); cv2.putText(f, lab, (8, 30), 0, 0.9, (255,255,255), 2)
        col.append(f)
    tiles.append(np.vstack(col + [np.zeros((8, 1920, 3), np.uint8)]))
for i in range(0, len(tiles), 2):
    cv2.imwrite(f'{outd}/b{i//2+1:02d}.jpg', np.vstack(tiles[i:i+2]), [cv2.IMWRITE_JPEG_QUALITY, 85])
print(len(tiles), 'jugadas')
