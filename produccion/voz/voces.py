# voces.py parte/total textos.json archivos... > med/v_1.json : errores de 2 reconocedores y rasgos de voz (2 modelos)
import sys,glob,re,json,difflib,unicodedata,os,numpy as np,soundfile as sf,librosa,sherpa_onnx as s
D='../m/nemo/sherpa-onnx-nemo-fast-conformer-ctc-es-1424-int8'; W='../m/whisper/sherpa-onnx-whisper-small/small-'
R=[s.OfflineRecognizer.from_nemo_ctc(model=D+'/model.int8.onnx',tokens=D+'/tokens.txt',num_threads=1),s.OfflineRecognizer.from_whisper(encoder=W+'encoder.int8.onnx',decoder=W+'decoder.int8.onnx',tokens=W+'tokens.txt',language='es',num_threads=1)]
ex=[s.SpeakerEmbeddingExtractor(s.SpeakerEmbeddingExtractorConfig(model=f'med/{m}',num_threads=1)) for m in ('wespeaker_en_voxceleb_resnet34_LM.onnx','wespeaker_en_voxceleb_CAM++_LM.onnx')]
def emb(e,x): st=e.create_stream(); st.accept_waveform(16000,x); st.input_finished(); v=np.array(e.compute(st)); return [round(float(z),5) for z in v/np.linalg.norm(v)]
def nz(t):
    t=unicodedata.normalize('NFD',t.lower()); t=''.join(c if c.isalnum() else ' ' for c in t if not unicodedata.combining(c)); t=re.sub(r'(\d) (\d)',r'\1\2',t)
    for a,b in (('59000','cincuenta y nueve mil'),('59','cincuenta y nueve'),('40000','cuarenta mil'),('40','cuarenta'),('2026','dos mil veintiseis'),('64','sesenta y cuatro')): t=t.replace(a,b)
    return ''.join(t.split()).replace('cincuentainueve','cincuentaynueve')
p,n=map(int,sys.argv[1].split('/')); T={k:v if isinstance(v,str) else v[1] for k,v in json.load(open(sys.argv[2])).items()}
for f in sorted(sum([glob.glob(a) for a in sys.argv[3:]],[]))[p::n]:
    y,sr=sf.read(f,dtype='float32'); x=librosa.resample(y,orig_sr=sr,target_sr=16000); ref=nz(T[os.path.basename(f).split('_')[0]]); er=[];oi=[]
    for r in R:
        st=r.create_stream(); st.accept_waveform(16000,np.pad(x,4800)); r.decode_stream(st); h=nz(st.result.text); er.append(sum(max(j-i,l-k) for t,i,j,k,l in difflib.SequenceMatcher(None,ref,h,autojunk=False).get_opcodes() if t!='equal')); oi.append(st.result.text)
    print(json.dumps(dict(f=f,er=er,oi=oi,E=[emb(e,x) for e in ex]),ensure_ascii=False),flush=True)
