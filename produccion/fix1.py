import cv2,numpy as np
from PIL import Image
import os; D=os.path.dirname(os.path.abspath(__file__))+'/as/'
i=Image.open(D+'nea.png'); a=np.asarray(i.getchannel('A')).astype(np.float32); h,w=a.shape; x=np.arange(w)/w; y=np.arange(h)/h
s=lambda v:np.clip(v,0,1)**2*(3-2*np.clip(v,0,1))
m=np.minimum(s((1-x)/.16)[None]+s((.52-y)/.05)[:,None],1)*np.minimum(s(x/.10)[None]+s((.52-y)/.05)[:,None],1)*s((1-y)/.22)[:,None]
b=(a*m).astype(np.uint8); i.putalpha(Image.fromarray(b)); i.save(D+'nea2.png')
for n,c in (('sil1',(59,13,27)),('sil2',(194,47,72))):
    Image.fromarray(np.dstack([np.full((h,w),v,np.uint8) for v in c]+[b]),'RGBA').resize((w//2,h//2),Image.LANCZOS).save(D+n+'.png')
s0=cv2.imread(D+'surco.jpg'); H,W=s0.shape[:2]; M=np.zeros((H,W),np.uint8)
cv2.rectangle(M,(int(W*.4275),int(H*.719)),(int(W*.6475),int(H*.981)),255,9)
s0=cv2.inpaint(s0,M,4,cv2.INPAINT_TELEA); cv2.imwrite(D+'surco2.jpg',s0,[1,93])
c=cv2.imread(D+'ct.jpg'); g=cv2.cvtColor(c,cv2.COLOR_BGR2GRAY); c[g<26]=0
c[:14]=0; c[-14:]=0; c[:,:14]=0; c[:,-60:]=0; cv2.imwrite(D+'ct2.jpg',c,[1,94])
print('ok')
