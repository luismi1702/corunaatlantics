# Detección con la tarjeta gráfica y ficha de aspecto de cada jugador (camiseta / pantalón / botas).
# uso (dentro de la carpeta del partido):
#   C:/Users/luism/venvs/scouting-gpu/Scripts/python.exe ../../detectar_gpu.py <video> <tag> [<tag> ...]
# Escribe detg_<tag>.json, 1 s antes del snap y 6 s después. Necesita H.npy y res2_<tag>.json (para el encuadre).
import sys, json, time, cv2, numpy as np, torch
from ultralytics import YOLO
vid, tags = sys.argv[1], sys.argv[2:]; H = np.load('H.npy'); Hi = np.linalg.inv(H)
M = YOLO('../../yolo11m.pt'); cap = cv2.VideoCapture(vid); vw, vh = cap.get(3), cap.get(4); e = vw/1920
def ficha(c):
    """histograma Lab de tres franjas: camiseta, pantalón y piernas/botas"""
    h, w = c.shape[:2]; c = cv2.cvtColor(c[:, int(.15*w):max(int(.85*w), int(.15*w)+1)], cv2.COLOR_BGR2LAB); out = []
    for a, b in ((.15, .48), (.48, .70), (.70, 1)):
        z = c[int(a*h):max(int(b*h), int(a*h)+1)].reshape(-1, 3).astype(np.float32)
        q = np.histogramdd(z, bins=(5, 5, 5), range=((0, 256), (96, 160), (96, 160)))[0].ravel(); out.append(q/max(q.sum(), 1))
    return [round(float(x), 3) for x in np.concatenate(out)]
for tag in tags:
    t0 = time.time(); m, s = tag.split('_'); S0 = int(m)*60 + float(s); r = json.load(open(f'res2_{tag}.json')); q = []
    for v in r['tray'].values():
        for t, x, y in v: z = Hi @ [x, y, 1]; q.append(z[:2]/z[2]*e)
    for x in (0, 25):
        for y in (r['los']-7*r['dir'], r['los']+28*r['dir']): z = Hi @ [x, min(max(y, 0), 62), 1]; q.append(z[:2]/z[2]*e)
    q = np.array(q); x0, y0 = np.maximum(q.min(0) - [60*e, 120*e], 0).astype(int); x1, y1 = np.minimum(q.max(0) + [60*e, 40*e], [vw, vh]).astype(int)
    cap.set(cv2.CAP_PROP_POS_MSEC, (S0-1)*1000); F = []
    for n in range(210):
        ok, f = cap.read()
        if not ok: break
        F.append(cv2.resize(f[y0:y1, x0:x1], None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC))
    out = []
    for k in range(0, len(F), 4):
        for j, R in enumerate(M.predict(F[k:k+4], classes=[0], conf=.12, iou=.75, imgsz=1600, half=True, device=0, verbose=False)):
            g = F[k+j]; fr = []
            for b, p in zip(R.boxes.xyxy.cpu().numpy(), R.boxes.conf.cpu().numpy()):
                c = g[int(b[1]):int(b[3]), int(b[0]):int(b[2])]
                if c.shape[0] < 12 or c.shape[1] < 6: continue
                u = cv2.cvtColor(c[int(.15*c.shape[0]):int(.5*c.shape[0]), int(.2*c.shape[1]):int(.8*c.shape[1])], cv2.COLOR_BGR2HSV).reshape(-1, 3)
                b = b/2 + [x0, y0, x0, y0]; X, Y = cv2.perspectiveTransform(np.float32([[[(b[0]+b[2])/2/e, b[3]/e]]]), H)[0][0]
                if not (-1.5 < X < 26.5 and -3 < Y < 73): continue
                fr.append(dict(box=[round(float(v), 1) for v in b], X=float(X), Y=float(Y), c=float(p), az=float(((u[:, 0] > 100) & (u[:, 0] < 130) & (u[:, 1] > 100)).mean()),
                     bl=float(((u[:, 1] < 80) & (u[:, 2] > 140)).mean()), f=ficha(c)))
            out.append(dict(t=round((k+j)/30-1, 3), d=fr))
    json.dump(out, open(f'detg_{tag}.json', 'w')); print(tag, len(out), 'fotogramas', round(time.time()-t0, 1), 's', 'VRAM', round(torch.cuda.max_memory_allocated()/1e9, 1), 'GB', flush=True)
