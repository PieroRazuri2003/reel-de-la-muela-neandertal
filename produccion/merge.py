import cv2,numpy as np
from PIL import Image,ImageFilter
import os; D=os.path.dirname(os.path.abspath(__file__))+'/'
rd=lambda f:cv2.cvtColor(np.asarray(Image.open(D+f).convert('RGB')),cv2.COLOR_RGB2BGR)
def reg(src,dst,ms=None,md=None):
    s=cv2.SIFT_create(6000); k1,d1=s.detectAndCompute(cv2.cvtColor(src,cv2.COLOR_BGR2GRAY),ms); k2,d2=s.detectAndCompute(cv2.cvtColor(dst,cv2.COLOR_BGR2GRAY),md)
    m=[a for a,b in cv2.BFMatcher().knnMatch(d1,d2,k=2) if a.distance<.72*b.distance]; H,i=cv2.findHomography(np.float32([k1[x.queryIdx].pt for x in m]),np.float32([k2[x.trainIdx].pt for x in m]),cv2.RANSAC,2.); print('coinc',len(m),'inl',int(i.sum())); return H
def match(w,ref,ok):
    o=w.astype(np.float32)
    for c in range(3): a=w[...,c][ok].astype(np.float32); b=ref[...,c][ok].astype(np.float32); o[...,c]=(o[...,c]-a.mean())*b.std()/a.std()+b.mean()
    return np.clip(o,0,255)
# --- corona: base Fig.14 (mas grande, con numeros) + relleno Fig.2 (limpia ahi)
g14=rd('figpdf/p-015.jpg')[20:680,310:980]; g2=rd('figpdf/p-003.jpg')[140:560,55:510]
H=reg(g2,g14)
MB=np.zeros(g2.shape[:2],np.uint8); q=np.array([[232,455],[358,340],[397,375],[271,488]])-[55,140]; cv2.polylines(MB,[q.astype(np.int32)],True,255,8); cv2.line(MB,(352-55,415-140),(424-55,478-140),255,9); g2=cv2.inpaint(g2,MB,3,cv2.INPAINT_NS)
w=cv2.warpPerspective(g2,H,(g14.shape[1],g14.shape[0]),flags=cv2.INTER_CUBIC,borderValue=(230,230,230))
nz=(g14.min(2)<235); ok=cv2.erode(nz.astype(np.uint8),np.ones((25,25)))>0; d=np.abs(w.astype(int)-g14).max(2); w2=match(w,g14,ok&(d<60)).astype(np.float32)
# mascara de etiquetas: cuadros blancos con borde negro
m0=cv2.morphologyEx(nz.astype(np.uint8),cv2.MORPH_OPEN,np.ones((3,3),np.uint8)); n,lab,st,_=cv2.connectedComponentsWithStats(m0); q=1+np.argmax(st[1:,4]); X0,Y0=st[q,0]+2,st[q,1]+2
M=np.zeros(nz.shape,np.float32); cnt=0
for x,y,r in((762,147,27),(395,241,27),(603,379,34),(689,388,27),(478,431,34),(636,467,34),(203,487,27),(438,511,34),(805,506,27),(556,535,34),(633,613,27),(227,697,27),(675,800,27),(430,851,27)):
    x=int(x*.592+X0); y=int(y*.592+Y0); rx=int(r*.592)+6; ry=22; M[y-ry:y+ry,x-rx:x+rx]=1; cnt+=1
print('etiquetas',cnt); M=cv2.GaussianBlur(M,(0,0),1.6)[...,None]
o=g14*(1-M)+w2*M
m=(nz).astype(np.uint8); n,lab,st,_=cv2.connectedComponentsWithStats(cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((3,3),np.uint8))); m=(lab==1+np.argmax(st[1:,4])).astype(np.uint8); c,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); f=np.zeros_like(m); cv2.drawContours(f,c,-1,1,-1); f=cv2.erode(f,np.ones((3,3),np.uint8),iterations=2); al=cv2.GaussianBlur(f.astype(np.float32),(0,0),1.1)
im=Image.fromarray(np.dstack([cv2.cvtColor(np.clip(o,0,255).astype(np.uint8),cv2.COLOR_BGR2RGB),(al*255).astype(np.uint8)]),'RGBA'); im=im.crop(im.getchannel('A').point(lambda v:255 if v>20 else 0).getbbox()); im=im.resize((im.width*2,im.height*2),Image.LANCZOS); a=im.getchannel('A'); im=im.convert('RGB').filter(ImageFilter.UnsharpMask(2.6,70,2)); im.putalpha(a); im.save(D+'as/corona.png'); print('corona',im.size)
# --- macro 40x: base Fig.11 (1350 px, circulos) + Fig.2a donde pasan los circulos
g11=rd('figpdf/p-012.jpg'); a2=rd('figpdf/p-003.jpg')[690:1440,4:1074]; H=reg(a2,g11); h,wd=g11.shape[:2]; w=cv2.warpPerspective(a2,H,(wd,h),flags=cv2.INTER_CUBIC); v=cv2.warpPerspective(np.ones(a2.shape[:2],np.uint8),H,(wd,h)); v=cv2.erode(v,np.ones((7,7)))
ok=v>0; w2=match(w,g11,ok); df=(g11.astype(np.float32)-cv2.GaussianBlur(w2.astype(np.float32),(0,0),1)).min(2); 
G=cv2.cvtColor(g11,cv2.COLOR_BGR2GRAY); circ=[]
from itertools import product
# ajustar circulos: maximizar diferencia media a lo largo del arco
def score(cx,cy,rx,ry):
    t=np.linspace(0,2*np.pi,600); x=np.round(cx+rx*np.cos(t)).astype(int); y=np.round(cy+ry*np.sin(t)).astype(int); q=(x>=0)&(x<wd)&(y>=0)&(y<h); return np.clip(df[y[q],x[q]],-10,40).mean()
from scipy.optimize import differential_evolution
for c in((280,270,220,268),(548,188.5,108.5,108.5),(626.5,420,143.5,154)): circ.append([0,*(np.array(c)/.689)])
M=np.zeros((h,wd),np.uint8)
for s,cx,cy,rx,ry in circ: cv2.ellipse(M,(round(cx),round(cy)),(round(rx),round(ry)),0,0,360,255,30,cv2.LINE_AA)
M=np.where(ok,M,0); M=cv2.GaussianBlur(M.astype(np.float32)/255,(0,0),1)[...,None]; o=g11*(1-M)+w2*M
# quitar el rotulo 40x (esquina) recortando al usar
Image.fromarray(cv2.cvtColor(np.clip(o,0,255).astype(np.uint8),cv2.COLOR_BGR2RGB)).save(D+'as/macro.png')
import json; json.dump([[float(z) for z in c[1:]] for c in circ],open(D+'as/circ.json','w'))
S=Image.new('RGB',(2000,1010),(110,30,50)); i=Image.open(D+'as/corona.png'); i=i.resize((int(i.width*1000/i.height),1000)); S.paste(i,(0,0),i); q=Image.open(D+'as/macro.png'); S.paste(q.resize((930,int(q.height*930/q.width))),(1065,0)); S.save(D+'c6.jpg',quality=90)
