# genera.py carpeta parte/total tomas velocidades [textos.json] : varias tomas de cada frase con la voz de los reels anteriores
# (Supertonic 3, voz 1). Las tomas se usan tal cual salen: sin cambiar tono ni velocidad despues.
# textos.json {clave:texto}: la clave son 2 cifras (frase) y una letra (variante). Con [como se le dicta, como se escribe] se guia la pronunciacion. La puntuacion manda en la entonacion:
# exclamaciones para que suene alegre; ni puntos suspensivos ni comas que frenen.
import sys,json,time,numpy as np,soundfile as sf,sherpa_onnx as s
out=sys.argv[1]; p,n=map(int,sys.argv[2].split('/')); K=int(sys.argv[3]); VEL=[float(x) for x in sys.argv[4].split(',')]; T={k:v if isinstance(v,str) else v[0] for k,v in json.load(open(sys.argv[5] if len(sys.argv)>5 else 'textos.json')).items()}
D='../m/tts/sherpa-onnx-supertonic-3-tts-int8-2026-05-11/'
t=s.OfflineTts(s.OfflineTtsConfig(model=s.OfflineTtsModelConfig(supertonic=s.OfflineTtsSupertonicModelConfig(duration_predictor=D+'duration_predictor.int8.onnx',text_encoder=D+'text_encoder.int8.onnx',vector_estimator=D+'vector_estimator.int8.onnx',vocoder=D+'vocoder.int8.onnx',tts_json=D+'tts.json',unicode_indexer=D+'unicode_indexer.bin',voice_style=D+'voice.bin'),num_threads=1)))
for i,(k,b) in enumerate([(k,b) for k in range(K) for b in T]):
    if i%n!=p: continue
    g=s.GenerationConfig(); g.sid=1; g.speed=VEL[k%len(VEL)]; g.num_steps=[16,24,32][k//len(VEL)%3]; g.silence_scale=.2; g.extra={'lang':'es'}
    a=t.generate(T[b],g); y=np.array(a.samples); e=np.where(np.abs(y)>.01)[0]; y=y[max(0,e[0]-900):e[-1]+3000]; sf.write(f'{out}/{b}_{k:02d}.wav',y,a.sample_rate)
