# contorno.py parte/total [frases 02,03] > med/t_1.json : tono de cada palabra que cierra frase (y de su vecina), en semitonos respecto a la toma.
# Una afirmacion debe terminar bajando; si sube, suena a pregunta. Lee las palabras medidas por fino.py (med/f_*.json)
import sys,json,glob,re,numpy as np,librosa,soundfile as sf
def cierre(x,W,hz):   # x a 16 kHz
    r=[]
    for i,w in enumerate(W):
        if not re.search(r'[.,!?:]$',w[0]) and i<len(W)-1: continue
        a=w[1]-.02; b=min((W[i+1][1] if i<len(W)-1 else 9e9),w[2]+.12); s=x[int(max(0,a-.05)*16000):int((b+.05)*16000)]
        p,_,_=librosa.pyin(s,fmin=90,fmax=520,sr=16000,frame_length=1024,hop_length=80); p=p[10:len(p)-10]; p=p[np.isfinite(p)]
        c=[round(float(12*np.log2(np.median(k)/hz)),1) for k in np.array_split(p,6)] if len(p)>=12 else []
        r.append([w[0],c])
    return r
if __name__=='__main__':
    p,n=map(int,sys.argv[1].split('/')); F=sys.argv[2].split(',') if len(sys.argv)>2 else None; A={}
    for f in sorted(glob.glob('med/f_*.json')):
        for l in open(f): q=json.loads(l); A[q['f']]=q
    K=[k for k in sorted(A) if F is None or k.split('/')[-1][:2] in F]
    for k in K[p::n]:
        y,sr=sf.read(k,dtype='float32'); print(json.dumps(dict(f=k,T=cierre(librosa.resample(y,orig_sr=sr,target_sr=16000),A[k]['W'],A[k]['hz'])),ensure_ascii=False),flush=True)
