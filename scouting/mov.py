# uso: python mov.py <video> <salida.npy> [offset_s]
# señal de movimiento dentro del campo, 10 fps, 640x360 gris
import subprocess, numpy as np, cv2, sys, time
src,out=sys.argv[1],sys.argv[2]
W,Hh=640,360
H=np.load('H.npy'); Hi=np.linalg.inv(H)
poly=[]
for X,Y in [(0.5,0),(24.5,0),(24.5,70),(0.5,70)]:
    p=Hi@np.array([X,Y,1.0]); poly.append([p[0]/p[2]/3,p[1]/p[2]/3])
mask=np.zeros((Hh,W),np.uint8); cv2.fillPoly(mask,[np.int32(poly)],1)
# peso = area en yardas^2 de cada pixel (360p), para que lejos y cerca cuenten igual
wt=np.zeros((Hh,W),np.float32)
for y in range(Hh):
    for x in range(0,W,8):
        q=[]
        for dx,dy in [(0,0),(1,0),(0,1)]:
            pp=H@np.array([(x+dx)*3,(y+dy)*3,1.0]); q.append(pp[:2]/pp[2])
        a=abs(np.cross(q[1]-q[0],q[2]-q[0])); wt[y,x:x+8]=a
wt*=mask; wt=np.minimum(wt,np.percentile(wt[mask>0],99))
cmd=['ffmpeg','-nostdin','-loglevel','error','-i',src,'-vf',f'fps=10,scale={W}:{Hh},format=gray','-f','rawvideo','-']
p=subprocess.Popen(cmd,stdout=subprocess.PIPE,bufsize=10**8)
prev=None; sig=[]; t0=time.time()
while True:
    b=p.stdout.read(W*Hh)
    if len(b)<W*Hh: break
    f=cv2.GaussianBlur(np.frombuffer(b,np.uint8).reshape(Hh,W),(5,5),0)
    if prev is not None:
        d=cv2.absdiff(f,prev); sig.append(float(((d>18)*wt).sum()))
    else: sig.append(0)
    prev=f
np.save(out,np.array(sig)); print(len(sig)/10,'s de video en',round(time.time()-t0,1),'s')
