"""Página para marcar un partido jugada a jugada, con el mismo formato que la de Phoenix.

Toma la plantilla partidos/marcar-phoenix.html (la página publicada de Phoenix) y le cambia
los datos (DATA), el vídeo de YouTube, los textos del equipo y las colecciones de la base de
datos. Las jugadas salen de una lista [[id, segundo_del_snap, 'ata'|'def'], ...] y, si
existen, de los res2_<id>.json del análisis (línea de scrimmage, posiciones) y del
informe.json / cobertura_*.json (zona u hombre y profundidad de la defensa).

    python marcar.py j1        -> partidos/marcar-j1/      (Atlantics contra Towers, J1)
    python marcar.py nortenos  -> partidos/marcar-nortenos/ (Norteños contra Ravens, 25 ene 2026)

Los clips (1 s antes del snap, 8 s) y las capturas del snap se copian a clips/ y snaps/ de la
carpeta de salida, con el id de la jugada como nombre.
"""
import json, os, re, shutil, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(AQUI, 'partidos')

CONFIG = {
    'j1': dict(
        out='marcar-j1', vid='XyfnBdkzHp8', lista='atlantics-j1/lista.txt',
        res='towers-atlantics', equipo='Atlantics', rival='Towers',
        col_ata='blancos', col_def='azules', descanso=40 * 60,
        clips='atlantics-j1/clips', snaps='atlantics-j1/snaps',
        title='Atlantics–Towers: marcar jugadas', h1='Atlantics: scouting J1',
        intro='Coruña Atlantics (blanco) contra Towers (azul), J1 en el Dani Mallo.',
        tab_a='Nuestro ataque', tab_d='Nuestra defensa', quien='los nuestros',
        meta_def='Cerca de nuestra meta', col='j1m'),
    'nortenos': dict(
        out='marcar-nortenos', vid='XlCbsryZe_0', lista='nortenos-ravens-2026/lista.txt',
        res='nortenos-ravens-2026', equipo='Norteños', rival='Ravens',
        col_ata=None, col_def=None, descanso=39 * 60,
        extra=[('que empieza 1 segundo antes del snap (la imagen es el momento del snap)',
                'que empieza 2-3 segundos antes del snap (la imagen es la formación justo antes del snap)'),
               ('empieza 1 segundo antes del snap"', 'empieza unos segundos antes del snap"')],
        clips='nortenos-ravens-2026/clips', snaps='nortenos-ravens-2026/snaps',
        title='Norteños: marcar jugadas', h1='Norteños: scouting',
        intro='Gijón Norteños (azul marino) contra Black Ravens (blanco), Liga Norte, 25 ene 2026 (temporada pasada).',
        tab_a='Su ataque', tab_d='Su defensa', quien='los de Norteños',
        meta_def='Cerca de su meta', col='nor', editor=True),
}


def datos(c):
    L = json.load(open(os.path.join(P, c['lista']), encoding='utf-8'))
    inf = cob = {}
    fi = os.path.join(P, c['res'], 'informe.json')
    if os.path.exists(fi):
        inf = json.load(open(fi, encoding='utf-8')).get(c['equipo'], {}).get('defensa', {}).get('detalle', {})
    for f in os.listdir(os.path.join(P, c['res'])):
        if f.startswith('cobertura_'):
            cob = {x['tag']: x['prof'] for x in json.load(open(os.path.join(P, c['res'], f))).get(c['equipo'], [])}
    D = {'ata': [], 'def': []}
    prev_t = prev_g = None
    for i, (pid, t, g) in enumerate(L):
        p = {'id': pid, 't': int(t) - 3}
        desc = c['descanso'] is not None and prev_t is not None and prev_t < c['descanso'] <= t
        if g != prev_g or desc:
            p['d1'] = True
        if desc:
            p['desc'] = True
        if prev_t is not None:
            p['gap'] = round(t - prev_t)
        p['m'] = 2 if c['descanso'] is not None and t >= c['descanso'] else 1
        f = os.path.join(P, c['res'], f'res2_{pid}.json')
        r = json.load(open(f)) if os.path.exists(f) else None
        quien = c['col_ata'] if g == 'ata' else c['col_def']
        if r and (quien is None or r.get('ataca') == quien) and r.get('los') is not None:
            d, los = r['dir'], r['los']
            meta = round(60 - los) if d == 1 else round(los - 10)
            if 0 <= meta <= 50:
                p['meta'] = meta
                conv = lambda xy: [round(xy[0] if d == 1 else 25 - xy[0], 1), round((xy[1] - los) * d, 1)]
                if g == 'ata' and len(r['ataque']) == 5:
                    at = {k: conv(v) for k, v in r['ataque'].items()}
                    qb = min(at, key=lambda k: at[k][1])
                    if at[qb][1] > -1.5:
                        at = None
                if g == 'ata' and len(r['ataque']) == 5 and at:
                    q = at.pop(qb)
                    cen = min(at, key=lambda k: abs(at[k][0] - q[0]) + abs(at[k][1]))
                    cc = at.pop(cen)
                    wr = sorted(at.values())
                    # solo si la formación es creíble en el snap: center en el medio y en la
                    # línea, QB detrás (1,5-8 yd) y receptores en la línea (como mucho 2,5 yd atrás)
                    if not (abs(cc[0] - 12.5) <= 4 and abs(cc[1]) <= 1 and -8 <= q[1] <= -1.5
                            and all(-2.5 <= y <= 0.8 for _, y in wr)):
                        wr = None
                if g == 'ata' and len(r['ataque']) == 5 and at and wr:
                    izq = sum(1 for x, _ in wr if x < cc[0])
                    lado = 'izq' if izq >= 2 else 'der'
                    p['f'] = ('trips' if izq in (0, 3) else '2x1') + '_' + lado
                    p['pos'] = [q, cc] + wr
                    dp = sorted(conv(v) for v in r['defensa'].values())
                    if len(dp) == 5 and all(1 <= y <= 14 for _, y in dp):
                        p['dpos'] = dp
        if g == 'def':
            if pid in inf:
                p['cov'] = inf[pid]
            if pid in cob:
                p['prof'] = round(cob[pid], 1)
        D[g].append(p)
        prev_t, prev_g = t, g
    for side in D:
        a = D[side]
        for j in range(len(a) - 1):
            if 'meta' in a[j] and 'meta' in a[j + 1] and not a[j + 1].get('d1'):
                a[j]['nmeta'] = a[j + 1]['meta']
    return D


def main(nombre):
    c = CONFIG[nombre]
    s = open(os.path.join(P, 'marcar-phoenix.html'), encoding='utf-8').read()
    D = datos(c)
    s = re.sub(r'const DATA=\{.*?\};\n', lambda m: 'const DATA=' + json.dumps(D, ensure_ascii=False, separators=(',', ':')) + ';\n', s, count=1)
    rep = [
        ("const VID='6Q2Fm30Bpi0';", f"const VID='{c['vid']}';"),
        ('<title>Phoenix: marcar jugadas</title>', f"<title>{c['title']}</title>"),
        ('<h1>Phoenix: scouting</h1>', f"<h1>{c['h1']}</h1>"),
        ('Oviedo Phoenix (naranja y negro) contra Towers.', c['intro']),
        ('role="tab">Su ataque<', f'role="tab">{c["tab_a"]}<'),
        ('role="tab">Su defensa<', f'role="tab">{c["tab_d"]}<'),
        ('Jugadas de defensa (ataca Towers)', f"Jugadas de defensa (ataca {c['rival']})"),
        ('las X son los de Phoenix', f"las X son {c['quien']}"),
        ("const COL={ata:'phx',def:'phxdef'};", f"const COL={{ata:'{c['col']}',def:'{c['col']}def'}};"),
        ("'los de Phoenix (círculos)':'los de Phoenix (X)'", f"'{c['quien']} (círculos)':'{c['quien']} (X)'"),
        ('<h2>Cerca de su meta (10 yd o menos)</h2>', f"<h2>{c['meta_def']} (10 yd o menos)</h2>"),
        ("side==='ata'?'Su ataque':'Su defensa'}</h2>", f"side==='ata'?'{c['tab_a']}':'{c['tab_d']}'}}</h2>"),
        ("la pestaña ${side==='ata'?'Su ataque':'Su defensa'}", f"la pestaña ${{side==='ata'?'{c['tab_a']}':'{c['tab_d']}'}}"),
        ("'phx_tab'", f"'{c['col']}_tab'"),
        # flag de la defensa (11 dic): avanzan yardas y se repite el down, o 1.º down si con eso pasan el medio campo
        ("[['rep','Flag: se repite el down']]", "[['rep','Flag del ataque: se repite el down'],['def','Flag de la defensa: avanzan yardas']]"),
        ("if(m.tipo==='no'||m.flag==='rep'){cur=d;return}",
         "if(m.tipo==='no'||m.flag==='rep'){cur=d;return}\n    if(m.flag==='def'){cur=val(side,p,'medio')==='si'?1:d;return}"),
        ('Un flag que repite el down,', 'Un flag (del ataque repite el down; de la defensa también, o 1.º down si con las yardas pasan el medio campo),'),
    ] + c.get('extra', [])
    for a, b in rep:
        n = s.count(a)
        if n == 0:
            sys.exit('No encuentro en la plantilla: ' + a)
        s = s.replace(a, b)
    if 'phx' in s or 'Phoenix' in s:
        sys.exit('Queda algo de Phoenix: ' + ', '.join(sorted(set(re.findall(r'.{30}(?:phx|Phoenix).{30}', s)))))
    if c.get('editor', True):
        # editor de vídeo en cada jugada (círculos y flechas en el clip, baja MP4); la norma desde el 11 dic es
        # ponerlo en todas las páginas. Al publicar hay que declarar la capacidad downloads (y db).
        ed = open(os.path.join(AQUI, 'editor_en_pagina.html'), encoding='utf-8').read()
        eq = re.sub(r'[^A-Za-z0-9]', '', c['equipo'].replace('ñ', 'n').replace('Ñ', 'N'))
        ed = ed.replace('<script>', "<script>const EQUIPO_EV='" + eq + "';", 1)
        s = s.replace('</body>', ed + '\n</body>', 1)
    out = os.path.join(P, c['out'])
    os.makedirs(out, exist_ok=True)
    open(os.path.join(out, 'index.html'), 'w', encoding='utf-8').write(s)
    for k, ext in (('clips', '.mp4'), ('snaps', '.jpg')):
        os.makedirs(os.path.join(out, k), exist_ok=True)
        for side in D:
            for p in D[side]:
                src = os.path.join(P, c[k], p['id'] + ext)
                if not os.path.exists(src):
                    sys.exit('Falta ' + src)
                dst = os.path.join(out, k, p['id'] + ext)
                if not os.path.exists(dst):
                    shutil.copy2(src, dst)
    n = {k: len(v) for k, v in D.items()}
    print(out, n, 'con posiciones:', sum('pos' in p for p in D['ata']), 'con meta:', sum('meta' in p for s_ in D for p in D[s_]))


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'j1')
