# Cámara en trípode que gira y hace zoom: alinea cada fotograma con uno de referencia.
# Idea de iryanlee21-a11y/nfl-3d-replay (MIT), cambiada: como la cámara no se desplaza, vale cualquier punto
# del fondo (edificio, valla, césped), no solo el suelo, y se ancla directo a la referencia sin arrastrar error.
import cv2, numpy as np
W, HH = 1280, 720
def mascara(f, cajas=()):
    m = np.full(f.shape[:2], 255, np.uint8); m[:60, :320] = 0; m[495:700, 30:1270] = 0; m[-30:] = 0      # rótulos de la emisión
    for b in cajas: m[max(int(b[1])-8, 0):int(b[3])+8, max(int(b[0])-8, 0):int(b[2])+8] = 0
    return m
S = cv2.SIFT_create(5000, contrastThreshold=.02); S2 = cv2.SIFT_create(1500, contrastThreshold=.02); B = cv2.BFMatcher()
def puntos(f, cajas=(), rapido=False):      # rapido: 3 veces menos puntos, para los fotogramas de dentro de la jugada
    return (S2 if rapido else S).detectAndCompute(cv2.cvtColor(f, cv2.COLOR_BGR2GRAY), mascara(f, cajas))
def alinea(a, b):
    """homografía de a -> b y número de puntos que la confirman"""
    if a[1] is None or b[1] is None: return None, 0
    g = [m for m, n in (p for p in B.knnMatch(a[1], b[1], k=2) if len(p) == 2) if m.distance < .72*n.distance]
    if len(g) < 12: return None, len(g)
    H, i = cv2.findHomography(np.float32([a[0][m.queryIdx].pt for m in g]), np.float32([b[0][m.trainIdx].pt for m in g]), cv2.USAC_MAGSAC, 3.0, maxIters=5000, confidence=.999)
    return H, 0 if H is None else int(i.sum())
