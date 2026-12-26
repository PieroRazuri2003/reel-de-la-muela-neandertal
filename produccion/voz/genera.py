# genera.py carpeta parte/total tomas [velocidades] [bloques] : todo el guion, por bloques, con la voz de los reels anteriores
# (Supertonic 3, voz 1). Las tomas se usan tal cual salen: sin cambiar tono ni velocidad después.
# Toma elegida: bloques 0-3 con velocidades 1.17,1.2,1.23 (tomas s05, s08, s04, s06) y bloque 4 con 1.09,1.12,1.15 (toma s03).
import sys,time,numpy as np,soundfile as sf,sherpa_onnx as s
from texto import L
BL=[(0,3),(3,6),(6,9),(9,11),(11,14)]
out=sys.argv[1]; p,n=map(int,sys.argv[2].split('/')); K=int(sys.argv[3]); VEL=[float(x) for x in (sys.argv[4] if len(sys.argv)>4 else '1.17,1.2,1.23').split(',')]; bl=[int(x) for x in sys.argv[5].split(',')] if len(sys.argv)>5 else range(len(BL))
D='../m/tts/sherpa-onnx-supertonic-3-tts-int8-2026-05-11/'
t=s.OfflineTts(s.OfflineTtsConfig(model=s.OfflineTtsModelConfig(supertonic=s.OfflineTtsSupertonicModelConfig(duration_predictor=D+'duration_predictor.int8.onnx',text_encoder=D+'text_encoder.int8.onnx',vector_estimator=D+'vector_estimator.int8.onnx',vocoder=D+'vocoder.int8.onnx',tts_json=D+'tts.json',unicode_indexer=D+'unicode_indexer.bin',voice_style=D+'voice.bin'),num_threads=1)))
for i,(k,b) in enumerate([(k,b) for k in range(K) for b in bl]):
    if i%n!=p: continue
    T=time.time(); g=s.GenerationConfig(); g.sid=1; g.speed=VEL[k%len(VEL)]; g.num_steps=[16,24][k//3%2]; g.silence_scale=.2; g.extra={'lang':'es'}
    a=t.generate(' '.join(L[j][0] for j in range(*BL[b])),g); y=np.array(a.samples); e=np.where(np.abs(y)>.01)[0]; y=y[max(0,e[0]-900):e[-1]+3000]
    sf.write(f'{out}/b{b}_s{k:02d}.wav',y,a.sample_rate); print(f'b{b}_s{k:02d} {len(y)/a.sample_rate:.1f}s en {time.time()-T:.0f}s',flush=True)
