# Secuencia densa para calibrar: fotogramas cada PASO s entre t0 y t1, franja y0-y1, en 2 columnas
# uso: python secuencia.py <video> <t0> <t1> <paso> <y0> <y1> <salida.jpg> [ancho_col]
import cv2, numpy as np, sys
v, t0, t1, p, y0, y1, out = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6]), sys.argv[7]
W = int(sys.argv[8]) if len(sys.argv) > 8 else 1280
cap = cv2.VideoCapture(v); fs = []; t = t0
while t <= t1:
    cap.set(cv2.CAP_PROP_POS_MSEC, t*1000); ok, f = cap.read()
    f = cv2.resize(f[y0:y1], None, fx=W/1920, fy=W/1920, interpolation=cv2.INTER_AREA)
    lab = f'{int(t//60)}:{t%60:04.1f}'; cv2.putText(f, lab, (5, 22), 0, .7, (0,0,0), 4); cv2.putText(f, lab, (5, 22), 0, .7, (255,255,255), 2)
    fs.append(np.pad(f, ((0,3),(0,0),(0,0)))); t += p
h = (len(fs)+1)//2; c1 = np.vstack(fs[:h]); c2 = np.vstack(fs[h:] + [np.zeros_like(fs[0])]*(h-len(fs[h:])))
cv2.imwrite(out, np.hstack([c1, np.zeros((c1.shape[0], 8, 3), np.uint8), c2]), [cv2.IMWRITE_JPEG_QUALITY, 85])
