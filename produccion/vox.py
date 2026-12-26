import soundfile as sf,numpy as np,json,difflib,unicodedata,sherpa_onnx as s
from scipy.signal import resample_poly,resample
from fractions import Fraction
SR=44100
# (archivo, factor tono/velocidad, ganancia dB, silencio previo s, texto en pantalla)
P=[('tk/a_01',1,0,.04,'Esta muela la taladraron hace 59.000 años...'),
('tk/a2_00',1,1.0,.50,'¡con una piedra!'),
('tk/b_05',1.02,0,.16,'Y no fue un humano como tú. Fue un neandertal.'),
('tk3/c_06',.915,-.3,.16,'Tenía una caries tan profunda que llegaba al nervio.'),
('tk3/d_01',.915,-.3,.14,'Imagina ese dolor, día y noche, en una cueva de Siberia.'),
('tk/e3_05',1,0,.18,'Entonces él, o alguien de su grupo, tomó una punta de piedra y la giró dentro del diente... hasta abrir la pulpa.'),
('tk2/f_01',1.03,1.2,.26,'¡Y funcionó!'),
('tk/g_02',1.02,.4,.36,'El desgaste muestra que siguió masticando con esa muela después.'),
('tk/h_01',1,0,.18,'Es la muela Chagyrskaya 64.'),
('tk/i_02',1,0,.12,'En 2026 un estudio la propuso como el tratamiento dental más antiguo conocido:'),
('tk/j_04',1,0,.10,'más de 40.000 años antes que el récord anterior, en Italia.'),
('tk/k_05',1,0,.20,'Ojo: algunos expertos creen que no fue un taladro, sino un palillo usado por años.'),
('tk2/lm_03',1,0,.24,'Tú, ¿qué crees? ¿Dentista neandertal o palillo?'),
('tk/n_02',1,0,.14,'Te leo en comentarios.')]
d='m/nemo/sherpa-onnx-nemo-fast-conformer-ctc-es-1424-int8'; R=s.OfflineRecognizer.from_nemo_ctc(model=d+'/model.int8.onnx',tokens=d+'/tokens.txt',num_threads=4)
SP={'59.000':'cincuenta y nueve mil','2026':'dos mil veintiseis','40.000':'cuarenta mil','64':'sesenta y cuatro','chagyrskaya':'chaguirskaya'}
def nz(w): 
    w=unicodedata.normalize('NFD',w.lower()); w=''.join(c for c in w if not unicodedata.combining(c)); w=w.strip('.,:;¿?¡!…'); return SP.get(w,w)
def edges(y):
    h=int(.005*SR); e=np.array([np.sqrt((y[i:i+h]**2).mean()) for i in range(0,len(y)-h,h)]); th=e.max()*10**(-36/20); q=np.where(e>th)[0]; return max(0,q[0]*h-int(.012*SR)),min(len(y),(q[-1]+1)*h+int(.035*SR))
out=[];J=[];t=0
for f,r,g,gap,tx in P:
    y,sr=sf.read(f+'.wav'); assert sr==SR
    if r!=1: fr=Fraction(r).limit_denominator(200); y=resample_poly(y,fr.denominator,fr.numerator)
    a,b=edges(y); y=y[a:b].copy(); n=int(.006*SR); y[:n]*=np.linspace(0,1,n); m=int(.03*SR); y[-m:]*=np.linspace(1,0,m)
    h=int(.02*SR); e=np.array([np.sqrt((y[i:i+h]**2).mean()) for i in range(0,len(y)-h,h)]); rms=np.sqrt((e[e>e.max()*.12]**2).mean()); y*=.11/rms*10**(g/20)
    out.append(np.zeros(int(gap*SR))); t+=int(gap*SR); A=t/SR
    st=R.create_stream(); pad=np.concatenate([np.zeros(int(.3*SR)),y,np.zeros(int(.3*SR))]); st.accept_waveform(16000,resample_poly(pad,160,441).astype('float32')); R.decode_stream(st)
    rc=[];rt=[]
    tk=st.result.tokens; ts=list(st.result.timestamps)
    for k,(c,z) in enumerate(zip(tk,ts)):
        c=nz(c.replace('▁','')) ; nx=ts[k+1] if k+1<len(ts) else z+.12
        for q,ch in enumerate(c): rc.append(ch); rt.append(z-.3+min(nx-z,.25)*q/max(1,len(c)))
    W=tx.split(); K=[];o=[]
    for i,w in enumerate(W):
        for ch in nz(w).replace(' ',''): K.append(ch); o.append(i)
    sm=difflib.SequenceMatcher(None,K,rc,autojunk=False); mt={}
    for x,yy,n_ in sm.get_matching_blocks():
        for z in range(n_): mt[x+z]=rt[yy+z]
    L=len(y)/SR; xs=sorted(mt); xp=[-0.01]+xs+[len(K)]; fp=[0.03]+[mt[x] for x in xs]+[L]
    w=[]
    for i in range(len(W)):
        k0=o.index(i); v=float(np.interp(k0,xp,fp)); w.append([W[i],round(A+max(0,v-.05),3)])
    for i in range(1,len(w)): w[i][1]=max(w[i][1],w[i-1][1]+.06)
    w[0][1]=round(A,3)
    out.append(y); t+=len(y); J.append(dict(a=round(A,3),b=round(t/SR,3),w=w)); print(f"{f:10s} {A:6.2f}-{t/SR:6.2f} {len(nz(tx))} | "+' '.join(f'{a}@{b:.2f}' for a,b in w))
v=np.concatenate(out); sf.write('vox.wav',v,SR); json.dump(J,open('vox.json','w'),ensure_ascii=False); print('fin voz',len(v)/SR)
