"""Ficha de aspecto de un jugador: histograma Lab de camiseta, pantalón y piernas."""
import cv2, numpy as np
def ficha(c):
    h, w = c.shape[:2]; c = cv2.cvtColor(c[:, int(.15*w):max(int(.85*w), int(.15*w)+1)], cv2.COLOR_BGR2LAB); out = []
    for a, b in ((.15, .48), (.48, .70), (.70, 1)):
        z = c[int(a*h):max(int(b*h), int(a*h)+1)].reshape(-1, 3).astype(np.float32)
        q = np.histogramdd(z, bins=(5, 5, 5), range=((0, 256), (96, 160), (96, 160)))[0].ravel(); out.append(q/max(q.sum(), 1))
    return [round(float(x), 3) for x in np.concatenate(out)]
