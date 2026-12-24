# Amplía instantes concretos con las detecciones numeradas. uso: python ../../zoom_asistido.py <tag> <video> <t1,t2,...>
import json,cv2,sys,numpy as np
tag,vid=sys.argv[1:3];m,s=tag.split('_');S=int(m)*60+float(s);D=json.load(open(f'det_{tag}.json'));cap=cv2.VideoCapture(vid);tiles=[]
for t in map(float,sys.argv[3].split(',')):
    n=round((t+1)*30);cap.set(cv2.CAP_PROP_POS_MSEC,(S-1)*1000)
    for _ in range(n+1): ok,f=cap.read()
    L=[(i,o) for i,o in enumerate(D[n]['d']) if 0.8<o['X']<24.6 and 0<o['Y']<60]
    B=np.array([o['box'] for _,o in L]);xa,ya,xb,yb=int(B[:,0].min()-12),int(B[:,1].min()-10),int(B[:,2].max()+12),int(B[:,3].max()+10)
    K=1500/(xb-xa);g=cv2.resize(f[ya:yb,xa:xb],None,fx=K,fy=K,interpolation=cv2.INTER_CUBIC);print('t',t)
    for i,o in L:
        b=o['box'];print('  ',i,[round(z) for z in b],'az',round(o['az'],2),'bl',round(o['bl'],2),'XY',round(o['X'],1),round(o['Y'],1),'c',round(o['c'],2))
        p=[int((b[j]-(xa,ya)[j%2])*K) for j in range(4)];c=[(0,255,255),(255,0,255),(0,255,0),(0,140,255)][i%4]
        cv2.rectangle(g,p[:2],p[2:],c,1);cv2.putText(g,str(i),(p[0]+2,p[1]+18 if i%2 else p[3]-4),0,.65,c,2)
    cv2.putText(g,f'+{t}',(5,30),0,1,(0,0,255),3);tiles.append(g)
for k in range(0,len(tiles),3): cv2.imwrite(f'zoom_{k//3}.jpg',np.vstack(tiles[k:k+3]))
