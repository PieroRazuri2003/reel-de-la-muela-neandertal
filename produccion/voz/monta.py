# monta.py salida med/elegidas.json [PAUSA_MAX] : une las tomas elegidas (sin tocar tono ni velocidad) -> salida.wav + salida.json (frases y palabras)
import sys,json,glob,re,unicodedata,numpy as np,soundfile as sf
from texto import L
from escoge import A
o=sys.argv[1]; F=json.load(open(sys.argv[2])); PM=float(sys.argv[3]) if len(sys.argv)>3 else .24
nz=lambda w:''.join(c for c in unicodedata.normalize('NFD',w.lower()) if c.isalnum())
NUM={'59000':('cincuentaynuevemil','cincuentainuevemil'),'2026':('dosmilveintiseis',),'40000':('cuarentamil',),'64':('sesentaycuatro',),'chagyrskaya':('chaguirskaya',)}
P=[]   # (frase, audio, [(palabra vista, t)], fin)
fr=0
for f in F:
    y,sr=sf.read(f); q=A[f]; W=[list(w[:3]) for w in q['W']]; h=int(.005*sr); e=np.sqrt((y[:len(y)//h*h].reshape(-1,h)**2).mean(1)); e=20*np.log10(e/e.max()+1e-9)
    y=y/np.sqrt(np.mean(y[np.abs(y)>.02*np.abs(y).max()]**2))*.1
    # recorta pausas internas mas largas que PM
    k=0; cortes=[]
    while k<len(e):
        if e[k]<-34:
            m=k
            while m<len(e) and e[m]<-34: m+=1
            if (m-k)*.005>PM and k*.005>W[0][1] and m*.005<W[-1][2]: cortes.append((k*.005,(m-k)*.005))
            k=m
        else: k+=1
    j=0
    while j<len(W):
        ref=[]; vis=L[fr][1].split()
        for v in vis:
            n=nz(v); t=W[j][1]; ops=NUM.get(n,(n,)); s=''
            while s not in ops:
                s+=nz(W[j][0]); j+=1
                assert len(s)<=max(map(len,ops)),(f,v,s)
            ref.append([v,t])
        P.append([fr,f,ref,W[j-1][2]]); fr+=1
    n0=len([p for p in P if p[1]==f]); 
    for p in P[-n0:]: p+= [y,sr,e,cortes]
assert fr==len(L),fr
out=[];B=[];WW=[];pos=.3; out=[np.zeros(int(.3*sr))]
for i,(k,f,ref,fin,y,sr,e,cortes) in enumerate(P):
    a=ref[0][1]; b=fin; q=int(a/.005); lim=max(0,q-24)          # ajusta principio y final a la energia real
    while q>lim and e[q-1]>-36: q-=1
    a=q*.005; q=min(len(e)-1,int(b/.005)); lim=min(len(e)-1,q+40)
    while q<lim and e[q]>-36: q+=1
    b=q*.005; pre=min(.06,a); s0=a-pre; s1=min(len(y)/sr,b+.12)
    sig=P[i+1] if i+1<len(P) and P[i+1][1]==f else None; ant=P[i-1] if i and P[i-1][1]==f else None
    if sig: s1=min(s1,(b+sig[2][0][1])/2)
    if ant: s0=max(s0,(ant[3]+ref[0][1])/2); pre=a-s0
    x=y[int(s0*sr):int(s1*sr)].copy(); ts=[t-s0 for _,t in ref]; fb=b-s0
    for c,d in sorted(cortes,reverse=True):
        if s0<c and c+d<b:
            z=d-PM; u=c-s0+PM/2; i0,i1=int(u*sr),int((u+z)*sr); m=int(.008*sr); r=np.linspace(0,1,m); g=x[i0-m:i0]*(1-r)+x[i1-m:i1]*r; x=np.concatenate([x[:i0-m],g,x[i1:]]); ts=[t-z if t>u else t for t in ts]; fb-=z
    m=int(.006*sr); x[:m]*=np.linspace(0,1,m); x[-m:]*=np.linspace(1,0,m)
    B.append([round(pos+pre,3),round(pos+fb,3)]); WW+=[[k,v,round(max(pos+pre,pos+t),3)] for (v,_),t in zip(ref,ts)]; out.append(x); pos+=len(x)/sr; g=np.zeros(int(.30*sr)); out.append(g); pos+=len(g)/sr
z=np.concatenate(out); z=z/np.abs(z).max()*.9; sf.write(o+'.wav',z,sr); json.dump(dict(f='voz/toma.wav',b=B,w=WW),open(o+'.json','w'),ensure_ascii=False)
print('frases',len(B),'voz %.1f s'%sum(b-a for a,b in B),[round(b-a,2) for a,b in B])
