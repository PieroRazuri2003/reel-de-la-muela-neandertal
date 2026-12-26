import cv2,numpy as np,onnxruntime as ort
from PIL import Image,ImageFilter
import os; D=os.path.dirname(os.path.abspath(__file__))+'/'
op=lambda f:Image.open(D+f).convert('RGB')
def out(i,n,w=None,q=92,sh=50):
    if w: i=i.resize((w,round(i.height*w/i.width)),Image.LANCZOS); i=i.filter(ImageFilter.UnsharpMask(1.6,sh,2))
    i.save(D+'as/'+n+'.jpg',quality=q); print(n,i.size)
# macro -> 2x
out(op('as/macro.png').crop((0,0,1350,953)),'macro',2700)
f1=op('figpdf/p-002.jpg'); out(f1.crop((2,1386,982,1908)).crop((0,0,925,522)),'cueva',1850); out(f1.crop((992,1390,1740,1905)),'insitu',1870)
e=op('fig/pone.0347662.s001.jpg'); out(e.crop((250,150,2801,2502)),'exp',2100)
g13=op('figpdf/p-014.jpg'); print(g13.size); out(g13.crop((4,4,880,600)),'pulido',1700)
g8=op('figpdf/p-009.jpg'); print(g8.size); out(g8.crop((4,4,900,590)),'surco',1700)
g17=op('figpdf/p-018.jpg'); out(g17.crop((4,4,905,590)),'estrias',1700)
ct=op('figpdf/p-008.png'); a=np.asarray(ct).copy(); print(a.shape); h,w=a.shape[:2]; a[int(h*.17):int(h*.262),int(w*.02):int(w*.165)]=0; Image.fromarray(a).save(D+'t_ct.jpg'); out(Image.fromarray(a),'ct',1500,sh=30)
p=op('img/page1-01.png'); out(p.crop((60,60,2160,1200)),'paper',1900,95,20); out(p,'paperfull',1500,93,20)
# neandertal: recorte de silueta
S=ort.InferenceSession(D+'seg/isnet.onnx',providers=['CPUExecutionProvider']); im=op('img/mrn_ok.jpg'); x=np.asarray(im.resize((1024,1024),Image.BILINEAR),np.float32)/255; x=(x-.5)/1.0; r=S.run(None,{S.get_inputs()[0].name:x.transpose(2,0,1)[None].astype(np.float32)})[0][0,0]; r=(r-r.min())/(r.max()-r.min()); al=Image.fromarray((r*255).astype(np.uint8)).resize(im.size,Image.LANCZOS); al=al.point(lambda v:max(0,min(255,int((v-25)*1.25))))
c=im.copy(); c.putalpha(al); c.save(D+'as/nea.png'); out(im,'neafull',1400); t=Image.new('RGB',im.size,(240,175,166)); t.paste(c,(0,0),c); t.resize((585,880)).save(D+'t_n.jpg')
