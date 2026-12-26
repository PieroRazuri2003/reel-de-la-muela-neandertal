import sys,glob,re,difflib,unicodedata,numpy as np,soundfile as sf,librosa,sherpa_onnx as s
from texto import L
BL=[(0,3),(3,6),(6,9),(9,11),(11,14)]
D='../m/nemo/sherpa-onnx-nemo-fast-conformer-ctc-es-1424-int8'; R=[s.OfflineRecognizer.from_nemo_ctc(model=D+'/model.int8.onnx',tokens=D+'/tokens.txt',num_threads=1)]
W='../m/whisper/sherpa-onnx-whisper-small/small-'; R.append(s.OfflineRecognizer.from_whisper(encoder=W+'encoder.int8.onnx',decoder=W+'decoder.int8.onnx',tokens=W+'tokens.txt',language='es',num_threads=1))
ex=[s.SpeakerEmbeddingExtractor(s.SpeakerEmbeddingExtractorConfig(model=f'med/{m}',num_threads=1)) for m in ('wespeaker_en_voxceleb_resnet34_LM.onnx','wespeaker_en_voxceleb_CAM++_LM.onnx')]
def emb(e,x): st=e.create_stream(); st.accept_waveform(16000,x); st.input_finished(); v=np.array(e.compute(st)); return v/np.linalg.norm(v)
def nz(t):
    t=unicodedata.normalize('NFD',t.lower()); t=''.join(c if c.isalnum() else ' ' for c in t if not unicodedata.combining(c))
    for a,b in (('59 000','cincuenta y nueve mil'),('59000','cincuenta y nueve mil'),('40 000','cuarenta mil'),('40000','cuarenta mil'),('2026','dos mil veintiseis'),('64','sesenta y cuatro')): t=t.replace(a,b)
    return t.split()
Q=[]
for f in sorted(sum([glob.glob(a) for a in sys.argv[1:]],[])):
    b=int(re.search(r'b(\d)',f)[1]); y,sr=sf.read(f,dtype='float32'); x=librosa.resample(y,orig_sr=sr,target_sr=16000); ref=nz(' '.join(L[k][0] for k in range(*BL[b]))); er=[]
    for r in R:
        st=r.create_stream(); st.accept_waveform(16000,np.pad(x,4800)); r.decode_stream(st); h=nz(st.result.text); sm=difflib.SequenceMatcher(None,ref,h,autojunk=False); er.append([(' '.join(ref[i:j]),' '.join(h[k:l])) for t,i,j,k,l in sm.get_opcodes() if t!='equal'])
    iv=librosa.effects.split(x,top_db=34,frame_length=800,hop_length=160); g=[round(float(iv[i+1][0]-iv[i][1])/16000,2) for i in range(len(iv)-1) if iv[i+1][0]-iv[i][1]>2000]; act=sum(j-i for i,j in iv)/16000
    p,_,_=librosa.pyin(x,fmin=80,fmax=520,sr=16000,frame_length=1024,hop_length=320); q=p[~np.isnan(p)]; z=12*np.log2(q/np.median(q))
    Q.append((f,b,[emb(e,x) for e in ex],np.median(q),np.percentile(z,95)-np.percentile(z,5),len(x)/16000,sum(len(w) for w in ref)/act,g,er))
for f,b,E,m,v,d,r,g,er in Q:
    c=[np.mean([E[k]@O[2][k] for O in Q if O[1]!=b]) if len({o[1] for o in Q})>1 else 1 for k in (0,1)]
    print(f"{f} {d:.1f}s tono {m:.0f} Hz var {v:.0f}st {r:.1f} l/s voz {c[0]:.2f}/{c[1]:.2f} pausas {g}\n    oido1 {er[0]}\n    oido2 {er[1]}")
