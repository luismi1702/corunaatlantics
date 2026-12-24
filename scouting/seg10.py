# seguimiento de las 10 plazas (5 ataque + 5 defensa) desde el snap
# uso: python seg10.py <tag>   -> lee rap_<tag>.json y res_<tag>.json, escribe res2_<tag>.json
import json, sys, numpy as np
from scipy.optimize import linear_sum_assignment
tag=sys.argv[1]
d=json.load(open(f'rap_{tag}.json')); r=json.load(open(f'res_{tag}.json'))
keys=sorted(d,key=float); T=np.array([float(k) for k in keys]); s=r['snap']
t_end=min(r['fin']+1.0,s+7.0)
k0=int(np.argmin(abs(T-s)))
azul_of=r['ataca']=='azules'
slots=[]
for eq,dic in (('A',r['ataque']),('D',r['defensa'])):
    for i,(x,y) in dic.items():
        blue=(eq=='A')==azul_of
        slots.append(dict(id=i,eq=eq,blue=blue,p=np.array([x,y],float),v=np.zeros(2),miss=0,tray=[],real=0,n=0))
def team_cost(det,blue):
    b=det['col'][0]
    if blue: return 0 if b>0.08 else (1.0 if b<0.02 else 0.4)
    return 0 if b<0.04 else (1.0 if b>0.15 else 0.4)
for k in range(k0,len(keys)):
    t=T[k]
    if t>t_end: break
    dt=(T[k]-T[k-1]) if k>k0 else 0
    dets=[o for o in d[keys[k]] if 0<o['X']<25.5 and -2<o['Y']<72]
    P=np.array([sl['p']+sl['v']*dt for sl in slots])
    if dets:
        D=np.array([[o['X'],o['Y']] for o in dets])
        C=np.linalg.norm(P[:,None]-D[None],axis=2)
        gate=np.array([0.9+0.35*sl['miss'] for sl in slots])
        Cc=C+np.array([[team_cost(o,sl['blue']) for o in dets] for sl in slots])
        Cc[C>gate[:,None]]=1e3
        ri,ci=linear_sum_assignment(Cc)
        asig={a:b for a,b in zip(ri,ci) if Cc[a,b]<1e3}
        # dos jugadores en una sola caja: la plaza sin asignar puede compartir deteccion cercana
        for a in range(len(slots)):
            if a in asig: continue
            j=int(np.argmin(Cc[a]))
            if C[a,j]<0.8: asig[a]=j
    else: asig={}
    for a,sl in enumerate(slots):
        sl['n']+=1
        if a in asig:
            z=D[asig[a]]
            if dt>0:
                vn=(z-sl['p'])/dt; sp=np.linalg.norm(vn)
                if sp>10: vn*=10/sp
                sl['v']=0.6*sl['v']+0.4*vn
            sl['p']=0.5*(sl['p']+sl['v']*dt)+0.5*z if dt>0 else z
            sl['miss']=0; sl['real']+=1
        else:
            sl['v']*=0.9; sl['p']=sl['p']+sl['v']*dt; sl['miss']+=1
        sl['tray'].append((round(float(t),2),round(float(sl['p'][0]),2),round(float(sl['p'][1]),2)))
# suavizado final (media movil 5 fotogramas)
for sl in slots:
    a=np.array(sl['tray'])
    if len(a)>5:
        for c in (1,2): a[2:-2,c]=np.convolve(a[:,c],np.ones(5)/5,'valid')
    sl['tray']=[tuple(map(float,x)) for x in a]
r2=dict(r); r2['tray']={sl['id']:sl['tray'] for sl in slots}
r2['cobertura_seg']={sl['id']:round(sl['real']/max(sl['n'],1),2) for sl in slots}
json.dump(r2,open(f'res2_{tag}.json','w'))
print(tag,'seguido con deteccion real:',np.round(np.mean(list(r2['cobertura_seg'].values())),2))
