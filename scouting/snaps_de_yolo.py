# snaps a partir de la senal de snaps_yolo.py (5 fps): quietos >= 2 s y luego >= 4 personas moviendose
import numpy as np, sys
s = np.load(sys.argv[1]); fps = float(sys.argv[2]) if len(sys.argv) > 2 else 5
sm = np.convolve(s, np.ones(2)/2, 'same'); n = len(sm); out = []; i = int(2*fps)
while i < n - 5:
    pre = sm[i-int(2*fps):i]; post = sm[i:i+int(1.5*fps)]
    if pre.mean() <= 1.2 and pre.max() <= 2.5 and np.median(post) >= 3.5 and sm[i] >= 2.5:
        out.append(i / fps); i += int(12*fps); continue
    i += 1
for t in out: print(f'{int(t//60)}:{t%60:04.1f} {t:.1f} post')
print(len(out), 'snaps')
