# Seguimiento automático con etiquetas (idea de Luis, 14 dic 2026): en el snap están todos colocados y casi quietos,
# así que ahí se decide quién es C, QB, X, Y, Z (como en el playbook) y los 5 defensas, y se guarda la ficha de cada uno.
# uso: python ../../seguir_auto.py <tag> <ancho del vídeo> [--comparar]   lee detg_<tag>.json, escribe res3a_<tag>.json
import sys, json, os, numpy as np
from scipy.optimize import linear_sum_assignment
tag = sys.argv[1]; e = float(sys.argv[2])/1920; FPS = 15 if '--movil' in sys.argv else 30; D = json.load(open(f'detg_{tag}.json')); r0 = json.load(open(f'res2_{tag}.json'))
man = json.load(open('ataque_manual.json')) if os.path.exists('ataque_manual.json') else {}
ataca, dr, los = man.get(tag, r0['ataca']), r0['dir'], r0['los']; H = np.load('H.npy'); Hi = np.linalg.inv(H)
T = np.array([o['t'] for o in D]); K0 = int(np.argmin(abs(T))); avisos = []
yd = lambda p: (lambda q: q[:2]/q[2])(H @ [p[0]/e, p[1]/e, 1])
pie = lambda b: np.array([(b[0]+b[2])/2, b[3]])
F = lambda o: np.array(o['f']); parec = lambda a, b: np.mean([np.sqrt(max(0, 1-np.sum(np.sqrt(a[i:i+125]*b[i:i+125])))) for i in (0, 125, 250)])
def iou(a, b):
    w = min(a[2], b[2])-max(a[0], b[0]); h = min(a[3], b[3])-max(a[1], b[1])
    return 0 if w <= 0 or h <= 0 else w*h/((a[2]-a[0])*(a[3]-a[1])+(b[2]-b[0])*(b[3]-b[1])-w*h)
for o in D:                                                  # cajas repetidas sobre la misma persona
    d = sorted(o['d'], key=lambda z: -z['c']); L = []
    for z in d:
        if all(iou(z['box'], k['box']) < .72 for k in L): L.append(z)
    o['d'] = L
# --- 1. el snap: grupos de detecciones quietas ---
G = []
for k in range(max(K0-18*FPS//30, 0), K0+3):
    for o in D[k]['d']:
        p = np.array(o['box']); best = min(G, key=lambda g: np.abs(g['b']-p).mean(), default=None)
        if best is not None and np.abs(best['b']-p).mean() < 6 and best['k'] != k: best['L'].append(o); best['b'] = .7*best['b']+.3*p; best['k'] = k
        else: G.append(dict(b=p, L=[o], k=k))
for g in G: g['n'] = len(g['L']); g['az'] = np.median([o['az'] for o in g['L']]); g['X'], g['Y'] = yd(pie(g['b'])); g['f'] = np.mean([F(o) for o in g['L']], 0); g['c'] = np.mean([o['c'] for o in g['L']]); g['z'] = (g['Y']-los)*dr
G = [g for g in G if g['n'] >= (3 if FPS == 15 else 5) and 0.2 < g['X'] < 24.8]
if '-v' in sys.argv:
    for g in sorted(G, key=lambda g: g['X']): print('   ', g['n'], 'XY', round(g['X'],1), round(g['Y'],1), 'z', round(g['z'],1), 'az', round(float(g['az']),2), 'c', round(g['c'],2), [round(float(v)) for v in g['b']])
# el equipo lo dice la colocación, no el color: el ataque está en la línea y la defensa detrás. Una caja ancha suele ser C y QB juntos.
val = lambda g: g['c']*min(g['n'], 12)*(.3 if (g['b'][2]-g['b'][0])/(g['b'][3]-g['b'][1]) > .8 else 1)
def elige(L):
    out = []
    for g in sorted(L, key=val, reverse=True):
        if all(iou(g['b'], q['b']) < .5 for q in out): out.append(g)
    return out[:5]
atac = elige([g for g in G if (-7.5 if FPS == 15 else -3) < g['z'] < 1.5]); defn = elige([g for g in G if 1.5 <= g['z'] < 22])
if len(atac) < 5: avisos.append(f'solo veo {len(atac)} atacantes en el snap')
if len(defn) < 5: avisos.append(f'solo veo {len(defn)} defensas en el snap')
par = min(((a, b) for i, a in enumerate(atac) for b in atac[i+1:]), key=lambda p: np.hypot(p[0]['X']-p[1]['X'], p[0]['Y']-p[1]['Y']))
if FPS == 15 and len(atac) > 1 and min(g['z'] for g in atac) < -2.5:      # QB en shotgun: el más atrasado; el center, el que tiene delante
    q = min(atac, key=lambda g: g['z']); par = (q, min((g for g in atac if g is not q), key=lambda g: abs(g['X']-q['X'])))
elif np.hypot(par[0]['X']-par[1]['X'], par[0]['Y']-par[1]['Y']) > 2.2: avisos.append('C y QB no salen juntos')
# --- 2. seguimiento ---
J = [dict(g=g, eq='A', az=ataca == 'azules') for g in atac] + [dict(g=g, eq='D', az=ataca != 'azules') for g in defn]
for j in J:
    p = pie(j['g']['b']); j.update(x=np.array([p[0], p[1], 0, 0.]), P=np.diag([4, 4, .3, .3]), f=j['g']['f'].copy(), miss=0, Z={}, h=j['g']['b'][3]-j['g']['b'][1])
A = np.eye(4); A[0, 2] = A[1, 3] = 1; Q = np.diag([.15, .12, .05, .04])*(1 if FPS == 30 else 5); Hm = np.eye(2, 4)
_y = np.array([(o['box'][3], o['box'][3]-o['box'][1]) for k in D for o in k['d'] if o['c'] > .6]); _p = np.polyfit(_y[:, 0], _y[:, 1], 1)
hexp = (lambda y2: np.polyval(_p, y2)) if FPS == 15 else (lambda y2: .32*(y2*720/(1080*e))-84)        # alto normal de un jugador según lo lejos que está
W_F, MISS = 9.0, 15.0; cruces = []
for k in range(K0, len(D)):
    d = D[k]['d']
    for j in J:
        if k > K0: j['x'] = A@j['x']; j['P'] = A@j['P']@A.T+Q
        if j['miss'] > 6: j['x'][2:] *= .93
    C = np.full((len(J), len(d)+len(J)), 1e4); ap = np.zeros((len(J), len(d)))
    for a, j in enumerate(J):
        C[a, len(d)+a] = MISS
        for b, o in enumerate(d):
            z = pie(o['box']); hh = o['box'][3]-o['box'][1]; corta = hh < .8*hexp(z[1])
            R = np.diag([6, 60 if corta else 8]); S = j['P'][:2, :2]+R; v = z-j['x'][:2]; m = v@np.linalg.solve(S, v)
            if m > 30: continue
            ap[a, b] = parec(j['f'], F(o)); C[a, b] = m*.6+W_F*ap[a, b]+(7 if j['az'] and o['az'] < .05 else 0)+(8 if not j['az'] and o['az'] > .18 else 0)-2*o['c']+(2 if corta else 0)
    for a, b in zip(*linear_sum_assignment(C)):
        j = J[a]
        if b >= len(d): j['miss'] += 1; continue
        o = d[b]; z = pie(o['box']); hh = o['box'][3]-o['box'][1]; corta = hh < .8*hexp(z[1])
        R = np.diag([5, 60 if corta else 7]); S = j['P'][:2, :2]+R; KG = j['P'][:, :2]@np.linalg.inv(S); j['x'] = j['x']+KG@(z-j['x'][:2]); j['P'] = (np.eye(4)-KG@Hm)@j['P']
        j['miss'] = 0; j['Z'][k] = (z, .05 if corta else o['c'])
        solo = all(iou(o['box'], q['box']) < .05 for i, q in enumerate(d) if i != b)
        if solo and ap[a, b] < .5: j['f'] = .95*j['f']+.05*F(o)
        rivales = [C[i, b] for i in range(len(J)) if i != a and J[i]['az'] == j['az']]
        if rivales and min(rivales) < C[a, b]+4 and k > K0+FPS//3: cruces.append((round(float(T[k]), 2), a))
# --- 3. suavizado en yardas ---
N = len(D)-K0
def suaviza(z, w, lam): d = np.diff(np.eye(len(w)), 2, axis=0); return np.linalg.solve(np.diag(w)+lam*d.T@d, w[:, None]*z)
for j in J:
    z = np.zeros((N, 2)); w = np.full(N, 1e-6); z[:] = pie(j['g']['b'])
    for k, (p, c) in j['Z'].items(): z[k-K0] = p; w[k-K0] = c
    q = suaviza(z, w, 30 if FPS == 30 else 3); j['xy'] = suaviza(np.array([yd(p) for p in q]), np.ones(N), 60 if FPS == 30 else 6); j['w'] = w
    v = np.linalg.norm(np.diff(j['xy'], axis=0), axis=1)*FPS*.9144; j['vmax'] = v.max()
# --- 4. etiquetas del playbook ---
at = [j for j in J if j['eq'] == 'A']; pc = [j for j in at if any(j['g'] is g for g in par)]; n1 = min(int(.9*FPS), N-1)
pc.sort(key=lambda j: (np.mean(j['xy'][12*FPS//30:n1+10, 1])-los)*dr); pc[0]['id'], pc[-1]['id'] = 'QB', 'C'; cx = np.mean([j['g']['X'] for j in pc])
wr = sorted((j for j in at if all(j is not p for p in pc)), key=lambda j: abs(j['g']['X']-cx)); iz = [j for j in wr if j['g']['X'] < cx]; de = [j for j in wr if j['g']['X'] >= cx]
if len(wr) == 3 and iz and de: solo, dos = (iz, de) if len(iz) == 1 else (de, iz); solo[0]['id'] = 'X'; dos[0]['id'], dos[1]['id'] = 'Y', 'Z'; form = 'dos y uno (Spread o Twins)'
elif len(wr) == 3: wr[0]['id'], wr[1]['id'], wr[2]['id'] = 'X', 'Y', 'Z'; form = 'tres al mismo lado (Trips o Bunch)'
else:
    form = 'incompleta'
    for n, j in enumerate(wr): j['id'] = f'R{n+1}'
for n, j in enumerate(sorted((j for j in J if j['eq'] == 'D'), key=lambda j: j['g']['X'])): j['id'] = f'D{n+1}'
for j in J:
    if j['vmax'] > 10: avisos.append(f"{j['id']} va a {j['vmax']:.0f} m/s: revisar")
Q2 = {}
for t, a in cruces: Q2.setdefault(J[a]['id'], []).append(t)
t = T[K0:]; json.dump(dict(tag=tag, ataca=ataca, snap=0.0, dir=dr, los=round(float(max(j['g']['Y']*dr for j in at)*dr), 1), formacion=form, avisos=avisos, cruces=Q2,
    nombres={j['id']: j['id'].lstrip('D') for j in J}, ataque={j['id']: [float(v) for v in j['xy'][0]] for j in at}, defensa={j['id']: [float(v) for v in j['xy'][0]] for j in J if j['eq'] == 'D'},
    tray={j['id']: [[float(a), round(float(x), 2), round(float(y), 2)] for a, (x, y) in zip(t, j['xy'])] for j in J}, cobertura_seg={j['id']: round(float((j['w'] > .04).mean()), 2) for j in J},
    visto={j['id']: [bool(v > .04) for v in j['w']] for j in J}), open(f'res3a_{tag}.json', 'w'))
print(tag, form, '| avisos:', avisos, '| cruces dudosos:', {i: (min(v), max(v), len(v)) for i, v in Q2.items()})
if '--comparar' in sys.argv:
    R = json.load(open(f'res3_{tag}.json')); ig = dict(A1='Z', A2='Y', A5='X', C='C', QB='QB', D1='D1', D2='D2', D3='D3', D4='D4', D5='D5'); tot = []
    M = {a: np.array(v) for a, v in R['tray'].items()}; U = {j['id']: j['xy'] for j in J}
    for a, b in ig.items():
        if b not in U: print('  falta', b); continue
        m = M[a]; er = []
        for i, tt in enumerate(t):
            if tt > m[-1, 0]: break
            er.append(np.hypot(*(U[b][i]-m[np.argmin(abs(m[:, 0]-tt)), 1:])))
        er = np.array(er); tot.append((er < 2).mean()); mal = t[:len(er)][er > 2]; print(f'  {b}: bien {100*(er<2).mean():.0f} %, error medio {np.median(er):.1f} yd', f'mal desde {mal[0]:.1f} s hasta {mal[-1]:.1f}' if len(mal) else '')
    print('  TOTAL bien', round(100*np.mean(tot)), '%')
