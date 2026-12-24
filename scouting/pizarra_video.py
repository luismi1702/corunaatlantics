# Vídeo de la jugada y pizarra vista desde arriba, a la vez (idea de github.com/Sujar-Henry/pitch-replay).
# Se ejecuta dentro de la carpeta del partido. Usa res3_<tag>.json (seguir_asistido.py; si no hay, res2_ de seg10.py) y H.npy.
# uso: python ../../pizarra_video.py <tag> <video> <equipo azul> <equipo blanco> [salida.mp4]
# <video> es el partido entero; el tag (mm_ss.s) es el segundo del snap.
# Los puntos más apagados son posiciones estimadas (ese jugador estaba tapado). El balón no sale: no se detecta.
import sys, json, os, subprocess, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
tag, vid, AZ, BL = sys.argv[1:5]; out = sys.argv[5] if len(sys.argv) > 5 else f'pizarra_{tag}.mp4'
r = json.load(open(f'res3_{tag}.json' if os.path.exists(f'res3_{tag}.json') else f'res2_{tag}.json')); H = np.load('H.npy'); Hi = np.linalg.inv(H)
m, s = tag.split('_'); T0 = int(m)*60 + float(s) - r['snap']      # inicio del clip dentro del partido
ANTES, DESPUES, FPS = 1.0, 0.0, 30
W, HH, PW = 1920, 1080, 700; VW = W - PW
TR = {i: np.array(v) for i, v in r['tray'].items()}
tfin = min(a[-1, 0] for a in TR.values()) + DESPUES; tini = r['snap'] - ANTES
TR0 = max(a[0, 0] for a in TR.values())                 # desde cuándo hay seguimiento
ATA = [i for i in TR if i in r['ataque']]
ATA.sort(key=lambda i: TR[i][0, 1]); DEF = sorted((i for i in TR if i not in ATA), key=lambda i: TR[i][0, 1])
NUM = r.get('nombres') or {i: str(n+1) for g in (ATA, DEF) for n, i in enumerate(g)}
azul = lambda i: (i in ATA) == (r['ataca'] == 'azules')
def pos(i, t): a = TR[i]; return np.array([np.interp(t, a[:, 0], a[:, 1]), np.interp(t, a[:, 0], a[:, 2])])
VIS = r.get('visto')
def visto(i, t): return VIS is None or VIS[i][int(np.argmin(abs(TR[i][:, 0] - t)))]
# --- pizarra: ventana de campo alrededor de la jugada, ataque hacia arriba ---
ys = np.concatenate([a[:, 2] for a in TR.values()]); flip = r['dir'] < 0
ESC = 24.0; alto = (HH - 150) / ESC
c = (ys.min() + ys.max()) / 2; y0 = float(np.clip(c - alto/2, -1.5, 71.5 - alto)); mx = (PW - 25*ESC) / 2
def P(x, y):
    if flip: return (mx + (25-x)*ESC, 110 + (y - y0)*ESC)
    return (mx + x*ESC, 110 + (y0 + alto - y)*ESC)
def fuente(n, px):
    for f in (f'partidos/capturas-phoenix/fonts/{n}', ):
        p = os.path.join(os.path.dirname(os.path.abspath(__file__)), f)
        if os.path.exists(p): return ImageFont.truetype(p, px)
    return ImageFont.truetype('C:/Windows/Fonts/bahnschrift.ttf', px)
SS = 2
F = lambda px: ImageFont.truetype('C:/Windows/Fonts/bahnschrift.ttf', px*SS)
TEAL, ORO, TINTA = (3, 131, 145), (212, 168, 67), (4, 13, 18)
CAZ, CBL = (36, 92, 200), (245, 247, 248)
def fondo():
    im = Image.new('RGB', (PW*SS, HH*SS), TINTA); d = ImageDraw.Draw(im, 'RGBA')
    q = lambda x, y: tuple(v*SS for v in P(x, y))
    def rect(ya, yb, col):
        a, b = q(0, ya), q(25, yb); d.rectangle([min(a[0], b[0]), min(a[1], b[1]), max(a[0], b[0]), max(a[1], b[1])], fill=col)
    yl, yh = max(y0, 0), min(y0+alto, 70)
    for k in range(0, 70, 5):
        a, b = max(k, yl), min(k+5, yh)
        if b > a: rect(a, b, ((26, 92, 66) if (k//5) % 2 else (30, 101, 73)) if 10 <= k < 60 else (3, 98, 110))
    for k in (10, 60):
        if yl <= k <= yh: d.line([q(0, k), q(25, k)], fill=(255, 255, 255, 255), width=4*SS)
    for k in range(15, 60, 5):
        if yl <= k <= yh: d.line([q(0, k), q(25, k)], fill=ORO+(255,) if k == 35 else (255, 255, 255, 70), width=(3 if k == 35 else 1)*SS)
    for x in (0, 25): d.line([q(x, yl), q(x, yh)], fill=(255, 255, 255, 255), width=3*SS)
    for txt, y in (('END ZONE', 5), ('END ZONE', 65)):
        if yl+2 < y < yh-2: d.text(q(12.5, y), txt, font=F(30), fill=(255, 255, 255, 90), anchor='mm')
    if yl < 35 < yh-1.5: a = q(25 if not flip else 0, 35); d.text((a[0]-8*SS, a[1]-14*SS), 'MEDIO CAMPO', font=F(15), fill=ORO, anchor='rm')
    a, b = q(0, r['los']), q(25, r['los']); d.line([a, b], fill=(90, 190, 255, 230), width=3*SS)
    d.rectangle([0, 0, PW*SS, 96*SS], fill=TINTA); d.line([0, 96*SS, PW*SS, 96*SS], fill=ORO, width=3*SS)
    at, df = (AZ, BL) if r['ataca'] == 'azules' else (BL, AZ)
    for x, n, rol, col in ((26, at, 'ATAQUE', CAZ if r['ataca'] == 'azules' else CBL), (300, df, 'DEFENSA', CBL if r['ataca'] == 'azules' else CAZ)):
        d.ellipse([x*SS, 34*SS, (x+28)*SS, 62*SS], fill=col, outline=ORO if rol == 'ATAQUE' else (150, 160, 165), width=3*SS)
        d.text(((x+40)*SS, 36*SS), n.upper(), font=F(25), fill=(255, 255, 255), anchor='lm'); d.text(((x+40)*SS, 62*SS), rol, font=F(15), fill=(150, 170, 175), anchor='lm')
    return im
FONDO = fondo()
def tabla(t):
    im = FONDO.copy(); d = ImageDraw.Draw(im, 'RGBA'); tt = max(t, TR0)
    for g, col, w in ((DEF, (255, 255, 255, 60), 2), (ATA, ORO+(255,), 5)):
        for i in g:
            a = TR[i]; a = a[(a[:, 0] <= tt) & (a[:, 0] >= r['snap'])]
            if len(a) > 1: d.line([tuple(v*SS for v in P(x, y)) for _, x, y in a], fill=col, width=w*SS, joint='curve')
    for g in (DEF, ATA):
        for i in g:
            x, y = [v*SS for v in P(*pos(i, tt))]; R = 15*SS; v = visto(i, tt) if t >= TR0 else True
            f = CAZ if azul(i) else CBL; bo = ORO if g is ATA else (20, 30, 35)
            d.ellipse([x-R, y-R, x+R, y+R], fill=f + ((255,) if v else (90,)), outline=bo, width=3*SS)
            d.text((x, y), NUM[i], font=F(17 if len(NUM[i]) < 2 else 14), fill=(255, 255, 255) if azul(i) else TINTA, anchor='mm')
    d.text(((PW-24)*SS, 48*SS), 'ANTES' if t < r['snap'] else f'{t-r["snap"]:.1f} s', font=F(26), fill=ORO, anchor='rm')
    return cv2.cvtColor(np.array(im.resize((PW, HH), Image.LANCZOS)), cv2.COLOR_RGB2BGR)
# --- vídeo: recorte fijo alrededor de los jugadores ---
cap = cv2.VideoCapture(vid); vw = cap.get(3); esc = vw / 1920
def img(x, y): q = Hi @ np.array([x, y, 1]); return q[:2] / q[2] * esc
pts = np.array([img(x, y) for a in TR.values() for _, x, y in a]); lo, hi = pts.min(0) - [70*esc, 130*esc], pts.max(0) + [70*esc, 50*esc]
cx, cy = (lo + hi) / 2; w = max(hi[0]-lo[0], (hi[1]-lo[1]) * VW/HH); h = w * HH/VW
if h > cap.get(4): h = cap.get(4); w = h * VW/HH
x0 = int(np.clip(cx-w/2, 0, vw-w)); yy0 = int(np.clip(cy-h/2, 0, cap.get(4)-h)); w, h = int(w), int(h)
cap.set(cv2.CAP_PROP_POS_MSEC, (T0 + tini)*1000)
ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{HH}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-crf', '19', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
n = 0; hoja = []; marcas = [ANTES + z for z in (0, 1, 2, 2.5, 3, 3.4, 4, 4.9)]
while True:
    t = tini + n/FPS
    if t > tfin: break
    ok, f = cap.read()
    if not ok: break
    k = VW / w; v = cv2.resize(f[yy0:yy0+h, x0:x0+w], (VW, HH), interpolation=cv2.INTER_CUBIC)
    for i in TR:                                   # anillo y número a los pies
        q = (img(*pos(i, max(t, TR0))) - [x0, yy0]) * k; q = tuple(int(z) for z in q)
        if t < TR0 - 0.01: continue
        cb = (67, 168, 212) if i in ATA else ((200, 92, 36) if azul(i) else (248, 247, 245))
        cv2.ellipse(v, q, (24, 9), 0, 0, 360, cb, 3, cv2.LINE_AA)
        z = (q[0]-7*len(NUM[i]), q[1]+32); cv2.putText(v, NUM[i], z, cv2.FONT_HERSHEY_DUPLEX, .7, (0, 0, 0), 4, cv2.LINE_AA); cv2.putText(v, NUM[i], z, cv2.FONT_HERSHEY_DUPLEX, .7, cb, 1, cv2.LINE_AA)
    fr = np.hstack([v, tabla(t)]); ff.stdin.write(fr.tobytes())
    if any(abs(n/FPS - z) < 0.5/FPS for z in marcas): hoja.append(cv2.resize(fr, (960, 540), interpolation=cv2.INTER_AREA))
    n += 1
# último fotograma, un segundo parado
for _ in range(FPS): ff.stdin.write(fr.tobytes())
ff.stdin.close(); ff.wait()
if len(hoja) % 2: hoja.append(np.zeros_like(hoja[0]))
if '--hoja' in sys.argv: cv2.imwrite(out.replace('.mp4', '.jpg'), np.vstack([np.hstack(hoja[j:j+2]) for j in range(0, len(hoja), 2)]))
print(out, n, 'fotogramas; escala del recorte', round(k, 2), 'seguimiento', r.get('cobertura_seg'))
