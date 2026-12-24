# Hoja para repasar el seguimiento: python ../../ver_auto.py <video> <tag> <segundos...>  -> auto_<tag>.jpg
import sys, json, cv2, numpy as np
vid, tag = sys.argv[1:3]; ts = [float(x) for x in sys.argv[3:]]; r = json.load(open(f'res3a_{tag}.json')); Hi = np.linalg.inv(np.load('H.npy')); m, s = tag.split('_'); S0 = int(m)*60+float(s)
cap = cv2.VideoCapture(vid); e = cap.get(3)/1920; P = []
for t in ts:
    cap.set(cv2.CAP_PROP_POS_MSEC, (S0+t)*1000); ok, f = cap.read(); q = {}
    for i, v in r['tray'].items():
        n = int(np.argmin([abs(a[0]-t) for a in v])); z = Hi @ [v[n][1], v[n][2], 1]; q[i] = (z[:2]/z[2]*e, r['visto'][i][n])
    xs = np.array([a for a, _ in q.values()]); cx, cy = (xs.min(0)+xs.max(0))/2; w = max(xs[:, 0].max()-xs[:, 0].min()+90, 420); w = min(w, 1280); h = w*.5
    x0 = int(np.clip(cx-w/2, 0, f.shape[1]-w)); y0 = int(np.clip(cy-h*.6, 0, max(f.shape[0]-h, 0))); k = 960/w; g = cv2.resize(f[y0:y0+int(h), x0:x0+int(w)], (960, 480), interpolation=cv2.INTER_CUBIC)
    for i, (p, v) in q.items():
        c = (60, 200, 255) if i[0] != 'D' else (200, 205, 78); u = (int((p[0]-x0)*k), int((p[1]-y0)*k)); cv2.ellipse(g, u, (16, 7), 0, 0, 360, c, 2 if v else 1)
        for cc, th in (((0, 0, 0), 4), (c, 2)): cv2.putText(g, i+('' if v else '?'), (u[0]-12, u[1]+24), 0, .6, cc, th, cv2.LINE_AA)
    cv2.putText(g, f'{tag}  +{t:.1f}s', (8, 24), 0, .7, (0, 0, 0), 4); cv2.putText(g, f'{tag}  +{t:.1f}s', (8, 24), 0, .7, (255, 255, 255), 2); P.append(g)
if len(P) % 2: P.append(np.zeros_like(P[0]))
cv2.imwrite(f'auto_{tag}.jpg', np.vstack([np.hstack(P[i:i+2]) for i in range(0, len(P), 2)]))
