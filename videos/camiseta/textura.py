"""Dibuja la tela de la camiseta local (delante y detrás) a 28 px/cm -> tmp/tela-{F,B}.png. Uso: textura.py [dorsal]"""
import base64, pathlib, sys
from playwright.sync_api import sync_playwright
aqui = pathlib.Path(__file__).resolve().parent
ARTABRO = "--artabro" in sys.argv    # la real lo lleva; en la publicación no se enseña
NUM = sys.argv[1] if len(sys.argv) > 1 else "13"
TEAL, ORO, BL = "#006E82", "#CE8C1E", "#FFFFFF"
f64 = base64.b64encode((aqui / "../../equipacion/fuentes/Jersey M54.ttf").read_bytes()).decode()
S = 28
MANGA = 3.9    # cm que el número de la manga se adelanta hacia el pecho


def txt(t, x, base, alto, perfil, ancho=None, extra="", col=BL):
    # M54: mayúsculas y números; se escala por alto con getBBox en JS
    return f'<g class="t" data-x="{x}" data-b="{-base}" data-h="{alto}" data-w="{ancho or 0}" {extra}><text font-family="M54" font-size="100" fill="{col}" data-p="{perfil}" stroke="{ORO if perfil else col}" stroke-linejoin="round" paint-order="stroke">{t}</text></g>'


def artabro():
    d = base64.b64encode((aqui / "../../redes/posts/patrocinador-artabro/vector/artabro-0-blanco.svg").read_bytes()).decode()
    return f'<image href="data:image/svg+xml;base64,{d}" x="-11.5" y="-22.5" width="23" height="15" preserveAspectRatio="xMidYMin meet"/>'


def panel(k):
    lados = ""
    for s in (1, -1):
        yo = -53.6 if k == "F" else -57.5      # costura del canesú: ahí acaban las franjas
        g = (f'<polygon points="16,-78 20,-78 17.6,{yo} 13.6,{yo}" fill="{ORO}"/><polygon points="21.5,-78 25.5,-78 23.1,{yo} 19.1,{yo}" fill="{ORO}"/>'
             '<path d="M25.4,-72 Q24.2,-56 26.8,-41" fill="none" stroke="#00424f" stroke-width=".17"/>')
        # puño: bandas paralelas al bajo de la manga (43,49)-(30.5,40.5)
        ux, uy = 12.5 / 15.12, 8.5 / 15.12
        nx, ny = -uy, ux
        def banda(a, b, c):
            q = [(43 + ux * 6 + nx * a, 49 + uy * 6 + ny * a), (30.5 - ux * .6 + nx * a, 40.5 - uy * .6 + ny * a),
                 (30.5 - ux * .6 + nx * b, 40.5 - uy * .6 + ny * b), (43 + ux * 6 + nx * b, 49 + uy * 6 + ny * b)]
            return f'<polygon points="{" ".join(f"{x:.2f},{-y:.2f}" for x, y in q)}" fill="{c}"/>'
        g += banda(-2, 2.6, ORO) + banda(2.6, 5.2, BL)
        lados += f'<g transform="scale({s},1)">{g}</g>'
        # número de la manga: derecho respecto al brazo y centrado en la cara de fuera, así que
        # pasa por el doblez: cada panel pinta su parte y juntos dan un solo número
        c = -MANGA if k == "F" else MANGA
        lados += f'<g transform="translate({s*(36.7+c*ux)},{-(57.4+c*uy)}) rotate({-s*34.2})">' + txt(NUM, 0, -3.7, 7.4, .4) + '</g>'
    if k == "F":
        c = (f'<path d="M-9.5,-74 L0,-57.5 L9.5,-74" fill="none" stroke="#00424f" stroke-width="6.2"/><path d="M-9.5,-74 L0,-57.5 L9.5,-74" fill="none" stroke="#006779" stroke-width="5.9"/>'
             f'<path d="M-9.5,-74 L0,-57.5 L9.5,-74" fill="none" stroke="{ORO}" stroke-width="1.7"/>'
             + txt("ATLANTICS", 0, 47.2, 4.5, 0, 25) + txt(NUM, 0, 17.5, 27, .62)
             + '<path d="M-25.4,-53.6 H25.4" stroke="#003f4b" stroke-width=".16"/><path d="M-25.4,-53.2 H25.4" stroke="#003f4b" stroke-width=".07" stroke-dasharray=".35 .2"/>')
    else:
        c = (f'<path d="M-9.5,-74 Q-7,-71.6 0,-71.6 Q7,-71.6 9.5,-74" fill="none" stroke="#00424f" stroke-width="5"/><path d="M-9.5,-74 Q-7,-71.6 0,-71.6 Q7,-71.6 9.5,-74" fill="none" stroke="#006779" stroke-width="4.7"/>'
             + txt(NUM, 0, 24.5, 29, .65) + (artabro() if ARTABRO else '')
             + '<path d="M-25.2,-57.5 H25.2" stroke="#003f4b" stroke-width=".16"/>')
    bajo = '<path d="M-28,-1.6 Q-14,.4 0,.4 Q14,.4 28,-1.6" transform="translate(0,-2)" fill="none" stroke="#003f4b" stroke-width=".09" stroke-dasharray=".4 .22"/>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{96*S}" height="{78*S}" viewBox="-48 -76 96 78"><rect x="-48" y="-76" width="96" height="78" fill="{TEAL}"/>{lados}{c}{bajo}</svg>'


with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport=dict(width=96 * S, height=78 * S))
    for k in "FB":
        pg.set_content(f'<style>@font-face{{font-family:M54;src:url(data:font/ttf;base64,{f64})}}body{{margin:0}}svg{{display:block}}</style>{panel(k)}')
        pg.evaluate('''async()=>{await document.fonts.load("100px M54");await document.fonts.ready;
        const c=document.createElement("canvas").getContext("2d");c.font="100px M54";
        for(const g of document.querySelectorAll(".t")){const t=g.firstChild,m=c.measureText(t.textContent);
         const h=m.actualBoundingBoxAscent+m.actualBoundingBoxDescent,w=m.actualBoundingBoxRight+m.actualBoundingBoxLeft,d=g.dataset,s=d.h/h,sx=+d.w?d.w/w:s;
         t.setAttribute("stroke-width",2*d.h*0+2*t.dataset.p/s);
         g.setAttribute("transform",`translate(${+d.x-sx*(w/2-m.actualBoundingBoxLeft)},${+d.b}) scale(${sx},${s})`);}}''')
        pg.screenshot(path=str(aqui / f"tmp/tela-{k}.png")); print("ok", k)
    b.close()
