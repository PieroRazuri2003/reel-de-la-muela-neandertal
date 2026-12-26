# fino.py parte/total textos.json archivos... : por palabra -> claridad (0-1), letras/s, huecos; por frase -> tono, melodia
# textos.json {clave:texto}; la clave es el nombre del archivo antes de "_"
import sys,glob,re,json,unicodedata,numpy as np,soundfile as sf,librosa,torch,torchaudio.functional as F,os
from transformers import Wav2Vec2ForCTC
torch.set_num_threads(1); M=Wav2Vec2ForCTC.from_pretrained('med/w2v').eval(); VO=json.load(open('med/w2v/vocab.json')); BL=M.config.pad_token_id; SP=VO['|']
def mide(x,txt):  # x a 16 kHz
    w=[re.sub(r"[^a-záéíóúüñ]","",q.lower()) for q in txt.split()]; o=[q for q in txt.split()]; z=[(o[i],q) for i,q in enumerate(w) if q]
    ids=[];own=[]
    for i,(_,q) in enumerate(z):
        if i: ids.append(SP); own.append(-1)
        for c in q: ids.append(VO.get(c,VO.get(unicodedata.normalize('NFD',c)[0]))); own.append(i)
    n=(x-x.mean())/(x.std()+1e-7)
    with torch.no_grad(): P=torch.log_softmax(M(torch.tensor(n)[None]).logits[0],-1)
    a,s=F.forced_align(P[None],torch.tensor([ids]),blank=BL); sp=F.merge_tokens(a[0],s[0].exp(),blank=BL); r=len(x)/16000/P.shape[0]
    W=[[q,None,None,[]] for q,_ in z]
    for t,i in zip(sp,own):
        if i<0: continue
        W[i][1]=t.start*r if W[i][1] is None else W[i][1]; W[i][2]=t.end*r; W[i][3].append(float(t.score))
    return [(q,round(a,2),round(b,2),round(float(np.mean(c)),2),round(float(np.min(c)),2)) for q,a,b,c in W]
def tono(x):
    q,_,_=librosa.pyin(x,fmin=90,fmax=520,sr=16000,frame_length=1024,hop_length=160); return q
def informe(x,txt):
    W=mide(x,txt); e=librosa.feature.rms(y=x,frame_length=400,hop_length=80)[0]; e=20*np.log10(e/e.max()+1e-6); low=e<-30; H=[];k=0
    a0,b0=W[0][1],W[-1][2]
    while k<len(low):
        if low[k]:
            m=k
            while m<len(low) and low[m]: m+=1
            if m-k>=20 and k/200>a0 and m/200<b0+.02: H.append((round(k/200,2),round((m-k)/200,2)))
            k=m
        else: k+=1
    q=tono(x); v=q[~np.isnan(q)]; st=12*np.log2(v/np.median(v))
    # velocidad local: ventanas de 3 palabras
    vel=[sum(len(re.sub(r'\W','',c[0])) for c in W[i:i+3])/max(.05,W[i+2][2]-W[i][1]) for i in range(len(W)-2)] or [0]
    # tramo mas plano: menor recorrido de tono en ventanas de 0.8 s
    pl=[]
    for i in range(0,max(1,len(q)-80),10):
        c=q[i:i+80]; c=c[~np.isnan(c)]
        if len(c)>35: pl.append(float(12*np.log2(np.percentile(c,90)/np.percentile(c,10))))
    return dict(cl=round(float(np.mean([c[3] for c in W])),3),peor=sorted((c[4],c[0]) for c in W)[:3],pc=min((c[3],c[0]) for c in W),H=H,hz=round(float(np.median(v))),rng=round(float(np.percentile(st,95)-np.percentile(st,5)),1),plano=round(min(pl),1) if pl else 0,vmin=round(min(vel),1),vmed=round(sum(len(re.sub(r'\W','',c[0])) for c in W)/(b0-a0),1),d=round(b0-a0,2),W=W)
if __name__=='__main__':
    p,n=map(int,sys.argv[1].split('/')); T={k:v if isinstance(v,str) else v[1] for k,v in json.load(open(sys.argv[2])).items()}
    for f in sorted(sum([glob.glob(a) for a in sys.argv[3:]],[]))[p::n]:
        y,sr=sf.read(f,dtype='float32'); x=librosa.resample(y,orig_sr=sr,target_sr=16000); print(json.dumps(dict(f=f,**informe(x,T[os.path.basename(f).split('_')[0]])),ensure_ascii=False),flush=True)
