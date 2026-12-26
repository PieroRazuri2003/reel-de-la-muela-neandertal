import sherpa_onnx as s,soundfile as sf,numpy as np,sys
import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lines2 import L2 as L
D='m/tts/sherpa-onnx-supertonic-3-tts-int8-2026-05-11/'
t=s.OfflineTts(s.OfflineTtsConfig(model=s.OfflineTtsModelConfig(supertonic=s.OfflineTtsSupertonicModelConfig(duration_predictor=D+'duration_predictor.int8.onnx',text_encoder=D+'text_encoder.int8.onnx',vector_estimator=D+'vector_estimator.int8.onnx',vocoder=D+'vocoder.int8.onnx',tts_json=D+'tts.json',unicode_indexer=D+'unicode_indexer.bin',voice_style=D+'voice.bin'),num_threads=1)))
out,part,keys,K,off=sys.argv[1],int(sys.argv[2]),sys.argv[3],int(sys.argv[4]),int(sys.argv[5]); n=0
for key,(x,sp) in L.items():
    if keys!='all' and key not in keys.split(','): continue
    for k in range(off,off+K):
        n+=1
        if n%4!=part: continue
        g=s.GenerationConfig(); g.sid=1; g.speed=sp[k%len(sp)]; g.num_steps=[16,24,32][(k//len(sp))%3]; g.silence_scale=.2; g.extra={'lang':'es'}
        a=t.generate(x,g); y=np.array(a.samples); e=np.where(np.abs(y)>.01)[0]; y=y[max(0,e[0]-900):e[-1]+3000]
        sf.write(f'{out}/{key}_{k:02d}.wav',y,a.sample_rate)
