# Pasa detm_<tag>.json (cámara móvil) al formato de seguir_auto.py: cajas llevadas a la imagen de referencia y sin árbitros.
# uso: python ../../movil_a_auto.py <tag> <dirección del ataque: 1 hacia la meta de 60 yd, -1 hacia la de 0> [árbitro_raya]
import sys, json, cv2, numpy as np
tag, dr = sys.argv[1], int(sys.argv[2]); lim = float(sys.argv[3]) if len(sys.argv) > 3 else 38; D = json.load(open(f'detm_{tag}.json')); out = []
for o in D:
    G = np.array(o['G']); d = []
    for z in o['d']:
        b = z['box']; x = (b[0]+b[2])/2; w = b[2]-b[0]; q = cv2.perspectiveTransform(np.float32([[[x, b[1]], [x, b[3]], [x-w/2, b[3]], [x+w/2, b[3]]]]), G)[0]
        if z['raya'] > lim and z['az'] < .3: continue
        d.append(dict(z, box=[float(q[2][0]), float(q[0][1]), float(q[3][0]), float(q[1][1])]))
    out.append(dict(t=o['t'], d=d))
json.dump(out, open(f'detg_{tag}.json', 'w'))
# línea de scrimmage: los atacantes están casi a la misma altura; se coge la franja de 1,5 yd con más gente, la más adelantada del ataque
P = [(z['X'], z['Y'], z['az']) for o in out if -.5 < o['t'] < .1 for z in o['d'] if 0 < z['X'] < 25]; print(tag, 'raya', sorted({round(z['raya']) for o in out[10:15] for z in o['d']}))
json.dump(dict(dir=dr, los=0, ataca='?', tray={}), open(f'res2_{tag}.json', 'w'))
