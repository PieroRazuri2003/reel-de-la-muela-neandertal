import cv2,numpy as np
import os; D=os.path.dirname(os.path.abspath(__file__))+'/'
im=cv2.imread(D+'as/corona.png',cv2.IMREAD_UNCHANGED); f=im[:,:,:3].astype(np.float32); hi=f-cv2.GaussianBlur(f,(0,0),7)
H,W=f.shape[:2]; loc=np.sqrt(cv2.GaussianBlur((hi**2).mean(2),(0,0),4))  # contraste local
out=f.copy()
for cx,cy,rx,ry,dx,dy in ((832,465,36,56,-72,8),(785,560,36,54,-70,-22),(962,597,46,58,78,30),(730,720,38,56,-14,96),(815,920,38,36,72,22)):
    M=np.zeros((H,W),np.float32); cv2.ellipse(M,(cx,cy),(rx,ry),18,0,360,1,-1); M=cv2.GaussianBlur(M,(0,0),6)
    src=np.roll(hi,(-dy,-dx),(0,1)); ref=np.roll(loc,(-dy,-dx),(0,1)); need=np.clip(1-loc/np.maximum(ref,1),0,1)   # solo donde falta grano
    out+=src*(M*np.sqrt(need))[...,None]
im[:,:,:3]=np.clip(out,0,255); cv2.imwrite(D+'as/corona2.png',im)
c=im[340:940,560:1160,:3]; cv2.imwrite(D+'h5.jpg',cv2.resize(c,(900,900),interpolation=cv2.INTER_AREA))
