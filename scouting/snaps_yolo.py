# Snaps en videos con camara que gira: YOLO a 5 fps, movimiento de las personas descontando
# el de la camara (mediana de los desplazamientos). Senal = n.o de personas que se mueven deprisa.
# uso: <venv>/python snaps_yolo.py <video> <salida.npy> [fps]
import sys, cv2, numpy as np, time
from ultralytics import YOLO
from scipy.optimize import linear_sum_assignment
vid, out = sys.argv[1], sys.argv[2]; FPS = float(sys.argv[3]) if len(sys.argv) > 3 else 5
M = YOLO(__file__.replace('snaps_yolo.py', 'yolo11m.pt'))
cap = cv2.VideoCapture(vid); nat = cap.get(cv2.CAP_PROP_FPS); paso = max(1, round(nat / FPS))
dets = []; i = 0; buf = []; t0 = time.time()
def run(b):
    for R in M.predict(b, classes=[0], conf=.2, imgsz=1920, half=True, device=0, verbose=False):
        x = R.boxes.xyxy.cpu().numpy(); dets.append(np.c_[(x[:,0]+x[:,2])/2, x[:,3], x[:,3]-x[:,1]] if len(x) else np.zeros((0,3)))
while True:
    ok = cap.grab()
    if not ok: break
    if i % paso == 0:
        ok, f = cap.retrieve(); buf.append(f)
        if len(buf) == 8: run(buf); buf = []
    i += 1
if buf: run(buf)
sig = [0]
for a, b in zip(dets[:-1], dets[1:]):
    if len(a) < 3 or len(b) < 3: sig.append(0); continue
    D = np.linalg.norm(a[:, None, :2] - b[None, :, :2], axis=2)
    r, c = linear_sum_assignment(D); ok = D[r, c] < 80
    if ok.sum() < 3: sig.append(0); continue
    d = b[c[ok], :2] - a[r[ok], :2]; d = d - np.median(d, 0)
    v = np.linalg.norm(d, axis=1) / np.maximum(a[r[ok], 2], 10)   # en alturas de persona por paso
    sig.append(float((v > 0.12).sum()))
np.save(out, np.array(sig)); np.save(out.replace('.npy', '_det.npy'), np.array(dets, dtype=object), allow_pickle=True)
print(len(sig), 'pasos', round(time.time() - t0), 's')
