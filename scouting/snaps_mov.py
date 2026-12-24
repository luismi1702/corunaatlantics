import numpy as np, sys
s=np.load(sys.argv[1]); off=float(sys.argv[2]) if len(sys.argv)>2 else 0
sm=np.convolve(s,np.ones(3)/3,'same'); n=len(sm); out=[]
i=15
while i<n-25:
    pre=sm[i-10:i+1]           # 1 s antes, quietos
    post=sm[i+3:i+20]          # 0.3-2 s despues
    if pre.max()<0.25*np.median(post) and np.median(post)>8 and pre.mean()<6:
        # el inicio: primer frame que sube por encima de 3x el nivel quieto
        base=max(pre.mean(),0.5); j=i
        while j<i+15 and sm[j]<3*base+2: j+=1
        # subida rapida: alcanza la mitad del pico en <0.8 s
        pk=post.max(); k=j
        while k<n-1 and sm[k]<0.5*pk: k+=1
        if (k-j)<=8:
            out.append((round(off+j/10,1),round(float(np.median(post)),1),round(float(pre.mean()),1),(k-j)/10))
            i=j+25; continue
    i+=1
# salida del huddle: si hay otro candidato 4-12 s despues, este es el huddle y no el snap
out=[o for i,o in enumerate(out) if not (i+1<len(out) and 4<=out[i+1][0]-o[0]<=16)]
for o in out: print(f'{int(o[0]//60)}:{o[0]%60:04.1f}  post {o[1]}  pre {o[2]}  subida {o[3]}s')
print(len(out),'snaps')
