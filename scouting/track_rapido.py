import cv2, numpy as np, json, sys, time
from ultralytics import YOLO
src,tag=sys.argv[1],sys.argv[2]; T0,T1=float(sys.argv[3]),float(sys.argv[4]); FPS_OBJ=float(sys.argv[5]) if len(sys.argv)>5 else 10; Y0,Y1=map(int,__import__("os").environ.get("CROP","300,880").split(","))
H=np.load('H.npy'); model=YOLO(sys.argv[6] if len(sys.argv)>6 else 'yolo11s.pt'); IMG=int(sys.argv[7]) if len(sys.argv)>7 else 1280
cap=cv2.VideoCapture(src); fps=cap.get(5); paso=round(fps/FPS_OBJ)
cap.set(cv2.CAP_PROP_POS_MSEC,T0*1000); k0=int(round(T0*fps)); res={}; k=k0-1; t0=time.time()
def col(c):
    hsv=cv2.cvtColor(c,cv2.COLOR_BGR2HSV); h,s,v=hsv[...,0],hsv[...,1],hsv[...,2]; n=max(c.shape[0]*c.shape[1],1)
    return [float(((h>95)&(h<130)&(s>90)&(v>60)).sum()/n), float(((s<50)&(v>150)).sum()/n), float((v<55).sum()/n)]
while True:
    k+=1
    if k%paso: 
        if not cap.grab(): break
        continue
    ok,f=cap.read()
    if not ok: break
    t=k/fps
    if t>T1: break
    g=f[Y0:Y1]
    r=model.track(g,persist=True,classes=[0],imgsz=IMG,conf=0.15,tracker='bytetrack.yaml',verbose=False)[0]
    fr=[]
    if r.boxes.id is not None:
        for b,i in zip(r.boxes.xyxy.numpy(),r.boxes.id.numpy()):
            x1,y1,x2,y2=b; y1+=Y0; y2+=Y0
            X,Y=cv2.perspectiveTransform(np.float32([[[(x1+x2)/2,y2]]]),H)[0][0]
            if not(-3<X<28 and -3<Y<73): continue
            hh=y2-y1; c=f[int(y1+.15*hh):int(y1+.5*hh),int(x1):int(x2)]
            fr.append(dict(id=int(i),box=[float(x1),float(y1),float(x2),float(y2)],X=float(X),Y=float(Y),col=col(c) if c.size else [0,0,0]))
    res[round(t,2)]=fr
json.dump(res,open(f'rap_{tag}.json','w'))
print(f'{len(res)} fotogramas en {time.time()-t0:.0f}s')
