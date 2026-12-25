# Valu E06 v4 wall composite: paint out old peg drawing, hang the SAME drawing.png artwork bigger (~1.5-1.6x old size)
import cv2, numpy as np
ep='/home/claude/thinnai-talks-media/jobs/valu06/img/'
w=cv2.imread(ep+'wall.png'); d=cv2.imread(ep+'drawing.png')
# 1) inpaint old drawing + old peg
m=np.zeros(w.shape[:2],np.uint8); m[85:462,262:575]=255; m[12:130,378:428]=255
w=cv2.inpaint(w,m,9,cv2.INPAINT_TELEA)
# smooth inpaint with wall texture: blur the patch a bit
blur=cv2.GaussianBlur(w,(0,0),6); mm=cv2.GaussianBlur(m,(0,0),5)[:,:,None]/255.
w=(w*(1-mm)+blur*mm).astype(np.uint8)
# 2) paper cut-out from drawing.png
hsv=cv2.cvtColor(d,cv2.COLOR_BGR2HSV)
pm=((hsv[:,:,1]<60)&(hsv[:,:,2]>150)).astype(np.uint8)
pm=cv2.morphologyEx(pm,cv2.MORPH_CLOSE,np.ones((41,41),np.uint8))
n,l,st,_=cv2.connectedComponentsWithStats(pm); i=1+np.argmax(st[1:,4]); x,y,bw,bh=st[i][:4]
pm=(l==i).astype(np.uint8)*255
pm=cv2.morphologyEx(pm,cv2.MORPH_CLOSE,np.ones((61,61),np.uint8))
cnts,_=cv2.findContours(pm,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE); pm=np.zeros_like(pm); cv2.drawContours(pm,cnts,-1,255,-1)
paper=d[y:y+bh,x:x+bw]; pa=pm[y:y+bh,x:x+bw]
TW=455; TH=int(bh*TW/bw); paper=cv2.resize(paper,(TW,TH),interpolation=cv2.INTER_AREA); pa=cv2.resize(pa,(TW,TH))
# slight rotation
R=cv2.getRotationMatrix2D((TW/2,10),-2.0,1.0)
paper=cv2.warpAffine(paper,R,(TW,TH),borderValue=(255,255,255)); pa=cv2.warpAffine(pa,R,(TW,TH))
X0,Y0=35,48
# warm the paper to the wall light
paper=np.clip(paper.astype(np.float32)*np.float32([0.88,0.95,1.0]),0,255)
a=cv2.GaussianBlur(pa,(0,0),1.2)[:,:,None]/255.
# shadow
sh=np.zeros(w.shape[:2],np.float32); sh[Y0+14:Y0+14+TH,X0+16:X0+16+TW]=pa/255.
sh=cv2.GaussianBlur(sh,(0,0),12)[:,:,None]*0.35
w=(w*(1-sh)).astype(np.float32)
roi=w[Y0:Y0+TH,X0:X0+TW]; w[Y0:Y0+TH,X0:X0+TW]=roi*(1-a)+paper*a
# 3) wooden peg on the string at the new paper top
peg=cv2.imread(ep+'wall.png')[18:125,382:424]
px=X0+TW//2-21; w[22:22+peg.shape[0],px:px+peg.shape[1]]=peg
cv2.imwrite(ep+'wall_v4.png',np.clip(w,0,255).astype(np.uint8))
print('paper',TW,TH,'at',X0,Y0)
