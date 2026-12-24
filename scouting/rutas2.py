# clasificacion de rutas en dos tramos (salida + giro), evaluada contra lo que marco el entrenador
import json, numpy as np
ETI={'22_21.8':{'Abierto dcha':'Vertical (go)','Abierto izq':'Slant','Slot dcha':'Vertical (go)'},
 '22_57.4':{'Abierto dcha':'Post','Abierto izq':'Slant','Slot dcha':'Slant'},
 '23_46.2':{'Abierto dcha':'In / Dig','Abierto izq':'Post','Slot dcha':'Wheel'},
 '25_03.0':{'Abierto dcha':'Vertical (go)','Abierto izq':'Comeback','Slot dcha':'Comeback'},
 '45_43.6':{'Abierto dcha':'In / Dig','Abierto izq':'Cruce (drag)','Slot dcha':'In / Dig'},
 '56_40.7':{'Abierto dcha':'Post','Abierto izq':'In / Dig','Slot dcha':'Out'},
 '35_42.1':{'Abierto dcha':'Post','Abierto izq':'Comeback','Slot dcha':'Bloquea / protege'},
 '48_07.5':{'Abierto dcha':'Vertical (go)','Abierto izq':'Vertical (go)','Slot dcha':'Bloquea / protege'},
 '52_06.9':{'Abierto dcha':'Post','Abierto izq':'Wheel'},
 '58_55.6':{'Abierto dcha':'Out','Abierto izq':'Post','Slot izq':'Slant'}}
def posiciones(r):
    d=r['dir']; fx=lambda x: x if d>0 else 25-x
    of={k:fx(v[0]) for k,v in r['ataque'].items()}; qb=str(r['qb']); xq=of[qb]
    rec=[k for k in of if k!=qb]; cen=min(rec,key=lambda k:abs(of[k]-xq)) if rec else None
    if cen and abs(of[cen]-xq)>2.5: cen=None
    pos={}
    L=sorted([k for k in rec if k!=cen and of[k]<xq],key=lambda k:of[k]); R=sorted([k for k in rec if k!=cen and of[k]>=xq],key=lambda k:-of[k])
    for side,lst in (('izq',L),('dcha',R)):
        for i,k in enumerate(lst): pos[k]=f"{['Abierto','Slot','Interior'][min(i,2)]} {side}"
    return pos,xq
def clasifica(tr,s,fin,d,xq_campo,lado):
    a=np.array([p for p in tr if s<=p[0]<=min(fin+0.2,s+3.2)])
    if len(a)<10: return '?'
    X=a[:,1]*(1 if d>0 else -1); Y=(a[:,2]-a[0,2])*d     # Y = profundidad ganada
    out=np.sign(lado)                                    # + hacia su banda
    lat=(X-X[0])*out*(1 if d>0 else 1)
    pts=np.c_[lat,Y]
    if np.hypot(*(pts[-1]-pts[0]))<3 and np.abs(pts).max()<3.5: return 'Bloquea / protege'
    # punto de giro: el de mayor distancia a la recta inicio-fin
    p0,p1=pts[0],pts[-1]; v=p1-p0; n=np.hypot(*v)+1e-9
    dist=np.abs(np.cross(v,pts-p0))/n; ib=int(np.argmax(dist))
    giro=dist[ib]>1.2 and 3<ib<len(pts)-3
    if not giro:
        ang=np.degrees(np.arctan2(v[1],v[0]))   # 90 = recto hacia arriba, 0 = hacia fuera, 180 = hacia dentro
        if v[1]<2: return 'Flat' if v[0]>0 else 'Cruce (drag)'
        if 65<=ang<=115: return 'Vertical (go)'
        if ang>115: return 'Slant' if ang<150 else 'Cruce (drag)'
        return 'Corner' if ang>35 else 'Out'
    s1=pts[ib]-p0; s2=p1-pts[ib]
    a2=np.degrees(np.arctan2(s2[1],s2[0]))
    if s1[1]<2 and s1[0]>1.5 and s2[1]>2: return 'Wheel'
    if s1[1]<2: return 'Flat' if s1[0]>0 else 'Cruce (drag)'
    if s2[1]<-0.8: return 'Comeback' if s2[0]>0 else 'Hook / Curl'
    if a2>150 or (a2>115 and s1[1]<3): return 'In / Dig' if a2>150 else 'Slant'
    if a2>110: return 'Post'
    if a2<30: return 'Out'
    if a2<70: return 'Corner'
    return 'Vertical (go)'
ok=tot=fam=0
FAM={'Vertical (go)':'V','Post':'V','Corner':'V','Wheel':'V','Slant':'D','In / Dig':'D','Cruce (drag)':'D','Out':'F','Flat':'F','Comeback':'C','Hook / Curl':'C','Bloquea / protege':'B'}
for tag,et in ETI.items():
    r=json.load(open(f'v1/res2_{tag}.json')); pos,xq=posiciones(r); inv={v:k for k,v in pos.items()}
    fx=lambda x: x if r['dir']>0 else 25-x
    for p,lab in et.items():
        if p not in inv: print(f'{tag} {p:13} sin jugador'); continue
        k=inv[p]; lado=fx(r['ataque'][k][0])-xq
        c=clasifica(r['tray'][k],r['snap'],r['fin'],r['dir'],xq,lado)
        tot+=1; ok+=c==lab; fam+=FAM.get(c)==FAM.get(lab)
        print(f"{tag} {p:13} tú: {lab:18} sistema: {c:18} {'OK' if c==lab else ('familia' if FAM.get(c)==FAM.get(lab) else '')}")
print(f'exactas {ok}/{tot}, misma familia {fam}/{tot}')
