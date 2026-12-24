# une varias listas de candidatos (segundos en la 2a columna) quitando los que distan < 5 s
import sys
ts = sorted(float(l.split()[1]) for f in sys.argv[1:] for l in open(f) if 'post' in l)
out = []
for t in ts:
    if not out or t - out[-1] >= 5: out.append(t)
for t in out: print(f'{int(t//60)}:{t%60:04.1f} {t}')
