import cv2,json,sys,numpy as np
tag=sys.argv[1]; fn=sys.argv[2] if len(sys.argv)>2 else 'res2'
r=json.load(open(f'{fn}_{tag}.json')); Hi=np.linalg.inv(np.load('H.npy'))
cap=cv2.VideoCapture(f'clips/p_{tag}.mp4'); s=r['snap']; tiles=[]
# zona de recorte alrededor de los jugadores
pts=[]
for v in r['tray'].values():
    for t,x,y in v:
        q=Hi@np.array([x,y,1]); pts.append(q[:2]/q[2])
pts=np.array(pts); x0,y0=np.percentile(pts,2,axis=0)-[60,90]; x1,y1=np.percentile(pts,98,axis=0)+[60,20]
x0,y0=max(int(x0),0),max(int(y0),0); x1,y1=min(int(x1),1920),min(int(y1),1080)
for dt in [0,0.8,1.6,2.4,3.2,4.0]:
    t=s+dt; cap.set(cv2.CAP_PROP_POS_MSEC,t*1000); ok,f=cap.read()
    if not ok: break
    for i,v in r['tray'].items():
        a=np.array(v); j=np.argmin(abs(a[:,0]-t))
        if abs(a[j,0]-t)>0.1: continue
        q=Hi@np.array([a[j,1],a[j,2],1]); q=(q[:2]/q[2]).astype(int)
        c=(0,255,255) if i in r['ataque'] else (255,0,255)
        cv2.circle(f,tuple(q),4,c,-1); cv2.putText(f,('A' if i in r['ataque'] else 'D')+i,(q[0]-8,q[1]+16),cv2.FONT_HERSHEY_SIMPLEX,.45,c,2)
    c=f[y0:y1,x0:x1]; sc=900/c.shape[1]; c=cv2.resize(c,None,fx=sc,fy=sc)
    cv2.putText(c,f'+{dt:.1f}s',(8,25),cv2.FONT_HERSHEY_SIMPLEX,.8,(255,255,255),2); tiles.append(c)
cv2.imwrite(f'ver_{fn}_{tag}.jpg',np.vstack(tiles))
