# Detección en vídeo con cámara que gira/hace zoom desde un trípode. Usa camara_movil.py y H_ref.npy (px de referencia -> yardas).
# uso (carpeta del partido): <venv>/python ../../detectar_movil.py <video> <segundo de referencia> tag:segundo ...
# Si en la carpeta está R_snaps.json (homografía de cada snap a la referencia, de chk/mosaico.py) la usa y no alinea.
# Las jugadas que ya tienen detm_<tag>.json se saltan, así que se puede relanzar.
# Escribe detm_<tag>.json: 15 fotogramas/s de -1 a +6 s, con cajas, posición en yardas, color y la homografía de cada uno.
import sys, os, json, time, cv2, numpy as np; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import camara_movil as C
from ultralytics import YOLO
from detectar_ficha import ficha
vid, tr = sys.argv[1], float(sys.argv[2]); J = [(a.split(':')[0], float(a.split(':')[1])) for a in sys.argv[3:]]
cap = cv2.VideoCapture(vid); M = YOLO(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'yolo11m.pt')); HF = np.load('H_ref.npy')
def fr(t): cap.set(cv2.CAP_PROP_POS_MSEC, t*1000); return cap.read()[1]
def cajas(f): return M.predict(f, classes=[0], conf=.15, iou=.75, imgsz=1280, device=0, verbose=False)[0].boxes
def pt(f): return C.puntos(f, cajas(f).xyxy.cpu().numpy())
if os.path.exists('R_snaps.json'):                              # alineaciones ya hechas (mosaico): no se guardan las 65 a la vez en memoria
    RS = json.load(open('R_snaps.json')); R = {tag: (None, np.array(RS[tag])) for tag, _ in J if tag in RS}; falta = []
else:
    R = {'ref': (pt(fr(tr)), np.eye(3))}; K = {tag: pt(fr(t)) for tag, t in J}; falta = [t for t, _ in J]
while falta:                                                    # encaja cada jugada con la que mejor case de las ya encajadas
    b = max(((C.alinea(K[t], R[u][0]), t, u) for t in falta for u in R), key=lambda z: z[0][1])
    if b[0][1] < 40: print('SIN ENCAJAR', falta); break
    R[b[1]] = (K[b[1]], R[b[2]][1]@b[0][0]); falta.remove(b[1]); print(b[1], 'encaja con', b[2], b[0][1], 'puntos', flush=True)
for tag, t in J:
    if tag not in R: continue
    if os.path.exists(f'detm_{tag}.json'): continue
    base, HB = R[tag]
    if base is None: base = pt(fr(t))
    t0 = time.time(); cap.set(cv2.CAP_PROP_POS_MSEC, (t-1)*1000); out = []; malos = 0; ult = None
    for n in range(210):
        ok, f = cap.read()
        if not ok: break
        if n % 2: continue
        B = cajas(f); P = C.puntos(f, B.xyxy.cpu().numpy(), True); H, k = C.alinea(P, base)
        if k < 60 and ult is not None:
            H2, k2 = C.alinea(P, ult[0])
            if k2 > k: H, k = (ult[1]@H2, k2) if H2 is not None else (None, 0)
        if H is None or k < 25: malos += 1; continue
        ult = (P, H); G = HB@H; d = []
        for b, p in zip(B.xyxy.cpu().numpy(), B.conf.cpu().numpy()):
            c = f[int(b[1]):int(b[3]), int(b[0]):int(b[2])]
            if c.shape[0] < 20 or c.shape[1] < 8: continue
            X, Y = cv2.perspectiveTransform(np.float32([[[(b[0]+b[2])/2, b[3]]]]), HF@G)[0][0]
            if not (-2 < X < 27 and -12 < Y < 63): continue
            z = c[int(.17*c.shape[0]):int(.48*c.shape[0]), int(.22*c.shape[1]):int(.78*c.shape[1])]; u = cv2.cvtColor(z, cv2.COLOR_BGR2HSV).reshape(-1, 3).astype(int); g = cv2.cvtColor(z, cv2.COLOR_BGR2GRAY).astype(float)
            d.append(dict(box=[round(float(v), 1) for v in b], X=round(float(X), 2), Y=round(float(Y), 2), c=round(float(p), 3), az=round(float(((u[:, 0] > 100) & (u[:, 0] < 140) & (u[:, 1] > 70) & (u[:, 2] < 150)).mean()), 2),
                bl=round(float(((u[:, 1] < 60) & (u[:, 2] > 150)).mean()), 2), raya=round(float(np.abs(np.diff(g, axis=1)).mean()), 1), f=ficha(c)))
        out.append(dict(t=round(n/30-1, 3), pts=k, G=G.tolist(), d=d))
    json.dump(out, open(f'detm_{tag}.json', 'w')); print(tag, len(out), 'fotogramas', malos, 'sin alinear', 'puntos mín', min(o['pts'] for o in out), round(time.time()-t0, 1), 's', flush=True)
