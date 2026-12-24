# uso: python jugada2.py <json> <t_snap> <tag>
import json,cv2,numpy as np,sys
js,ts0,tag=sys.argv[1],float(sys.argv[2]),sys.argv[3]
VID=sys.argv[4]
d=json.load(open(js)); keys=sorted(d,key=float); T=np.array([float(k) for k in keys])
cap=cv2.VideoCapture(VID)
tr={}
for k in keys:
    for o in d[k]: tr.setdefault(o['id'],{})[float(k)]=o
def bluef(f,b):
    x1,y1,x2,y2=map(int,b); h=y2-y1; w=x2-x1
    up=f[y1+int(.18*h):y1+int(.45*h),x1+int(.2*w):max(x2-int(.2*w),x1+int(.2*w)+1)]
    if up.size==0: return None
    hu=cv2.cvtColor(up,cv2.COLOR_BGR2HSV).reshape(-1,3)
    if NARANJA:
        # rival de naranja (Oviedo): de lejos el camuflaje azul claro de Towers da poco azul
        # saturado, asi que se mira con saturacion > 40. 1 = azul, 0 = naranja, 0.5 = ninguno
        # (arbitros, de blanco y negro), que se quita de la jugada
        if ((hu[:,0]<20)&(hu[:,1]>100)).mean()>0.04: return 0.0
        if ((hu[:,0]>90)&(hu[:,0]<130)&(hu[:,1]>40)).mean()>0.15: return 1.0
        return 0.5
    return ((hu[:,0]>100)&(hu[:,0]<130)&(hu[:,1]>100)).mean()
# COLOR=naranja cuando el equipo que no es azul va de naranja (ver LEEME)
NARANJA=__import__('os').environ.get('COLOR','')=='naranja'
# color en 6 instantes alrededor del snap
B={}
for t in np.linspace(ts0-1.2,ts0+0.3,6):
    k=keys[np.argmin(abs(T-t))]; cap.set(cv2.CAP_PROP_POS_MSEC,float(k)*1000); ok,f=cap.read()
    for o in d[k]:
        v=bluef(f,o['box'])
        if v is not None: B.setdefault(o['id'],[]).append(v)
ks=keys[np.argmin(abs(T-ts0))]
en=[o for o in d[ks] if 0.3<o['X']<24.7]
ym=np.median([o['Y'] for o in en]); en=[o for o in en if abs(o['Y']-ym)<12]
az=lambda o:np.median(B.get(o['id'],[0]))
UMB=0.08
if NARANJA: en=[o for o in en if not 0.3<az(o)<0.7]   # fuera arbitros
gB=[o for o in en if az(o)>UMB]; gW=[o for o in en if az(o)<=UMB]
ataca='azules'; metodo=''
desp=[]
for o in en:
    v=tr.get(o['id'],{}); tt=[t for t in v if ts0+0.8<=t<=ts0+1.6]
    if tt: desp.append(v[max(tt)]['Y']-o['Y'])
dmov=np.sign(np.median(desp)) if desp else 1
if len(gB)>=2 and len(gW)>=2:
    yB=np.median([o['Y'] for o in gB]); yW=np.median([o['Y'] for o in gW])
    up=yB<yW
    fB=max(o['Y'] for o in gB) if up else min(o['Y'] for o in gB)
    fW=min(o['Y'] for o in gW) if up else max(o['Y'] for o in gW)
    L=(fB+fW)/2
    dB=np.median([abs(o['Y']-L) for o in gB]); dW=np.median([abs(o['Y']-L) for o in gW])
    a_esc='blancos' if dW<dB else 'azules'                 # regla 1: el ataque esta mas pegado a la linea
    a_mov='azules' if (yB-yW)*dmov<0 else 'blancos'        # regla 2: el ataque forma detras de hacia donde se mueven todos
    man={}
    try: man=json.load(open('ataque_manual.json'))
    except Exception: pass
    if tag in man: ataca=man[tag]; metodo='manual'
    elif a_esc==a_mov: ataca=a_esc; metodo='coinciden'
    else: ataca=a_esc; metodo='DUDA'
    print(f'  reglas: escalonamiento {a_esc}, movimiento {a_mov} -> {ataca} ({metodo})')
if ataca=='azules':
    of=sorted(gB,key=lambda o:-az(o))[:5]; resto=gW
else:
    of=sorted(gW,key=lambda o:abs(o['Y']-L))[:5]; resto=gB
yo=np.median([o['Y'] for o in of]); yr=np.median([o['Y'] for o in resto]) if resto else yo+5
dir_=1 if yr>yo else -1
los=max(o['Y']*dir_ for o in of)*dir_
de=[o for o in resto if (o['Y']-los)*dir_>-1.0]
de.sort(key=lambda o:abs(o['Y']-los)); de=de[:5]
roles={o['id']:'A' for o in of}; roles.update({o['id']:'D' for o in de})
# trayectoria por rol, cosiendo fragmentos
def tray(i):
    pts={t:(o['X'],o['Y']) for t,o in tr[i].items() if t>=ts0-0.05}
    cur=i
    while True:
        tl=max(tr[cur]); last=tr[cur][tl]
        cand=[]
        for j,v in tr.items():
            if j in roles or j==cur: continue
            t1=min(v)
            if 0<t1-tl<=1.2:
                o=v[t1]; dist=np.hypot(o['X']-last['X'],o['Y']-last['Y'])
                if dist<=1.5+8*(t1-tl): cand.append((dist,j))
        if not cand: break
        cur=min(cand)[1]; pts.update({t:(o['X'],o['Y']) for t,o in tr[cur].items()})
    return dict(sorted(pts.items()))
P={i:tray(i) for i in roles}
# fin de jugada: velocidad mediana < 1 yd/s a partir de +1.5 s
def pos(i,t):
    ts=np.array(list(P[i])); 
    if not len(ts): return None
    j=np.argmin(abs(ts-t)); return P[i][ts[j]] if abs(ts[j]-t)<0.25 else None
tend=ts0+6
for t in np.arange(ts0+1.5,ts0+7,0.1):
    v=[]
    for i in roles:
        a,b=pos(i,t),pos(i,t-0.3)
        if a and b: v.append(np.hypot(a[0]-b[0],a[1]-b[1])/0.3)
    if len(v)>=5 and np.median(v)<1.5: tend=t; break
# QB: atacante más retrasado a +0.7 s
qb=min(of,key=lambda o:min([(pos(o['id'],ts0+dt) or (0,los))[1]*dir_ for dt in np.arange(0.3,1.6,0.1)]))['id']
# portador probable: el atacante hacia el que corren los defensores (persecucion)
sc={o['id']:0.0 for o in of if o['id']!=qb}
for t in np.arange(max(ts0+0.8,tend-1.8),tend+0.01,0.1):
    for j in roles:
        if roles[j]!='D': continue
        a1,a0=pos(j,t),pos(j,t-0.3)
        if not(a1 and a0): continue
        v=np.subtract(a1,a0)/0.3; sp=np.hypot(*v)
        if sp<1: continue
        for i in sc:
            p=pos(i,t)
            if not p: continue
            u=np.subtract(p,a1); dist=np.hypot(*u)
            if dist<0.1: continue
            sc[i]+=max(0,np.dot(v,u)/(sp*dist))*sp/(1+dist/4)
port=max(sc,key=sc.get); print('  persecucion:',{k:round(v,1) for k,v in sc.items()})
ys=[y for t,(x,y) in P[port].items() if t<=tend+0.3]
best=((0,(max(np.array(ys)*dir_)-los*dir_)),port,None)
res=dict(tag=tag,ataca=ataca,metodo=metodo,snap=ts0,fin=round(tend,1),dir=dir_,los=round(los,1),qb=qb,
         portador=best[1] if best else None,ganancia=round(best[0][1],1) if best else None,
         ataque={str(o['id']):(round(o['X'],1),round(o['Y'],1)) for o in of},
         defensa={str(o['id']):(round(o['X'],1),round(o['Y'],1)) for o in de},
         tray={str(i):[(round(t,2),round(x,2),round(y,2)) for t,(x,y) in P[i].items() if t<=tend+0.3] for i in roles})
json.dump(res,open(f'res_{tag}.json','w'))
print(f"{tag}: ataca {ataca}  snap {ts0}  fin +{tend-ts0:.1f}s  ataca {'hacia arriba' if dir_>0 else 'hacia abajo'}  LOS Y={los:.1f}")
print('  ataque  :',sorted(res['ataque'].items(),key=lambda kv:kv[1][0]),' QB',qb)
print('  defensa :',sorted(res['defensa'].items(),key=lambda kv:kv[1][0]))
print('  portador probable:',res['portador'],'ganancia',res['ganancia'])
