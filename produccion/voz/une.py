# une.py salida bloque0.wav ... bloque4.wav : pega los bloques (misma voz, mismo nivel) en una sola toma
import sys,numpy as np,soundfile as sf
o=[]
for f in sys.argv[2:]:
    y,sr=sf.read(f); h=int(.01*sr); e=np.sqrt((y[:len(y)//h*h].reshape(-1,h)**2).mean(1)); q=np.where(e>e.max()*10**(-38/20))[0]; a=max(0,q[0]*h-int(.08*sr)); b=min(len(y),(q[-1]+1)*h+int(.12*sr)); y=y[a:b].copy(); n=int(.015*sr); y[:n]*=np.linspace(0,1,n); y[-n:]*=np.linspace(1,0,n)
    v=e[e>e.max()*.1]; y*=.1/np.sqrt((v**2).mean()); o+=[y,np.zeros(int(.12*sr))]; print(f,f'{len(y)/sr:.2f}s')
y=np.concatenate(o); sf.write(sys.argv[1],y,sr,subtype='PCM_24'); print('total %.1f s'%(len(y)/sr))
