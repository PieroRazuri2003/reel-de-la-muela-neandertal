# Monta la voz a partir de UNA sola toma continua (voz/toma.wav + voz/toma.json) -> vox.wav, vox.json
# No cambia tono ni velocidad por frase: solo ajusta los silencios entre frases.
import json,sys,os,numpy as np,soundfile as sf
D=os.path.dirname(os.path.abspath(__file__))+'/'; TOMA=sys.argv[1] if len(sys.argv)>1 else D+'voz/toma'; OUT=sys.argv[2] if len(sys.argv)>2 else D
J=json.load(open(TOMA+'.json')); y,sr=sf.read(TOMA+'.wav'); B=J['b']; W=J['w']; N=len(B)
B0,BT,FIN=.3515,.53569,44.42             # pulso de la musica y golpe final
GMIN,GMAX=.17,.42                        # silencio minimo y maximo entre frases
PREF={1:.14,2:.34,3:.28,4:.26,5:.28,6:.26,7:.24,8:.20,9:.21,10:.19,11:.23,12:.23,13:.35}  # «¡con una piedra!» entra casi de corrido; respiros cortos en el resto
g=[None]+[float(np.clip(PREF.get(i,B[i][0]-B[i-1][1]),min(GMIN,PREF.get(i,1)),.5)) if i in PREF else float(np.clip(B[i][0]-B[i-1][1],GMIN,GMAX)) for i in range(1,N)]
dur=[b-a for a,b in B]; t=.04; A=[t]
def largo(g): return .04+sum(dur)+sum(g[1:])
sobra=largo(g)-(FIN-.03)
if sobra>0:                              # si no cabe, acorta los silencios por igual (nunca por debajo del minimo)
    lib=[(i,g[i]-GMIN) for i in range(1,N) if i not in PREF]; k=min(1,sobra/max(1e-6,sum(x for _,x in lib)))
    for i,x in lib: g[i]-=x*k
for i in range(1,N): A.append(A[-1]+dur[i-1]+g[i])
def pulso(x): return B0+round((x-B0)/BT)*BT
def mueve(i,d,alc):                      # reparte un ajuste d entre los silencios anteriores a la frase i
    c=[j for j in range(max(2,i-alc),i+1)]
    for j in c: g[j]=max(GMIN,g[j]+d/len(c))
for i,o in ((6,.21),(11,.19)):           # «¡Y funciono!» cae con el cambio de musica; «Ojo» solo si el ajuste es pequeno
    x=[.04]; [x.append(x[-1]+dur[k-1]+g[k]) for k in range(1,N)]; d=pulso(x[i]+o)-o-x[i]; mueve(i,d if i==6 or abs(d)<.12 else 0,3)
A=[.04]; [A.append(A[-1]+dur[k-1]+g[k]) for k in range(1,N)]
out=np.zeros(int((A[-1]+dur[-1]+.6)*sr)); f=int(.012*sr); V=[]
for i in range(N):
    a,b=B[i]; pre=min(.10,(a-(B[i-1][1] if i else 0))/2,g[i]/2 if i else .04); pos=min(.16,((B[i+1][0] if i<N-1 else len(y)/sr)-b)/2,g[i+1]/2 if i<N-1 else .3)
    if i==0 and g[1]>.3: pos=min(pos,.02)
    if i==1 and g[1]>.3: pre=min(pre,.01)
    s=y[max(0,int((a-pre)*sr)):int((b+pos)*sr)].copy(); n=min(f,len(s)//4); s[:n]*=np.linspace(0,1,n); s[-n:]*=np.linspace(1,0,n); k=max(0,int((A[i]-pre)*sr)); s=s[:len(out)-k]; out[k:k+len(s)]+=s
    w=[[p,round(max(A[i],A[i]+z-a),3)] for q,p,z in W if q==i]
    for j in range(1,len(w)): w[j][1]=round(max(w[j][1],w[j-1][1]+.05),3)
    w[0][1]=round(A[i],3); V.append(dict(a=round(A[i],3),b=round(A[i]+dur[i],3),w=w))
out=out/np.abs(out).max()*.89; sf.write(OUT+'vox.wav',out,sr); json.dump(V,open(OUT+'vox.json','w'),ensure_ascii=False)
print('silencios',[round(x,2) for x in g[1:]],'| termina en %.2f s'%V[-1]['b'])
