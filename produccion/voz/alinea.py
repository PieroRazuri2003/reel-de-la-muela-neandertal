# alinea.py toma.wav -> toma.json (inicio/fin de cada frase y palabra dentro de la toma) + informe
import sys,json,difflib,unicodedata,numpy as np,soundfile as sf,sherpa_onnx as s,librosa
from texto import L
D='../m/nemo/sherpa-onnx-nemo-fast-conformer-ctc-es-1424-int8'; R=s.OfflineRecognizer.from_nemo_ctc(model=D+'/model.int8.onnx',tokens=D+'/tokens.txt',num_threads=2)
def nz(w):
    w=unicodedata.normalize('NFD',w.lower()); return ''.join(c for c in w if c.isalnum())
SP={'59000':'cincuentaynuevemil','2026':'dosmilveintiseis','40000':'cuarentamil','64':'sesentaycuatro','chagyrskaya':'chaguirskaya'}
def rec(x):
    st=R.create_stream(); st.accept_waveform(16000,x); R.decode_stream(st); return st.result
ex=[s.SpeakerEmbeddingExtractor(s.SpeakerEmbeddingExtractorConfig(model=f'med/{m}',num_threads=2)) for m in ('wespeaker_en_voxceleb_resnet34_LM.onnx','wespeaker_en_voxceleb_CAM++_LM.onnx')]
def emb(e,x): st=e.create_stream(); st.accept_waveform(16000,x); st.input_finished(); v=np.array(e.compute(st)); return v/np.linalg.norm(v)
for f in sys.argv[1:]:
    y,sr=sf.read(f,dtype='float32'); y=y if y.ndim==1 else y.mean(1); x=librosa.resample(y,orig_sr=sr,target_sr=16000); dur=len(x)/16000
    r=rec(np.concatenate([np.zeros(4800,'float32'),x,np.zeros(4800,'float32')])); rc=[];rt=[]
    ts=list(r.timestamps)
    for k,(c,z) in enumerate(zip(r.tokens,ts)):
        c=nz(c); nx=ts[k+1] if k+1<len(ts) else z+.12
        for q,ch in enumerate(c): rc.append(ch); rt.append(z-.3+min(nx-z,.25)*q/len(c))
    W=[(i,w) for i,(_,a) in enumerate(L) for w in a.split()]; K=[];o=[]
    for n,(i,w) in enumerate(W):
        for ch in SP.get(nz(w),nz(w)): K.append(ch); o.append(n)
    mt={}
    for a,b,n in difflib.SequenceMatcher(None,K,rc,autojunk=False).get_matching_blocks():
        for z in range(n): mt[a+z]=rt[b+z]
    xs=sorted(mt); wt=[float(np.interp(o.index(n),xs,[mt[q] for q in xs])) for n in range(len(W))]
    h=160; e=np.array([np.sqrt((x[i:i+h]**2).mean()) for i in range(0,len(x)-h,h)]); q=e<np.percentile(e,95)*10**(-30/20)
    pz=[];a=None
    for i,v in enumerate(list(q)+[False]):
        if v and a is None: a=i
        if not v and a is not None:
            if i-a>=7: pz.append((a*.01,i*.01))
            a=None
    def micro(t):                        # sin pausa clara: corta en el punto mas callado cerca del cambio de frase
        i0=max(0,int((t-.25)*100)); k=i0+int(np.argmin(e[i0:int((t+.2)*100)])); return (k*.01-.01,k*.01+.02)
    S=[]
    for i in range(len(L)):
        n0=min(n for n,(j,_) in enumerate(W) if j==i); S.append(wt[n0])
    B=[];sal=[]
    for i,t in enumerate(S):
        if i==0: st=next((b for a,b in pz if a<.02),0.); 
        else:
            c=[p for p in pz if p[0]-.25<=t<=p[1]+.45]; p=max(c,key=lambda p:p[1]-p[0]) if c else None; p=p or micro(t); st=p[1]; B[-1]=[B[-1][0],p[0]]; sal.append(round(st-B[-1][1],2))
        B.append([st,dur])
    if pz and pz[-1][1]>dur-.05: B[-1][1]=pz[-1][0]
    dif=difflib.SequenceMatcher(None,K,rc,autojunk=False).ratio(); E=[];F=[]
    for a,b in B:
        z=x[int(a*16000):int(b*16000)]; E.append([emb(e_,z) for e_ in ex]); p,_,_=librosa.pyin(z,fmin=80,fmax=520,sr=16000,frame_length=1024,hop_length=320); F.append(float(np.nanmedian(p)))
    Lg=[i for i,(a,b) in enumerate(B) if b-a>1.2]; sim=[np.mean([E[a][k]@E[b][k] for a in Lg for b in Lg if a<b]) for k in (0,1)]; mn=[min(np.mean([E[a][k]@E[b][k] for b in Lg if b!=a]) for a in Lg) for k in (0,1)]
    inn=[round(b-a,2) for a,b in pz for i,(u,v) in enumerate(B) if a>u+.1 and b<v-.1 and b-a>.2]
    json.dump(dict(f=f,b=B,w=[[i,w,t] for (i,w),t in zip(W,wt)]),open(f[:-4]+'.json','w'),ensure_ascii=False)
    print(f"\n== {f} {dur:.1f}s | texto reconocido {dif*100:.1f}% | misma voz {sim[0]:.2f}/{sim[1]:.2f} (peor frase {mn[0]:.2f}/{mn[1]:.2f}) | tono {np.median(F):.0f} Hz ({min(F):.0f}-{max(F):.0f})\n pausas entre frases {sal}\n pausas dentro de frase {inn}\n  "+' | '.join(f'{nz(L[i][0]).__len__()/(b-a):.0f}' for i,(a,b) in enumerate(B))+' letras/s\n  '+r.text,flush=True)
