# recalcula la senal de snaps_yolo.py desde las detecciones guardadas, con otro umbral
import numpy as np, sys
from scipy.optimize import linear_sum_assignment
dets = np.load(sys.argv[1], allow_pickle=True); U = float(sys.argv[2]); out = sys.argv[3]
sig = [0]
for a, b in zip(dets[:-1], dets[1:]):
    if len(a) < 3 or len(b) < 3: sig.append(0); continue
    D = np.linalg.norm(a[:, None, :2] - b[None, :, :2], axis=2)
    r, c = linear_sum_assignment(D); ok = D[r, c] < 80
    if ok.sum() < 3: sig.append(0); continue
    d = b[c[ok], :2] - a[r[ok], :2]; d = d - np.median(d, 0)
    v = np.linalg.norm(d, axis=1) / np.maximum(a[r[ok], 2], 10)
    sig.append(float((v > U).sum()))
np.save(out, np.array(sig))
