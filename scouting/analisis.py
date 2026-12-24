# resumen de todas las jugadas: formacion, rutas, cobertura, rusher + diagramas
import json, glob, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
def P(tr,t):
    a=np.array(tr); j=np.argmin(abs(a[:,0]-t)); return a[j,1:] if abs(a[j,0]-t)<0.3 else None
def ruta(tr,s,d,x0c):
    # profundidad (hacia donde ataca) y desplazamiento lateral (+ hacia fuera, - hacia dentro)
    a=np.array([p for p in tr if s<=p[0]<=s+3.0])
    if len(a)<10: return 'sin datos',0,0
    dep=(a[:,2]-a[0,2])*d; lat=(a[:,1]-a[0,1])*np.sign(a[0,1]-x0c or 1)
    D=dep.max(); Lf=lat[-1]; Dl=dep[-1]
    if D<2.5: return ('flat' if Lf>2 else 'cruce corto' if Lf<-4 else 'corta/bloqueo'),D,Lf
    if D>=9 and abs(Lf)<4: return 'vertical',D,Lf
    if D-Dl>2: return 'hook/comeback',D,Lf
    if Lf<-3: return ('slant' if np.argmax(dep>2)<12 else 'in/cruce'),D,Lf
    if Lf>3: return 'out',D,Lf
    return 'vertical corta',D,Lf
filas=[]; import sys
PRE=sys.argv[1] if len(sys.argv)>1 else 'res'
res=sorted(glob.glob(PRE+'_[0-9]*_*.json'),key=lambda f:[float(x) for x in f[len(PRE)+1:-5].split('_')])
for f in res:
    r=json.load(open(f)); s=r['snap']; d=r['dir']; tr={k:v for k,v in r['tray'].items() if len(v)>3}
    of=r['ataque']; de=r['defensa']; qb=str(r['qb'])
    xq=of[qb][0] if qb in of else 12.5
    rec=[k for k in of if k!=qb]
    # center: el del ataque mas cercano en X al QB
    cen=min(rec,key=lambda k:abs(of[k][0]-xq)) if rec else None
    if cen and abs(of[cen][0]-xq)>2.5: cen=None  # center tapado por el QB
    izq=sum(1 for k in rec if k!=cen and of[k][0]<xq-1); dch=sum(1 for k in rec if k!=cen and of[k][0]>xq+1)
    rutas={k:ruta(tr[k],s,d,xq)[0] for k in rec if k in tr and k!=cen}
    # rusher: defensor que mas se acerca al QB en el primer 1.5 s
    rush=None; best=99
    for k in de:
        if k not in tr or qb not in tr: continue
        ds=[np.hypot(*(P(tr[k],t)-P(tr[qb],t))) for t in np.arange(s+0.3,s+1.6,0.1) if P(tr[k],t) is not None and P(tr[qb],t) is not None]
        if ds and min(ds)<best: best=min(ds); rush=k
    # cobertura: cada defensor (no rusher) vs su receptor mas cercano
    hombre=0; zona=0
    for k in de:
        if k==rush or k not in tr: continue
        segs=[]
        for t in np.arange(s+0.5,min(r['fin'],s+3.5),0.2):
            p=P(tr[k],t)
            if p is None: continue
            dd=[(np.hypot(*(p-q)),j) for j in rutas if (q:=P(tr[j],t)) is not None]
            if dd: segs.append(min(dd))
        if len(segs)<4: continue
        ids=[j for _,j in segs]; prin=max(set(ids),key=ids.count)
        # al hombre: mismo receptor casi siempre, a <6 yd, y se mueve con el (misma direccion y recorrido parecido)
        t0,t1=s+0.5,min(r['fin'],s+3.5)
        a0,a1,b0,b1=P(tr[k],t0),P(tr[k],t1),P(tr[prin],t0),P(tr[prin],t1)
        sigue=False
        if all(v is not None for v in (a0,a1,b0,b1)):
            dd,dr=a1-a0,b1-b0; nr=np.hypot(*dr); nd=np.hypot(*dd)
            if nr>5 and nd>0.6*nr and np.dot(dd,dr)/(nd*nr+1e-9)>0.7: sigue=True
        if ids.count(prin)/len(ids)>0.8 and np.mean([x for x,_ in segs])<6 and sigue: hombre+=1
        else: zona+=1
    cob='hombre' if hombre>zona else 'zona' if zona>hombre else 'mixta' if hombre else '?'
    los_yd=(r['los']-10) if d>0 else (60-r['los'])  # yardas desde la propia linea de gol
    filas.append(dict(t=f[len(PRE)+1:-5].replace('_',':'),ataca=r['ataca'],dir=d,los=round(los_yd,1),n_of=len(of),n_de=len(de),
        form=f'{izq}x{dch}',rutas=rutas,rush=rush,cob=f'{cob} ({hombre}H/{zona}Z)',dur=round(r['fin']-s,1),r=r,cen=cen))
json.dump([{k:v for k,v in x.items() if k!='r'} for x in filas],open(f'resumen_{PRE}.json','w'),indent=1)
for x in filas:
    print(f"{x['t']:>8} {x['ataca']:7} LOS {x['los']:5} yd | {x['n_of']}A {x['n_de']}D | form {x['form']} | {x['cob']:15} | rush {x['rush']} | {', '.join(x['rutas'].values())}")
# diagramas en cuadricula
n=len(filas); cols=6; rows=int(np.ceil(n/cols))
fig,axs=plt.subplots(rows,cols,figsize=(cols*2.6,rows*3.6))
for ax,x in zip(np.ravel(axs),filas):
    r=x['r']; s=r['snap']; d=r['dir']; los=r['los']
    ax.set_facecolor('#3d8b3d'); ax.set_xlim(0,25); ax.set_ylim(-4,22); ax.set_xticks([]); ax.set_yticks([])
    ax.axhline(0,color='w',lw=1,ls='--')
    colA='#1f5fd6' if r['ataca']=='azules' else 'white'; colD='white' if r['ataca']=='azules' else '#1f5fd6'
    for k,tr in r['tray'].items():
        a=np.array([p for p in tr if s-0.05<=p[0]<=min(r['fin']+0.3,s+4)])
        if len(a)<2: continue
        X=a[:,1] if d>0 else 25-a[:,1]; Y=(a[:,2]-los)*d
        A=k in r['ataque']; c=colA if A else colD
        ax.plot(X,Y,color=c,lw=1.2,ls='-' if A else ':')
        ax.plot(X[0],Y[0],'o' if A else 'x',color=c,ms=4)
        if A and k in x['rutas']: ax.annotate(x['rutas'][k],(X[-1],Y[-1]),fontsize=5,color='yellow')
    ax.set_title(f"{x['t']} {x['ataca']} {x['form']}\n{x['cob']}",fontsize=7)
for ax in np.ravel(axs)[n:]: ax.axis('off')
plt.tight_layout(); plt.savefig(f'diagramas_{PRE}.png',dpi=110)
