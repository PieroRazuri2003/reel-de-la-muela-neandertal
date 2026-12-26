import cv2,numpy as np
from PIL import Image,ImageFilter
import os; D=os.path.dirname(os.path.abspath(__file__))+'/'
def L(f): return np.asarray(Image.open(D+f).convert('RGB')).astype(np.float32)
def save(rgb,al,n,scale=1,sharp=60):
    im=Image.fromarray(np.dstack([np.clip(rgb,0,255),np.clip(al,0,1)*255]).astype(np.uint8),'RGBA'); bb=im.getchannel('A').point(lambda v:255 if v>20 else 0).getbbox(); im=im.crop((max(0,bb[0]-4),max(0,bb[1]-4),bb[2]+4,bb[3]+4))
    if scale!=1: im=im.resize((round(im.width*scale),round(im.height*scale)),Image.LANCZOS)
    if sharp: a=im.getchannel('A'); im=im.convert('RGB').filter(ImageFilter.UnsharpMask(1.6*scale,sharp,2)); im.putalpha(a)
    im.save(D+'as/'+n+'.png'); print(n,im.size)
def key(a,bg,lo=10,hi=34,grow=0):
    d=np.abs(a-bg).max(2); m=(d>lo+6).astype(np.uint8); m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8)); n,lab,st,_=cv2.connectedComponentsWithStats(m); k=1+np.argmax(st[1:,4]); m=(lab==k).astype(np.uint8)
    c,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); f=np.zeros_like(m); cv2.drawContours(f,c,-1,1,-1); f=cv2.erode(f,np.ones((3,3),np.uint8)); return cv2.GaussianBlur(f.astype(np.float32),(0,0),.9)
g2=L('figpdf/p-003.jpg'); bg=np.median(g2[5:30,5:400].reshape(-1,3),0); print('bg',bg)
# corona vista superior: quitar el recuadro blanco de la figura
c=g2[140:560,55:510].copy(); 
al=key(c,bg)
hsv=cv2.cvtColor(np.clip(c,0,255).astype(np.uint8),cv2.COLOR_RGB2HSV)
M=np.zeros(c.shape[:2],np.uint8); q=np.array([[232,455],[358,340],[397,375],[271,488]])-[55,140]; cv2.polylines(M,[q.astype(np.int32)],True,255,7); cv2.line(M,(352-55,415-140),(420-55,474-140),255,8); M[290:375,362:400]=255*(1-(al[290:375,362:400]>.5)) if False else M[290:375,362:400]
Image.fromarray(np.clip(c,0,255).astype(np.uint8)).resize((910,840)).save(D+'t_a.png')
r=cv2.inpaint(np.clip(c,0,255).astype(np.uint8),M,4,cv2.INPAINT_TELEA).astype(np.float32); save(r,al,'corona',2.6)
Image.fromarray(r.astype(np.uint8)).resize((910,840)).save(D+'t_b.png')
for i,(x0,x1) in enumerate([(545,935),(955,1355),(1362,1737),(1760,2150)]): 
    s=g2[25:672,x0:x1]; save(s,key(s,bg),f'lado{i}',1.7)
Image.fromarray(g2[690:1440,4:1074].astype(np.uint8)).save(D+'as/macro.png')
g6=L('figpdf/p-007.jpg'); b6=np.median(g6[5:60,5:60].reshape(-1,3),0); print(b6)
s=g6[140:790,385:965]; save(s,key(s,b6),'perf_c1',1.5); s=g6[140:790,970:1560]; save(s,key(s,b6),'perf_c2',1.5)
s=g6[100:520,130:285]; save(s,key(s,b6),'perf_a1',2); s=g6[100:520,290:445]; save(s,key(s,b6),'perf_a2',2)
g4=L('figpdf/p-005.png'); w=np.array([255,255,255.]); 
for n,(x0,y0,x1,y1) in dict(p1=(0,190,392,970),p2=(770,220,1240,960),p3=(1580,300,1945,810),p4=(0,1420,480,2050),p5=(1410,1290,1665,2020)).items():
    s=g4[y0:y1,x0:x1]; save(s,key(s,w),n,1.3 if n!='p5' else 1.3)
