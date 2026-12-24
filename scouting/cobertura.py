# medidas de la defensa por jugada: profundidad, alineacion, seguimiento del receptor
import json, numpy as np, sys
def P(tr,i,t):
    a=np.array(tr[i]); j=np.argmin(abs(a[:,0]-t)); return a[j,1:] if abs(a[j,0]-t)<0.15 else None
def medidas(r):
    tr=r['tray']; s=r['snap']; d=r['dir']; los=r['los']; qb=str(r['qb'])
    rec=[k for k in r['ataque'] if k!=qb and k in tr]; de=[k for k in r['defensa'] if k in tr]
    if len(rec)<2 or len(de)<3: return None
    t1=min(r['fin'],s+2.5)
    # rusher: el defensor que mas se acerca al QB
    def dq(k):
        v=[np.hypot(*(P(tr,k,t)-P(tr,qb,t))) for t in np.arange(s+0.3,s+1.6,0.1) if qb in tr and P(tr,k,t) is not None and P(tr,qb,t) is not None]
        return min(v) if v else 99
    rush=min(de,key=dq) if qb in tr else None
    cob=[k for k in de if k!=rush]
    prof=[];lat=[];corr=[];dist=[];mism=[]
    for k in cob:
        p0=P(tr,k,s)
        if p0 is None: continue
        prof.append(abs(p0[1]-los))
        # receptor mas cercano en el snap y separacion lateral
        cand=[(np.hypot(*(p0-P(tr,j,s))),j) for j in rec if P(tr,j,s) is not None]
        if not cand: continue
        lat.append(min(abs(p0[0]-P(tr,j,s)[0]) for _,j in cand))
        # seguimiento: correlacion de velocidades con el receptor que mejor sigue
        ts=np.arange(s+0.3,t1,0.1); best=-1; bj=None
        vk=[(P(tr,k,t+0.1),P(tr,k,t)) for t in ts]
        for j in rec:
            num=den1=den2=0
            for t,(a1,a0) in zip(ts,vk):
                b1,b0=P(tr,j,t+0.1),P(tr,j,t)
                if a1 is None or a0 is None or b1 is None or b0 is None: continue
                va=a1-a0; vb=b1-b0; num+=va@vb; den1+=va@va; den2+=vb@vb
            c=num/np.sqrt(den1*den2+1e-9)
            if c>best: best,bj=c,j
        corr.append(best)
        dd=[np.hypot(*(P(tr,k,t)-P(tr,bj,t))) for t in ts if P(tr,k,t) is not None and P(tr,bj,t) is not None]
        if dd: dist.append(np.median(dd))
    if not prof: return None
    return dict(prof=float(np.median(prof)),prof_min=float(min(prof)),lat=float(np.median(lat)) if lat else None,
                corr=float(np.median(corr)) if corr else None,dist=float(np.median(dist)) if dist else None,n=len(prof))
if __name__=='__main__':
    # uso: python cobertura.py <equipo azul> <equipo blanco>   (por defecto Towers Pumas)
    AZ=sys.argv[1] if len(sys.argv)>1 else 'Towers'; BL=sys.argv[2] if len(sys.argv)>2 else 'Pumas'
    man=json.load(open('ataque_manual.json')); res={BL:[], AZ:[]}
    for tag,at in man.items():
        try: r=json.load(open(f'res2_{tag}.json'))
        except Exception: continue
        m=medidas(r)
        if m: m['tag']=tag; res[AZ if at=='blancos' else BL].append(m)   # defiende el que no ataca
    json.dump(res,open(f'cobertura_{BL.lower()}.json','w'))
    for eq,L in res.items():
        a=lambda k:np.array([x[k] for x in L if x[k] is not None])
        print(f"{eq} defendiendo ({len(L)} jugadas): profundidad mediana {np.median(a('prof')):.1f} yd (min {np.median(a('prof_min')):.1f}) | "
              f"separacion lateral con su receptor {np.median(a('lat')):.1f} yd | correlacion con un receptor {np.median(a('corr')):.2f} | distancia durante la jugada {np.median(a('dist')):.1f} yd")
