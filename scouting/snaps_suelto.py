# Detector de snaps con más cobertura que snaps_rel3.py, para retransmisiones (mov_cam.py a 10 fps).
# Candidato = 0,8 s de calma relativa seguida de 2 s con al menos el doble de movimiento.
# Junta candidatos a menos de 6 s. Saca más falsos (corrillos, repeticiones), pero se deja menos snaps.
# uso: python snaps_suelto.py mov.npy [inicio_s] > cand.txt   (formato: m:ss.s segundos)
import numpy as np, sys
s = np.load(sys.argv[1]); t0 = float(sys.argv[2]) if len(sys.argv) > 2 else 0
sm = np.convolve(s, np.ones(3) / 3, 'same'); n = len(sm); p25 = np.percentile(sm, 25)
out = []
for i in range(max(10, int(t0 * 10)), n - 25):
    pre = sm[i - 8:i + 1].mean(); post = np.median(sm[i + 3:i + 23])
    if post > 2 * pre and post > p25 and sm[i + 1] > sm[i] and (not out or i / 10 - out[-1] > 6):
        out.append(i / 10)
for t in out: print(f'{int(t // 60)}:{t % 60:04.1f} {t:.1f}')
print(len(out), 'snaps', file=sys.stderr)
