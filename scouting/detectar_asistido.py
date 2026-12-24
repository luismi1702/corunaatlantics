# Detección para el seguimiento asistido. uso: python ../../detectar_asistido.py <tag> <video> [segundos tras el snap]
# Escribe det_<tag>.json y hojas numeradas asist_<tag>_N.jpg (cada 0,5 s) para decir a ojo quién es quién.
import sys, json, cv2, numpy as np
from ultralytics import YOLO
tag, vid = sys.argv[1:3]; DUR = float(sys.argv[3]) if len(sys.argv) > 3 else 6
m, s = tag.split('_'); S0 = int(m)*60 + float(s); H = np.load('H.npy'); Hi = np.linalg.inv(H)
cap = cv2.VideoCapture(vid); vw, vh = cap.get(3), cap.get(4); e = vw/1920
r = json.load(open(f'res2_{tag}.json')); q = []
for v in r['tray'].values():
    for t, x, y in v: z = Hi @ [x, y, 1]; q.append(z[:2]/z[2]*e)
q = np.array(q); x0, y0 = np.maximum(q.min(0) - [130*e, 130*e], 0).astype(int); x1, y1 = np.minimum(q.max(0) + [130*e, 60*e], [vw, vh]).astype(int)
M = YOLO('../../yolo11m.pt'); cap.set(cv2.CAP_PROP_POS_MSEC, (S0-1)*1000); out = []; hojas = []
for n in range(int((DUR+1)*30)):
    ok, f = cap.read()
    if not ok: break
    c = f[y0:y1, x0:x1]; g = cv2.resize(c, None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC); fr = []
    for b, p in zip(*(lambda z: (z.xyxy.numpy(), z.conf.numpy()))(M.predict(g, classes=[0], conf=.12, iou=.75, imgsz=1600, verbose=False)[0].boxes)):
        b = b/2; w = g[int(2*(b[1]+.15*(b[3]-b[1]))):int(2*(b[1]+.5*(b[3]-b[1]))), int(2*(b[0]+.2*(b[2]-b[0]))):int(2*(b[2]-.2*(b[2]-b[0])))]
        hs = cv2.cvtColor(w, cv2.COLOR_BGR2HSV).reshape(-1, 3) if w.size else np.zeros((1, 3))
        az = float(((hs[:, 0] > 100) & (hs[:, 0] < 130) & (hs[:, 1] > 100)).mean()); bl = float(((hs[:, 1] < 80) & (hs[:, 2] > 140)).mean())
        px = [float(b[0]+x0), float(b[1]+y0), float(b[2]+x0), float(b[3]+y0)]
        X, Y = cv2.perspectiveTransform(np.float32([[[(px[0]+px[2])/2/e, px[3]/e]]]), H)[0][0]
        fr.append(dict(box=px, X=float(X), Y=float(Y), az=az, bl=bl, c=float(p)))
    t = n/30 - 1; out.append(dict(t=round(t, 3), d=fr))
    if n % 15 == 0 and t >= 0:
        K = 1500/c.shape[1]; G = cv2.resize(c, None, fx=K, fy=K, interpolation=cv2.INTER_CUBIC)
        for i, o in enumerate(fr):
            b = [int((o['box'][j]-(x0, y0)[j % 2])*K) for j in range(4)]; cv2.rectangle(G, b[:2], b[2:], (0, 255, 255), 1); P = (b[0], b[1]-4 if i % 2 else b[3]+16)
            cv2.putText(G, str(i), P, 0, .6, (0, 0, 0), 4); cv2.putText(G, str(i), P, 0, .6, (0, 255, 255), 2)
        ys = [int((o['box'][j]-y0)*K) for o in fr for j in (1, 3)]; cv2.putText(G, f'+{t:.1f}', (10, max(min(ys)-5, 30)), 0, 1, (0, 0, 255), 3)
        hojas.append(G[max(min(ys)-40, 0):max(ys)+30])
json.dump(out, open(f'det_{tag}.json', 'w'))
for k in range(0, len(hojas), 3): cv2.imwrite(f'asist_{tag}_{k//3}.jpg', np.vstack(hojas[k:k+3]))
print(len(out), 'fotogramas', len(hojas), 'momentos')
