"""Patrón de la camiseta (cm) -> malla de dos paneles cosidos (tmp/malla.json)."""
import json, pathlib
import numpy as np
from scipy.spatial import Delaunay, cKDTree
from matplotlib.path import Path

aqui = pathlib.Path(__file__).resolve().parent
PASO = 0.95


def bez(a, b, c, n=12):
    t = np.linspace(0, 1, n)[:, None]
    a, b, c = map(np.float64, (a, b, c))
    return (1 - t) ** 2 * a + 2 * t * (1 - t) * b + t ** 2 * c


def remuestra(p):
    d = np.r_[0, np.cumsum(np.hypot(*np.diff(p, axis=0).T))]
    n = max(2, round(d[-1] / PASO) + 1)
    s = np.linspace(0, d[-1], n)
    return np.c_[np.interp(s, d, p[:, 0]), np.interp(s, d, p[:, 1])]


# Mitad derecha. (tramo, cosido)
hombro = np.vstack([[[9.5, 74]], bez((22, 70.5), (30, 67), (43, 49))])
puno = np.float64([[43, 49], [30.5, 40.5]])
sisa = np.vstack([[[30.5, 40.5]], bez((29, 43.5), (27, 46.5), (26.6, 42)), bez((26.6, 42), (25.4, 22), (27, 1.5))])
bajo = bez((27, 1.5), (14, -0.5), (0, -0.5))
cuello = {"F": np.float64([[0, 57.5], [9.5, 74]]), "B": bez((0, 71.6), (7, 71.6), (9.5, 74))}


def panel(k):
    media, cos = [], []
    for tr, c in ((cuello[k], 0), (hombro, 1), (puno, 0), (sisa, 1), (bajo, 0)):
        r = remuestra(tr)
        for i, q in enumerate(r[:-1]):
            media.append(q); cos.append(c or (i == 0 and len(media) > 1))
    media.append([0, -0.5]); cos.append(0)
    media, cos = np.array(media), np.array(cos, bool)
    izq = media[1:-1][::-1] * [-1, 1]
    borde = np.vstack([media, izq])
    cos = np.r_[cos, cos[1:-1][::-1]]
    poly = Path(borde)
    x = np.arange(-46, 46, PASO); y = np.arange(-2, 76, PASO * .866)
    g = np.array([(a + (j % 2) * PASO / 2, b) for j, b in enumerate(y) for a in x])
    g = g + np.random.default_rng(3).uniform(-.12, .12, g.shape)
    g = g[poly.contains_points(g)]
    g = g[cKDTree(borde).query(g)[0] > PASO * .62]
    P = np.vstack([borde, g])
    T = Delaunay(P).simplices
    T = T[poly.contains_points(P[T].mean(1))]
    a, b, c = P[T[:, 0]], P[T[:, 1]], P[T[:, 2]]
    ar = (b[:, 0] - a[:, 0]) * (c[:, 1] - a[:, 1]) - (b[:, 1] - a[:, 1]) * (c[:, 0] - a[:, 0])
    T = np.where((ar < 0)[:, None], T[:, [0, 2, 1]], T)[np.abs(ar) > .02]
    return P, T, np.r_[cos, np.zeros(len(g), bool)]


PF, TF, cF = panel("F")
PB, TB, cB = panel("B")
# soldar costuras: los puntos cosidos del panel trasero son los mismos que los del delantero
idx = -np.ones(len(PB), int)
fc = np.where(cF)[0]
d, j = cKDTree(PF[fc]).query(PB)
sold = cB & (d < 1e-6)
idx[sold] = fc[j[sold]]
idx[~sold] = len(PF) + np.arange((~sold).sum())
P2 = np.vstack([PF, PB[~sold]])
tb = idx[TB][:, [0, 2, 1]]            # el trasero mira a -z
lado = np.r_[np.ones(len(PF)), -np.ones((~sold).sum())]
lado[fc] = 0
print("vértices", len(P2), "triángulos", len(TF) + len(TB), "cosidos", sold.sum(), "de", cB.sum())
json.dump(dict(p=P2.round(4).tolist(), lado=lado.tolist(), tf=TF.tolist(), tb=tb.tolist(),
               uvf=PF.round(4).tolist(), uvb=PB.round(4).tolist(), idxb=idx.tolist()), open(aqui / "tmp/malla.json", "w"))
