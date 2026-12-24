# Como mov.py, pero para videos grabados a mano (la camara sigue la jugada y hace zoom):
# antes de comparar dos fotogramas estima el movimiento de la camara (similitud con RANSAC
# sobre puntos seguidos con Lucas-Kanade) y lo descuenta, asi solo queda lo que se mueve
# de verdad. No usa H.npy: el campo no esta calibrado.
# uso: python mov_cam.py <video> <salida.npy>     (10 fps, 640x360 gris)
# Guarda la senal de movimiento y, en <salida>_cam.npy, cuanto se movio la camara (px/frame).
import subprocess, numpy as np, cv2, sys, time
src, out = sys.argv[1], sys.argv[2]
W, Hh = 640, 360
Y0 = int(Hh * 0.35)          # por encima: arboles y cielo, solo sirven para la camara
cmd = ['ffmpeg', '-nostdin', '-loglevel', 'error', '-i', src, '-vf', f'fps=10,scale={W}:{Hh},format=gray', '-f', 'rawvideo', '-']
p = subprocess.Popen(cmd, stdout=subprocess.PIPE, bufsize=10**8)
prev = None; sig = []; cam = []; t0 = time.time()
while True:
    b = p.stdout.read(W * Hh)
    if len(b) < W * Hh: break
    f = cv2.GaussianBlur(np.frombuffer(b, np.uint8).reshape(Hh, W), (5, 5), 0)
    if prev is None:
        sig.append(0); cam.append(0); prev = f; continue
    pts = cv2.goodFeaturesToTrack(prev, 400, 0.01, 8)
    M = None
    if pts is not None and len(pts) > 20:
        nxt, st, _ = cv2.calcOpticalFlowPyrLK(prev, f, pts, None)
        ok = st.ravel() == 1
        if ok.sum() > 20:
            M, _ = cv2.estimateAffinePartial2D(pts[ok], nxt[ok], method=cv2.RANSAC, ransacReprojThreshold=2)
    if M is None:
        sig.append(np.nan); cam.append(np.nan); prev = f; continue
    w = cv2.warpAffine(prev, M, (W, Hh), borderValue=0)
    valid = cv2.warpAffine(np.ones_like(prev), M, (W, Hh), borderValue=0)
    d = cv2.absdiff(f, w)[Y0:]; v = valid[Y0:]
    sig.append(float(((d > 18) & (v > 0)).sum()) / 20.0)
    cam.append(float(np.hypot(M[0, 2], M[1, 2]) + 300 * abs(np.sqrt(abs(np.linalg.det(M[:, :2]))) - 1)))
    prev = f
np.save(out, np.array(sig)); np.save(out.replace('.npy', '_cam.npy'), np.array(cam))
print(len(sig) / 10, 's de video en', round(time.time() - t0, 1), 's')
