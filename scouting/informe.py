# Tendencias por equipo de un partido: ataque (formacion, rutas, ganancia) y defensa (hombre/zona, rush).
# Se ejecuta DENTRO de la carpeta del partido, despues de cobertura.py:
#   python ../../informe.py <equipo azul> <equipo blanco> [tags a excluir...]
# Hombre/zona con los umbrales de cobertura.py: dos de tres -> hombre.
# El ataque solo cuenta las jugadas con los 5 atacantes vistos; la defensa, todas.
import json, glob, sys, os, collections, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cobertura import medidas
AZ, BL = sys.argv[1], sys.argv[2]; FUERA = set(sys.argv[3:])
man = json.load(open('ataque_manual.json'))

def P(tr, t):
    a = np.array(tr); j = np.argmin(abs(a[:, 0] - t)); return a[j, 1:] if abs(a[j, 0] - t) < 0.3 else None

def familia(tr, s, d, xq):
    a = np.array([p for p in tr if s <= p[0] <= s + 3.0])
    if len(a) < 10: return None
    dep = (a[:, 2] - a[0, 2]) * d; lat = (a[:, 1] - a[0, 1]) * np.sign(a[0, 1] - xq or 1)
    D = dep.max(); Lf = lat[-1]
    if D < 2.5: return 'corta/flat'
    if D - dep[-1] > 2: return 'vuelta (hook/comeback)'
    if Lf < -3: return 'hacia dentro'
    if Lf > 3: return 'hacia fuera'
    return 'vertical'

eq = {AZ: dict(at=[], de=[]), BL: dict(at=[], de=[])}
for tag, at in man.items():
    if tag in FUERA: continue
    try: r = json.load(open(f'res2_{tag}.json'))
    except Exception: continue
    ataca = AZ if at == 'azules' else BL; defiende = BL if at == 'azules' else AZ
    of = r['ataque']; qb = str(r['qb']); tr = r['tray']; s = r['snap']; d = r['dir']
    xq = of[qb][0] if qb in of else 12.5
    rec = [k for k in of if k != qb]
    cen = min(rec, key=lambda k: abs(of[k][0] - xq)) if rec else None
    if cen and abs(of[cen][0] - xq) > 2.5: cen = None
    izq = sum(1 for k in rec if k != cen and of[k][0] < xq - 1); dch = sum(1 for k in rec if k != cen and of[k][0] > xq + 1)
    fams = [f for k in rec if k != cen and k in tr and (f := familia(tr[k], s, d, xq))]
    los = (r['los'] - 10) if d > 0 else (60 - r['los'])
    # sin los 5 atacantes el QB sale mal y se tuercen formacion y rutas
    if len(of) == 5: eq[ataca]['at'].append(dict(tag=tag, form=f'{max(izq,dch)}x{min(izq,dch)}', fams=fams, gan=r.get('ganancia'), los=los, n=len(of)))
    m = medidas(r)
    if m:
        votos = sum([m['lat'] is not None and m['lat'] < 1.0, m['dist'] is not None and m['dist'] < 6.8,
                     m['corr'] is not None and m['corr'] > 0.43])
        eq[defiende]['de'].append(dict(tag=tag, cob='hombre' if votos >= 2 else 'zona', prof=m['prof'], n=len(r['defensa'])))

out = {}
for nom, e in eq.items():
    A, D = e['at'], e['de']
    fam = collections.Counter(f for x in A for f in x['fams']); tf = sum(fam.values()) or 1
    form = collections.Counter(x['form'] for x in A)
    gan = [x['gan'] for x in A if x['gan'] is not None]
    cob = collections.Counter(x['cob'] for x in D)
    out[nom] = dict(
        ataque=dict(jugadas=len(A), formaciones=form.most_common(), rutas={k: round(100 * v / tf) for k, v in fam.most_common()},
                    ganancia_mediana=round(float(np.median(gan)), 1) if gan else None,
                    jugadas_10_o_mas=sum(g >= 10 for g in gan), perdidas=sum(g < 0 for g in gan)),
        defensa=dict(jugadas=len(D), cobertura=dict(cob), profundidad_mediana=round(float(np.median([x['prof'] for x in D])), 1) if D else None,
                     detalle={x['tag']: x['cob'] for x in D}))
    a = out[nom]['ataque']; dd = out[nom]['defensa']
    print(f"\n== {nom} ==")
    print(f"ATAQUE ({a['jugadas']} jugadas): formaciones (lado fuerte x lado debil, sin center) {a['formaciones']}")
    print(f"  rutas: {a['rutas']}")
    print(f"  ganancia mediana {a['ganancia_mediana']} yd | 10+ yd: {a['jugadas_10_o_mas']} | perdidas: {a['perdidas']}")
    print(f"DEFENSA ({dd['jugadas']} jugadas): {dd['cobertura']} | profundidad mediana {dd['profundidad_mediana']} yd")
json.dump(out, open('informe.json', 'w'), indent=1, ensure_ascii=False)
