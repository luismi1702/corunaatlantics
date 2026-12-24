import cv2, numpy as np, sys
img = cv2.imread(sys.argv[1])
hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
m = cv2.inRange(hsv, (0,150,150), (18,255,255))
n, lab, st, cen = cv2.connectedComponentsWithStats(m)
out = img.copy()
for i in range(1,n):
    x,y,w,h,a = st[i]
    if a>=6 and y>380:
        print(i, int(cen[i][0]), int(y+h), a)
        cv2.circle(out,(int(cen[i][0]),int(y+h)),8,(255,0,255),2)
        cv2.putText(out,str(i),(int(cen[i][0])+6,int(y+h)-6),0,0.7,(255,0,255),2)
cv2.imwrite(sys.argv[2], out)
