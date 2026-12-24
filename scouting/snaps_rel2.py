# snaps_mov.py con umbrales relativos a la propia senal (para mov_mask.py)
import numpy as np, sys
s=np.load(sys.argv[1]); off=float(sys.argv[2]) if len(sys.argv)>2 else 0
sm=np.convolve(s,np.ones(3)/3,'same'); n=len(sm); out=[]
p40,p50=np.percentile(sm,40),np.percentile(sm,50)
i=15
while i<n-25:
    pre=sm[i-10:i+1]; post=sm[i+3:i+20]
    if pre.max()<0.45*np.median(post) and np.median(post)>p50 and pre.mean()<p40:
        base=max(pre.mean(),0.5); j=i
        while j<i+15 and sm[j]<3*base+2: j+=1
        pk=post.max(); k=j
        while k<n-1 and sm[k]<0.5*pk: k+=1
        if (k-j)<=8:
            out.append((round(off+j/10,1),round(float(np.median(post)),1),round(float(pre.mean()),1)))
            i=j+25; continue
    i+=1
out=[o for i,o in enumerate(out) if not (i+1<len(out) and 4<=out[i+1][0]-o[0]<=16)]
for o in out: print(f'{int(o[0]//60)}:{o[0]%60:04.1f}  {o[0]}  post {o[1]}  pre {o[2]}')
print(len(out),'snaps')
