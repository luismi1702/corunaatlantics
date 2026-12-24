import json, numpy as np
src=open('rutas2.py',encoding='utf-8').read(); exec(src[:src.index('def clasifica')])
# plantillas en (lateral hacia su banda, profundidad), yardas
def T(*p): return np.array(p,float)
PL={}
for b in (3,5,7,9):
    PL[f'Post@{b}']=('Post',T((0,0),(0,b),(-5,b+7)))
    PL[f'Corner@{b}']=('Corner',T((0,0),(0,b),(5,b+7)))
    PL[f'In@{b}']=('In / Dig',T((0,0),(0,b),(-9,b+.5)))
    PL[f'Out@{b}']=('Out',T((0,0),(0,b),(8,b)))
    PL[f'Come@{b}']=('Comeback',T((0,0),(0,b+2),(2.5,b)))
    PL[f'Hook@{b}']=('Hook / Curl',T((0,0),(0,b+2),(-1,b+.5)))
PL['Vert']=('Vertical (go)',T((0,0),(0,14)))
PL['Vert2']=('Vertical (go)',T((0,0),(1.5,14)))
for k in (1,2): PL[f'Slant{k}']=('Slant',T((0,0),(-.5,k),(-8,k+7)))
for k in (1,2): PL[f'Drag{k}']=('Cruce (drag)',T((0,0),(-1,k),(-13,k+1.5)))
PL['Flat']=('Flat',T((0,0),(6,1.5)))
for k in (1,2,3): PL[f'Wheel{k}']=('Wheel',T((0,0),(3+k,1),(5+k,12)))
PL['Bloq']=('Bloquea / protege',T((0,0),(0,1)))
def remuestrea(p,L,n=24):
    seg=np.hypot(*np.diff(p,axis=0).T); c=np.r_[0,np.cumsum(seg)]
    if c[-1]<1e-6: return np.repeat(p[:1],n,0)
    u=np.linspace(0,min(L,c[-1]),n)
    return np.c_[np.interp(u,c,p[:,0]),np.interp(u,c,p[:,1])]
def clasifica3(tr,s,fin,d,lado,LMAX=12):
    a=np.array([q for q in tr if s<=q[0]<=min(fin+0.2,s+3.5)])
    if len(a)<8: return '?'
    X=a[:,1]*(1 if d>0 else -1); Y=(a[:,2]-a[0,2])*d
    p=np.c_[(X-X[0])*np.sign(lado or 1),Y]
    L=np.hypot(*np.diff(p,axis=0).T).sum()
    if L<2.5: return 'Bloquea / protege'
    L=min(L,LMAX); q=remuestrea(p,L)
    best=min(PL.items(),key=lambda kv: np.mean(np.hypot(*(q-remuestrea(kv[1][1],L)).T)))
    return best[1][0]
if __name__=='__main__':
    FAM={'Vertical (go)':'V','Post':'V','Corner':'V','Wheel':'V','Slant':'D','In / Dig':'D','Cruce (drag)':'D','Out':'F','Flat':'F','Comeback':'C','Hook / Curl':'C','Bloquea / protege':'B'}
    for LMAX in (8,10,12,15):
        ok=fam=tot=0; fallos=[]
        for tag,et in ETI.items():
            r=json.load(open(f'v1/res2_{tag}.json')); pos,xq=posiciones(r); inv={v:k for k,v in pos.items()}
            fx=lambda x: x if r['dir']>0 else 25-x
            for pp,lab in et.items():
                if pp not in inv: continue
                k=inv[pp]; c=clasifica3(r['tray'][k],r['snap'],r['fin'],r['dir'],fx(r['ataque'][k][0])-xq,LMAX)
                tot+=1; ok+=c==lab; fam+=FAM[c]==FAM[lab]
                if c!=lab: fallos.append(f'{tag} {pp}: tú {lab} / sistema {c}')
        print(f'L={LMAX}: exactas {ok}/{tot}, familia {fam}/{tot}')
    print('\n'.join(fallos))
