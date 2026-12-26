# Recorta el esqueleto humano del grabado de Waterhouse Hawkins (1863) -> as/hombre.png
import os,numpy as np,cv2
from PIL import Image
D=os.path.dirname(os.path.abspath(__file__))+'/'
g=np.asarray(Image.open(D+'img/w/huxley.jpg').convert('L'))[14:480,884:1080].astype(np.float32)/255
g=cv2.resize(g,None,fx=5,fy=5,interpolation=cv2.INTER_LANCZOS4); g=cv2.GaussianBlur(g,(0,0),1.6); a=np.clip((.80-g)/.36,0,1); a=a*a*(3-2*a)
Image.fromarray(np.dstack([np.full_like(a,59),np.full_like(a,13),np.full_like(a,27),a*255]).astype(np.uint8),'RGBA').save(D+'as/hombre.png')
