"""Sonido sintetizado (lluvia, truenos, inmersión, burbujas) y unión con la imagen. Lo llama generar.py."""
import pathlib, subprocess, sys, wave
import numpy as np
from scipy.signal import butter, sosfilt
aqui = pathlib.Path(__file__).resolve().parent
SR, DUR = 44100, 16.0
t = np.arange(int(DUR * SR)) / SR
rng = np.random.default_rng(4)
ruido = lambda: rng.standard_normal((2, t.size))
def filt(x, f, tipo="low", o=2): return sosfilt(butter(o, f, tipo, fs=SR, output="sos"), x)
def ss(x, a, b): x = np.clip((x - a) / (b - a), 0, 1); return x * x * (3 - 2 * x)
def norm(x): return x / np.abs(x).max()

fuera = 1 - ss(t, 2.7, 3.05) + ss(t, 11.75, 12.15)
aud = .16 * norm(filt(ruido(), (900, 9000), "band")) * fuera * ss(t, 0, .08)                 # lluvia
aud += .22 * norm(filt(ruido(), 260)) * (.7 + .3 * np.sin(t * 2.2)) * fuera * ss(t, 0, .4)    # mar

def trueno(t0, g, fc, dur, crack):
    d = np.clip(t - t0, 0, None); on = t >= t0
    rod = np.interp(t, np.arange(0, DUR + .1, .09), rng.uniform(.35, 1, int(DUR / .09) + 3)[:len(np.arange(0, DUR + .1, .09))])
    x = norm(filt(ruido(), fc, o=3) * on) * np.exp(-d / dur) * (1 - np.exp(-d * 60)) * rod
    x = x + .8 * np.sin(2 * np.pi * np.cumsum(34 + 60 * np.exp(-d * 9)) / SR) * np.exp(-d * 2.4) * on
    if crack: x = x + crack * norm(filt(ruido(), 1200, "high")) * np.exp(-d * 13) * on
    return g * x
aud += trueno(.2, .32, 180, .9, 0) + trueno(1.12, .36, 200, .8, 0) + trueno(2.0, .85, 420, 1.0, .75)
# inmersión: chapuzón que se apaga de agudo a grave
d = np.clip(t - 2.85, 0, None); on = t >= 2.85
aud += .5 * norm(filt(ruido(), 1500) * on) * np.exp(-d * 4.5) + .45 * norm(filt(ruido(), 300) * on) * np.exp(-d * 1.6)
dentro = ss(t, 2.95, 3.4) * (1 - ss(t, 11.7, 12.2))
d = np.clip(t - 11.65, 0, None); on = t >= 11.65                                        # sale del agua
aud += .42 * norm(filt(ruido(), (500, 6000), 'band') * on) * np.exp(-d * 3.2) * (1 - np.exp(-d * 14))
aud += .30 * norm(filt(ruido(), 130)) * (.75 + .25 * np.sin(t * 1.3)) * dentro
for f, g in ((55, .10), (82.4, .06), (110, .035)): aud += g * np.sin(2 * np.pi * f * t + .6 * np.sin(t * 1.1)) * dentro * (.6 + .4 * ss(t, 7, 10))
for k in range(95):                                                                          # burbujas
    t0 = 2.9 + (rng.exponential(.8) if k < 60 else rng.uniform(0, 8)); L = rng.uniform(.03, .08); f0 = rng.uniform(280, 900)
    if t0 > 11: continue
    i = int(t0 * SR); n = int(L * SR); q = np.arange(n) / SR
    s = np.sin(2 * np.pi * (f0 * q + f0 * 5 * q * q)) * np.sin(np.pi * q / L) ** 2 * rng.uniform(.02, .07); p = rng.random()
    aud[0, i:i+n] += s * p; aud[1, i:i+n] += s * (1 - p)
aud += trueno(3.95, .75, 210, .9, .12) + trueno(6.55, .32, 170, .8, 0)
sube = ss(t, 8.6, 9.73) ** 2 * (t < 9.75); aud += .22 * norm(filt(ruido(), (300, 2500), "band")) * sube
aud += trueno(9.75, .8, 260, 1.0, .2) + trueno(12.75, 1.0, 420, 1.2, .75) + trueno(14.4, .35, 170, .9, 0)
aud = np.tanh(aud * 1.25) * .82 * (1 - ss(t, 15.1, 15.95))
with wave.open(str(aqui / "tmp/audio.wav"), "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((aud.T * 32767).astype("<i2").tobytes())

(aqui / "tmp/partes.txt").write_text("".join(f"file 'parte{k}.mp4'\n" for k in range(3)))
sal = (aqui / sys.argv[1]).resolve()
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-i", str(aqui / "tmp/partes.txt"), "-i", str(aqui / "tmp/audio.wav"),
    "-c:v", "libx264", "-crf", "23", "-maxrate", "14M", "-bufsize", "20M", "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(sal)], check=True)
print("ok", sal)
