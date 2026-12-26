# conmusica.py FRASE [N] [toma,toma] : pone las N mejores tomas de una frase (2 cifras de textos.json) en su sitio, con la musica y los efectos,
# y escribe lo que entienden dos reconocedores. Necesita ../st_mus.wav, ../st_fx.wav, ../st_voz.wav (mix.py st) y ../vox.json
import sys,json,numpy as np,soundfile as sf,librosa,sherpa_onnx as s
from escoge import Q
D='../m/nemo/sherpa-onnx-nemo-fast-conformer-ctc-es-1424-int8'; W='../m/whisper/sherpa-onnx-whisper-small/small-'
R=[s.OfflineRecognizer.from_nemo_ctc(model=D+'/model.int8.onnx',tokens=D+'/tokens.txt',num_threads=2),s.OfflineRecognizer.from_whisper(encoder=W+'encoder.int8.onnx',decoder=W+'decoder.int8.onnx',tokens=W+'tokens.txt',language='es',num_threads=2)]
def oye(x,sr):
    x=librosa.resample((x/np.abs(x).max()*.8).astype('float32'),orig_sr=sr,target_sr=16000); o=[]
    for r in R: st=r.create_stream(); st.accept_waveform(16000,np.pad(x,4800)); r.decode_stream(st); o.append(st.result.text)
    return o
F=sys.argv[1]; SOLO=sys.argv[3].split(',') if len(sys.argv)>3 else None; N=int(sys.argv[2]) if len(sys.argv)>2 else 8; q0=json.load(open('../vox.json'))[int(F)]
v,m,f=[sf.read(f'../st_{n}.wav')[0].mean(1) for n in ('voz','mus','fx')]; sr=48000; m=m+f; a=int(q0['a']*sr); ref=np.sqrt((v[a:int(q0['b']*sr)]**2).mean())
for q in sorted([q for q in Q if q['s']==F and (SOLO is None or q['f'][:-4] in SOLO)],key=lambda q:-q['base'])[:N]:
    y,r=sf.read(q['f'],dtype='float32'); y=librosa.resample(y,orig_sr=r,target_sr=sr); y=y/np.sqrt((y**2).mean())*ref; o=[]
    for d in (0,.08):
        b=max(a+int(d*sr),9600); z=m[b-9600:b-9600+len(y)+16800]; z=np.pad(z,(0,len(y)+16800-len(z))).copy(); z[9600:9600+len(y)]+=y; o+=oye(z,sr)
    print(q['f'],'%.1f'%q['base'],'%d Hz'%q['hz'],'%.2f s'%q['d'],'|',' / '.join(o),flush=True)
