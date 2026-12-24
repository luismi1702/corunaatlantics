# Como mov.py, pero sin calibracion: la zona del campo es un poligono en pixeles (1920x1080).
# uso: python mov_mask.py <video> <salida.npy> "x1,y1 x2,y2 ..."
import subprocess, numpy as np, cv2, sys, time
src,out,pol=sys.argv[1],sys.argv[2],sys.argv[3]
W,Hh=640,360
poly=np.int32([[float(v)/3 for v in p.split(',')] for p in pol.split()])
mask=np.zeros((Hh,W),np.uint8); cv2.fillPoly(mask,[poly],1)
wt=mask.astype(np.float32)
cmd=['ffmpeg','-nostdin','-loglevel','error','-i',src,'-vf',f'fps=10,scale={W}:{Hh},format=gray','-f','rawvideo','-']
p=subprocess.Popen(cmd,stdout=subprocess.PIPE,bufsize=10**8)
prev=None; sig=[]
while True:
    b=p.stdout.read(W*Hh)
    if len(b)<W*Hh: break
    f=cv2.GaussianBlur(np.frombuffer(b,np.uint8).reshape(Hh,W),(3,3),0)
    sig.append(0 if prev is None else float(((cv2.absdiff(f,prev)>14)*wt).sum()))
    prev=f
np.save(out,np.array(sig)); print(len(sig),'frames')
