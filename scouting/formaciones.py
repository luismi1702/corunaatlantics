# Formaciones medidas en el snap (res3a_<tag>.json de seguir_auto.py): una hoja con todas, vistas siempre con el ataque hacia
# arriba y desde detrás de su QB (su izquierda a la izquierda), y formaciones.json con las posiciones respecto al center.
# uso (carpeta del partido): python ../../formaciones.py <ata|def> [salida.png]
import sys, json, os, numpy as np
from PIL import Image, ImageDraw, ImageFont
q = sys.argv[1]; out = sys.argv[2] if len(sys.argv) > 2 else f'formaciones_{q}.png'
L = [x for x in json.load(open('lista.txt')) if x[2] == q]; R = {}
for tag, t, _ in L:
    if not os.path.exists(f'res3a_{tag}.json'): continue
    r = json.load(open(f'res3a_{tag}.json')); dr = r['dir']
    if 'C' not in r['ataque']: continue
    cx, cy = r['ataque']['C']
    # ataque hacia arriba: adelante = +Y*dir; su izquierda: si atacan hacia +Y, la izquierda del QB es X menor
    f = lambda p, dr=dr: [round((p[0]-cx)*dr, 1), round((p[1]-cy)*dr, 1)]
    R[tag] = dict(ataque={k: f(v) for k, v in r['ataque'].items()}, defensa={k: f(v) for k, v in r['defensa'].items()},
                  los=r['los'], formacion=r.get('formacion', ''), avisos=r.get('avisos', []))
json.dump(R, open(f'formaciones_{q}.json', 'w'), indent=1)
S, CW, CH = 9, 280, 250; n = len(R); cols = 6; img = Image.new('RGB', (cols*CW, ((n+cols-1)//cols)*CH), 'white'); d = ImageDraw.Draw(img)
try: fnt = ImageFont.truetype('arial.ttf', 13)
except Exception: fnt = None
for i, (tag, r) in enumerate(R.items()):
    ox, oy = (i % cols)*CW + CW//2, (i//cols)*CH + 160
    d.rectangle([(i % cols)*CW+2, (i//cols)*CH+2, (i % cols+1)*CW-2, (i//cols+1)*CH-2], outline='#ccc')
    d.line([(i % cols)*CW+8, oy, (i % cols+1)*CW-8, oy], fill='#D4A843')
    for y in (5, 10): d.line([(i % cols)*CW+8, oy-y*S, (i % cols+1)*CW-8, oy-y*S], fill='#eee')
    for k, (x, y) in r['ataque'].items():
        p = (ox+x*S, oy-y*S); d.ellipse([p[0]-7, p[1]-7, p[0]+7, p[1]+7], outline='#040d12', width=2, fill='#fff'); d.text((p[0]-5, p[1]-6), k[:2], fill='#040d12', font=fnt)
    for k, (x, y) in r['defensa'].items():
        p = (ox+x*S, oy-y*S); d.ellipse([p[0]-7, p[1]-7, p[0]+7, p[1]+7], fill='#038391')
    d.text(((i % cols)*CW+8, (i//cols)*CH+6), tag.split('.')[0].replace('_', ':') + '  ' + r['formacion'][:28], fill='black', font=fnt)
img.save(out); print(len(R), 'formaciones ->', out)
