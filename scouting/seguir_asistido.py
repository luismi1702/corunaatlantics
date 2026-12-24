# Seguimiento con la identidad fijada a ojo cada ~0,5 s (anclas_<tag>.json) y detecciones en medio (det_<tag>.json).
# Ancla = número de la detección en las hojas asist_/zoom_, o [x, y] en píxeles (pies) si está tapado.
# uso: python ../../seguir_asistido.py <tag> <ancho del vídeo>  -> res3_<tag>.json, mismo formato que res2_
import sys, json, numpy as np
from scipy.optimize import linear_sum_assignment
tag = sys.argv[1]; e = float(sys.argv[2])/1920; A = json.load(open(f'anclas_{tag}.json')); D = json.load(open(f'det_{tag}.json'))
H = np.load('H.npy'); T = np.array([o['t'] for o in D]); tmax = max(map(float, A['anclas'])); N = int(np.sum(T <= tmax+.001)); T = T[:N]
def yd(p): q = H @ [p[0]/e, p[1]/e, 1]; return q[:2]/q[2]
pie = lambda b: np.array([(b[0]+b[2])/2, b[3]])
ids = list(A['nombres']); azul = {i: (i[0] == 'D') == (A['ataca'] == 'blancos') for i in ids}; anc = {i: {} for i in ids}
for t, dic in A['anclas'].items():
    k = int(round((float(t)-T[0])*30))
    for i, v in dic.items(): anc[i][k] = pie(D[k]['d'][v]['box']) if isinstance(v, int) else np.array(v, float)
hexp = lambda y2: .32*(y2*720/(1080*e)) - 84                          # altura normal de un jugador según dónde pisa
def suaviza(z, w, lam):                                               # Whittaker de orden 2
    n = len(w); d = np.diff(np.eye(n), 2, axis=0); return np.linalg.solve(np.diag(w)+lam*d.T@d, w[:, None]*z)
P = {i: np.column_stack([np.interp(range(N), sorted(a), [a[k][c] for k in sorted(a)]) for c in (0, 1)]) for i, a in anc.items()}
for vuelta in range(4):
    Z = {i: np.zeros((N, 2)) for i in ids}; Wt = {i: np.full(N, 1e-6) for i in ids}; gate = [16, 12, 10, 9][vuelta]
    for k in range(N):
        d = D[k]['d']; C = np.full((len(ids), len(d)), 1e3)
        for a, i in enumerate(ids):
            for b, o in enumerate(d):
                r = np.linalg.norm((pie(o['box'])-P[i][k])*[1, 1.3])
                if r < gate: C[a, b] = r + (6 if azul[i] and o['az'] < .05 else 0) + (8 if not azul[i] and o['az'] > .15 else 0)
        for a, b in zip(*linear_sum_assignment(C)):
            if C[a, b] > gate+2: continue
            i, o = ids[a], d[b]; bx = o['box']; h = bx[3]-bx[1]; caido = T[k] >= A.get('caidos', {}).get(i, 99)
            Z[i][k] = pie(bx); Wt[i][k] = o['c'] if caido or h > .8*hexp(bx[3]) else .05
    for i in ids:
        for k, p in anc[i].items(): Z[i][k] = p; Wt[i][k] = 3
        P[i] = suaviza(Z[i], Wt[i], 30)
tray = {}; real = {}
for i in ids:
    Y = np.array([yd(p) for p in P[i]]); Y = suaviza(Y, np.ones(N), 60); real[i] = round(float((Wt[i] > .04).mean()), 2)
    tray[i] = [[round(float(t), 3), round(float(x), 2), round(float(y), 2)] for t, (x, y) in zip(T, Y)]
    v = np.linalg.norm(np.diff(Y, axis=0), axis=1)*30*.9144; print(i, 'visto', real[i], 'vel máx', round(v.max(), 1), 'm/s')
p0 = {i: tray[i][int(round(-T[0]*30))][1:] for i in ids}
json.dump(dict(tag=tag, ataca=A['ataca'], snap=0.0, dir=A['dir'], los=round(max(p0[i][1]*A['dir'] for i in ids if i[0] != 'D')*A['dir'], 1), nombres=A['nombres'], caidos=A.get('caidos', {}),
     ataque={i: p0[i] for i in ids if i[0] != 'D'}, defensa={i: p0[i] for i in ids if i[0] == 'D'}, tray=tray, cobertura_seg=real,
     visto={i: [bool(x > .04) for x in Wt[i]] for i in ids}), open(f'res3_{tag}.json', 'w'))
