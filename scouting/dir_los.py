# Cámara móvil: decide la dirección del ataque y la línea de scrimmage de cada jugada a partir de detm_<tag>.json
# y de quién ataca en lista.txt, y deja res2_<tag>.json listo para seguir_auto.py --movil. Sin tocar nada a mano.
# uso (carpeta del partido): python ../../dir_los.py <color del equipo "ata": azul|oscuro|blanco> [segundo del descanso]
# El equipo se separa por el color de la camiseta en el snap (az = azul, bl = blanco; oscuro = ni lo uno ni lo otro).
import sys, json, os, numpy as np, subprocess
col = sys.argv[1]; L = json.load(open('lista.txt')); PY = sys.executable; AQUI = os.path.dirname(os.path.abspath(__file__))
def es(z, c): return z['az'] > .15 if c == 'azul' else (z['bl'] > .25 if c == 'blanco' else (z['az'] < .08 and z['bl'] < .15))
otro = {'azul': 'oscuro', 'oscuro': 'azul', 'blanco': 'oscuro'}[col]
desc = float(sys.argv[2]) if len(sys.argv) > 2 else None        # segundo del descanso: cada equipo cambia de lado
res = {}
for tag, t, q in L:
    if not os.path.exists(f'detm_{tag}.json'): print(tag, 'sin detm'); continue
    D = json.load(open(f'detm_{tag}.json')); fr = [o for o in D if -.4 <= o['t'] <= .05] or D[:6]
    ca, cd = (col, otro) if q == 'ata' else (otro, col)
    A = [z for o in fr for z in o['d'] if es(z, ca) and 0 <= z['X'] <= 25]; B = [z for o in fr for z in o['d'] if es(z, cd) and 0 <= z['X'] <= 25]
    k = (q, desc is not None and t > desc)
    if len(A) >= 3 and len(B) >= 3:
        ya, yb = np.median([z['Y'] for z in A]), np.median([z['Y'] for z in B]); res[tag] = (k, 1 if yb > ya else -1, A)
    else: res[tag] = (k, None, None)
# la dirección de cada equipo en cada parte es la de la mayoría: corrige las que el color lee al revés y rellena las que no lee
may = {}
for k, dr, _ in res.values():
    if dr: may.setdefault(k, []).append(dr)
may = {k: (1 if sum(v) > 0 else -1) for k, v in may.items()}
for tag, t, q in L:
    if tag not in res: continue
    k, dr0, A = res[tag]; dr = may.get(k, dr0)
    if dr is None: print(tag, 'sin dirección'); continue
    if A is None or dr0 != dr:          # sin colores fiables: el ataque son los 5 más atrasados en el snap
        D = json.load(open(f'detm_{tag}.json')); o = min(D, key=lambda o: abs(o['t'])); P = sorted((z for z in o['d'] if 0 <= z['X'] <= 25), key=lambda z: z['Y']*dr)
        A = P[:5]
    ys = sorted({round(z['Y'], 1) for z in A}, key=lambda y: -y*dr); los = float(np.median(ys[:max(3, len(ys)//3)]))
    subprocess.run([PY, os.path.join(AQUI, 'movil_a_auto.py'), tag, str(dr)], capture_output=True)
    r = json.load(open(f'res2_{tag}.json')); r['los'] = round(los, 1); r['ataca'] = q; json.dump(r, open(f'res2_{tag}.json', 'w'))
    print(tag, q, 'dir', dr, 'los', round(los, 1), '' if dr0 == dr else '(dirección por la mayoría)')
