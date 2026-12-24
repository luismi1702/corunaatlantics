"""Vídeo de presentación de la camiseta (tormenta -> rayo -> camiseta flotando bajo el agua -> sale a la tormenta y el rayo descubre el escudo).

    python malla.py; python textura.py 10; node simular.mjs      # patrón, dibujo y tela (una vez)
    python generar.py                                             # -> ../output/camiseta-local_reel.mp4
    python generar.py --prueba 1.2 2.05 4                         # hoja de fotogramas sueltos en tmp/prueba.jpg
"""
import argparse, base64, functools, http.server, io, pathlib, subprocess, threading, time
from playwright.sync_api import sync_playwright

aqui = pathlib.Path(__file__).resolve().parent
p = argparse.ArgumentParser()
p.add_argument("--prueba", nargs="*", type=float); p.add_argument("--salida", default="../output/camiseta-local_reel.mp4")
p.add_argument("--ancho", type=int, default=360)
a = p.parse_args()
FPS, N, PARTES = 30, 480, 3


class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *x): pass


srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Q, directory=str(aqui.parent)))
threading.Thread(target=srv.serve_forever, daemon=True).start()
URL = f"http://127.0.0.1:{srv.server_port}/camiseta/escena.html"


def fotogramas(tiempos, recibe):
    with sync_playwright() as pw:
        b = pw.chromium.launch(args=["--use-angle=d3d11", "--enable-gpu", "--ignore-gpu-blocklist", "--force-high-performance-gpu"])
        pg = b.new_page(); pg.on("console", lambda m: m.type in ("error", "warning") and print(m.text[:1500])); pg.on("pageerror", lambda e: print("ERROR", e))
        pg.goto(URL); pg.wait_for_function("window.LISTO", timeout=60000)
        for t in tiempos:
            d = pg.evaluate("t=>{setT(t);return document.getElementById('c').toDataURL('image/jpeg',.96)}", t)
            recibe(base64.b64decode(d.split(",")[1]))
        b.close()


if a.prueba:
    from PIL import Image
    t0, ims = time.time(), []
    fotogramas(a.prueba, lambda d: ims.append(Image.open(io.BytesIO(d))))
    w, h = a.ancho, a.ancho * 16 // 9; c = min(len(ims), 1900 // w)
    o = Image.new("RGB", (w * c, h * -(-len(ims) // c)))
    for i, im in enumerate(ims): o.paste(im.resize((w, h), Image.LANCZOS), (i % c * w, i // c * h))
    o.save(aqui / "tmp/prueba.jpg", quality=92); print("ok", round(time.time() - t0, 1), "s")
else:
    def parte(k):
        x = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "image2pipe", "-c:v", "mjpeg", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "12",
                              "-preset", "veryfast", "-pix_fmt", "yuv420p", str(aqui / f"tmp/parte{k}.mp4")], stdin=subprocess.PIPE)
        fotogramas([i / FPS for i in range(N * k // PARTES, N * (k + 1) // PARTES)], x.stdin.write)
        x.stdin.close(); x.wait()
    hilos = [threading.Thread(target=parte, args=(k,)) for k in range(PARTES)]
    [h.start() for h in hilos]; [h.join() for h in hilos]
    print("imagen ok"); subprocess.run(["python", str(aqui / "montar.py"), a.salida], check=True)
