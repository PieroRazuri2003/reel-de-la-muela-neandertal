import json,re,subprocess,numpy as np,soundfile as sf,librosa
from scipy.signal import butter,sosfiltfilt,sosfilt,resample_poly
from tiempos import V,END,LAST,END0,QUITA,B0,BT,tm,pulso
sr=48000; N=int(END*sr); rng=np.random.default_rng(7); tt=np.arange(N)/sr
W=lambda l,i:V[l]['w'][i][1]
def bp(x,a,b,o=2):
    return sosfiltfilt(butter(o,[a,b],'band',fs=sr,output='sos'),x)
def lp(x,f,o=2): return sosfiltfilt(butter(o,f,'low',fs=sr,output='sos'),x)
def hp(x,f,o=2): return sosfiltfilt(butter(o,f,'high',fs=sr,output='sos'),x)
db=lambda d:10**(d/20)
# --- voz
v,f=sf.read('vox.wav'); v=librosa.resample(v,orig_sr=f,target_sr=sr); v=np.pad(v,(0,max(0,N-len(v))))[:N]; v=hp(v,85); v=v+.35*bp(v,2500,7000)
# una sola toma: ganancia comun y solo media correccion de nivel por frase, para no romper la naturalidad
niv=[np.sqrt(np.mean(s[np.abs(s)>.02*np.abs(s).max()]**2)) for s in (v[int(L['a']*sr):min(N,int(L['b']*sr))] for L in V)]; med=float(np.median(niv))
xs=[];ys=[]
for L,n in zip(V,niv): xs+=[L['a'],L['b']]; ys+=[np.clip((med/n)**.5,.8,1.25)]*2
v=v*.13/med*np.interp(tt,xs,ys)
e=np.sqrt(np.maximum(lp(v**2,18),1e-9)); th=.17; c=np.where(e>th,(e/th)**(-.45),1); v=v*lp(c,30)
act=np.clip(np.sqrt(np.maximum(lp(v**2,8),0))/.05,0,1); act=np.clip(lp(act,2.2),0,1)
for q in V: act=np.maximum(act,np.interp(tt,[q['a']-.13,q['a']-.01,q['b'],q['b']+.2],[0,1,1,0]))   # la musica ya esta abajo cuando empieza cada frase
act=np.maximum(act,np.interp(tt,[V[12]['b']-.05,V[12]['b'],V[13]['a'],V[13]['a']+.05],[0,1,1,0]))   # y no sube entre la pregunta final y «Te leo»
# --- musica
m,f=librosa.load('mus/Funkeriffic.mp3',sr=sr,mono=False)
def seg(a,b,o,x=.02):
    i0,i1=int((a-x)*sr),min(N,int((b+x)*sr)); k0=max(0,i0); q=np.zeros((2,N)); s0=int(round(o*sr)); src=m[:,k0+s0:i1+s0]; q[:,k0:k0+src.shape[1]]=src
    en=np.interp(tt,[a-x,a+x,b-x,b+x],[0,1,1,0]); 
    if a<=0: en=np.interp(tt,[b-x,b+x],[1,0])
    return q*np.sqrt(en)
O=159.855; tB=pulso(V[1]['b']); tE=pulso(V[6]['a']+.13); tF=pulso(V[11]['a']+.19); OE=O-124*BT-(tE-(B0+38*BT)); S0,S1=V[0]['b'],V[1]['a']
M=seg(0,S0-.015,O,.012)+seg(tB,tE,O)+seg(tE,tF,OE)+seg(tF,END+.2,O+QUITA*BT)
M/=np.sqrt(np.mean(M[:,int(22*sr):int(34*sr)]**2))/.13
low=np.stack([lp(x,650) for x in M]); mid=np.stack([lp(x,2600) for x in M])
wl=lp(np.interp(tt,tm([7.0,7.5,13.5,14.1]),[0,.40,.40,0]),6); wm=lp(np.interp(tt,tm([35.2,35.7,40.2,40.8]),[0,.85,.85,0]),6)
M=M*(1-wl-wm)+low*wl+mid*wm
mb=np.stack([bp(x,900,4200) for x in M]); M=M-mb*.58*act
au=np.interp(tt,tm([0,4.4,7.0,7.5,13.4,14.0,20.2,20.6,21.6,21.95,24.4,24.6,35.0,35.45,35.75,40.2,40.7,43.2,44.3,END0]),[1.8,1.8,.4,-.6,-.6,1.4,1.4,2.6,2.6,0,0,.3,.3,-6,-3.2,-3.2,-.6,.4,1.6,1.6])
duck=1.0   # la musica baja igual en todas las frases, tambien en «¡Y funciono!»; el subidon llega en la pausa siguiente
au=au+np.interp(tt,tm([41.45,41.65,42.2,42.5]),[0,-2.5,-2.5,0])
fu=V[2]['w'][7][1]; au=au+np.interp(tt,[V[2]['a']-.1,V[2]['a']+.1,fu-.2,fu-.1,fu+.3,V[2]['b'],V[2]['b']+.2],[0,-1.5,-1.5,-5,-5,-1.5,0])   # hueco para «Fue un neandertal»
M=M*db(-6.2)*10**(au/20)*(1-.74*act*duck)
# --- efectos
X=np.zeros((2,N))
def add(t,s,g=1,pan=0):
    i=int(t*sr)
    if i<0: s=s[-i:]; i=0
    n=min(len(s),N-i)
    if n>0: X[0,i:i+n]+=s[:n]*g*np.sqrt((1-pan)/2)*1.414; X[1,i:i+n]+=s[:n]*g*np.sqrt((1+pan)/2)*1.414
T=lambda d:np.arange(int(d*sr))/sr
nz=lambda n:rng.standard_normal(n)
def whoosh(d=.36,g=1,up=1):
    t=T(d); s=0
    for k,(a,b) in enumerate(((300,900),(900,2500),(2500,7000))): c=d*(.38+.13*(k if up else 2-k)); s=s+bp(nz(len(t)),a,b)*np.exp(-((t-c)/(d*.17))**2)*(1,.8,.5)[k]
    return s/np.abs(s).max()*g
def pop(f=520,g=1): t=T(.12); return np.sin(2*np.pi*(f*t+f*3*t*t))*np.exp(-48*t)*np.minimum(1,t*900)*g
def boom(g=1,d=1.5,k=4.2): t=T(d); return (np.sin(2*np.pi*(46*t+ 62*(1-np.exp(-14*t))/14))*np.exp(-k*t)+.35*np.sin(2*np.pi*(92*t+90*(1-np.exp(-18*t))/18))*np.exp(-9*t)+.22*lp(nz(len(t)),900)*np.exp(-30*t))*np.minimum(1,t*700)*g
def thud(g=1): t=T(.4); return (np.sin(2*np.pi*(64*t+70*(1-np.exp(-25*t))/25))*np.exp(-13*t)+.45*bp(nz(len(t)),200,1500)*np.exp(-45*t))*np.minimum(1,t*900)*g
def ding(g=1): t=T(2.2); return sum(a*np.sin(2*np.pi*f*t)*np.exp(-k*t) for f,a,k in ((1567.98,1,2.6),(3135.96,.42,4),(4699,.2,6.5),(2349.3,.32,3.2),(6271,.08,11)))*np.minimum(1,t*1500)*g/1.6
def mar(n,g=1,d=.7): t=T(d); f=440*2**((n-69)/12); return (np.sin(2*np.pi*f*t)*np.exp(-6.5*t)+.32*np.sin(2*np.pi*f*3.93*t)*np.exp(-22*t))*np.minimum(1,t*1200)*g
def tick(g=1,f=2300): t=T(.03); return np.sin(2*np.pi*f*t)*np.exp(-190*t)*g
def stone(g=1,f=1): t=T(.16); return (sum(a*np.sin(2*np.pi*q*f*t)*np.exp(-k*t) for q,a,k in ((1730,1,60),(2890,.7,80),(4370,.5,110)))+.6*bp(nz(len(t)),1500,8000)*np.exp(-120*t))*g/1.8
def grain(d,rate): # aspereza de piedra: impulsos aleatorios filtrados
    n=int(d*sr); x=np.zeros(n); k=rng.integers(0,n,int(rate*d)); x[k]=rng.standard_normal(len(k))*rng.random(len(k))**2; return x
A=[float(a) for a in re.findall(r'class="s [^"]*" data-a="([\d.]+)"',open('n.html').read())]
for i,a in enumerate(A):
    if a>4 and not abs(a-A[2])<.01: add(a-(.32 if i in (22,23) else .13),whoosh(.32,.10 if i in (10,19,22) else .07 if i==23 else .20,i%2),1,(-.35,.35)[i%2])   # en 22 y 23 acaba antes de la «T» de «¿Taladro» y de «Te leo»
add(A[2]-.20,whoosh(.30,.10),1,.3)
# gancho
add(.08,whoosh(1.0,.08),1,0); land=W(0,5)+.10
t=.16
while t<land-.05: p=(t-.12)/(land-.12); add(t,tick(.03+.03*p,1900+900*p),1,rng.uniform(-.3,.3)); t+=.045+.055*p**2
add(land,boom(1.05)); add(land,thud(.35))
# con una piedra
add(W(1,2)-.02,thud(.42)); add(W(1,2)+.0,stone(.13,.8),1,.25); add(tB,boom(.34,1.0,6))
for k in (0,.11): add(W(2,7)-.28+k,whoosh(.16,.13),1,.3-.6*(k>0))   # justo antes de «Fue», no encima
add(A[3]+.02,boom(.42,1.1,5))
# dolor
for i in range(14):
    q=float(tm(7.42))+.94*i
    if q>=tm(13.8): break
    t=T(.30); lub=lambda f,g:np.sin(2*np.pi*(f*t+f*.55*(1-np.exp(-30*t))/30*4))*np.exp(-17*t)*np.minimum(1,t*500)*g+.12*bp(nz(len(t)),110,420)*np.exp(-32*t)*g
    add(q,lub(50,.80)); add(q+.26,lub(58,.55))
hum=(np.sin(2*np.pi*55*tt)+.7*np.sin(2*np.pi*82.6*tt+1)+.42*np.sin(2*np.pi*110.7*tt)+.25*np.sin(2*np.pi*165.4*tt))*(.75+.25*np.sin(2*np.pi*tt/.94))
X+=hum*np.interp(tt,tm([7.2,8.4,13.0,13.9]),[0,.030,.030,0])
wd=bp(nz(N),350,1100)*(.6+.4*np.sin(2*np.pi*.7*tt))*np.interp(tt,tm([12.2,12.6,13.5,14.1]),[0,.07,.07,0]); X+=wd
for t0,n in ((W(4,3)-.05,79),(W(4,5)-.04,67)): add(t0,mar(n,.14,.9))
# piedra
for i in range(5): add(A[8+1]+.16+i*.075,stone(.20,(1,.8,1.15,.9,1.05)[i]),1,(0,-.5,.5,-.3,.35)[i])
def scrape(a,b,env,g):
    n=int((b-a)*sr); t=a+np.arange(n)/sr; en=env(t); r=bp(grain(b-a,2600),700,4200); r/=np.abs(r).std()*6+1e-9; h=bp(nz(n),1800,6500); h/=np.abs(h).std()*6+1e-9; l=bp(grain(b-a,900),180,700); l/=np.abs(l).std()*6+1e-9
    r=r/np.sqrt(np.mean(r**2)); h=h/np.sqrt(np.mean(h**2)); l=l/np.sqrt(np.mean(l**2)); ed=np.interp(t,[a,a+.08,b-.12,b],[0,1,1,0]); return np.clip((r*.6+h*.35+l*.5)*en*ed*g,-.6,.6)
kp=float(tm(16.52)); add(kp,scrape(kp,kp+.83,lambda t:np.exp(-((t-kp-.18)/.09)**2)+np.exp(-((t-kp-.53)/.10)**2),.12),1,.25)
tw=lambda t:np.abs(np.cos(2*np.pi*2.6*t))**1.4
add(A[10]+.36,scrape(A[10]+.36,A[11]+.02,tw,.125),1,.05); pul=W(5,21)-.02
add(A[11]+.02,scrape(A[11]+.02,pul,tw,.070),1,-.05)
for i in range(3): add(A[11]+.02+i*.13,mar((67,71,74)[i],.13))
add(pul,thud(.42)); add(pul,stone(.12,.6))
# funciono
f0=W(6,1)-.02
for i,n in enumerate((67,71,74,79,83,86)): add(V[6]['b']-.10+i*.055,mar(n,.15,.5),1,-.4+i*.16)   # el arpegio responde a la voz, no la tapa
add(f0+.10,pop(620,.16)); add(V[6]['b']+.04,ding(.10))
sh=bp(nz(int(.9*sr)),6000,12000)*np.exp(-T(.9)*4.5)*.05; add(V[6]['b']-.02,sh)
for i in range(4):
    q=W(7,5)+.40*(i-1)
    if q<A[14]-.05: t=T(.10); add(q,bp(grain(.10,5200),900,5200)*np.exp(-28*t)*2.0*.16,1,(-.15,.15)[i%2])
g=T(.62); add(A[14]+.05,sum(np.sin(2*np.pi*(1200+k*400)*g+900*g*g)*np.exp(-((g-.12*k-.1)/.10)**2) for k in range(4))*.035,1,.2)
# nombre
add(W(8,3)-.06,ding(.46)); add(W(8,3)-.06,mar(67,.16))
k=W(9,3)-.12
add(k+.2,bp(nz(int(.42*sr)),1500,5200)*np.interp(T(.42),[0,.05,.36,.42],[0,1,1,0])*.045,1,-.2); add(k+.55,bp(nz(int(.26*sr)),1500,5200)*np.interp(T(.26),[0,.04,.2,.26],[0,1,1,0])*.045,1,.2)
for q,gg in ((0,.30),(.07,.22)): add(A[17]+.12+q,bp(nz(int(.05*sr)),1800,9000)*np.exp(-T(.05)*110)*gg)
add(A[17]+.42,whoosh(.3,.10)); add(A[17]+.25,pop(480,.25))
t0=W(10,0); t=t0+.1
while t<t0+1.2: p=(t-t0-.1)/1.1; add(t,tick(.10,1700+1000*p),1,-.2); t+=.05+.05*p**2
add(A[18]+.10,mar(62,.20)); add(W(10,2)-.05,pop(560,.36)); add(t0+1.2,thud(.32)); add(W(10,7)-.05,mar(74,.22)); add(W(10,10)-.05,mar(79,.22)); add(W(10,10)-.05,pop(700,.22))
# expertos
t=T(.42); add(float(tm(35.02)),np.sin(2*np.pi*(520*t-560*t*t))*np.exp(-5*t)*np.minimum(1,t*300)*.09)
add(A[19]+.10,pop(460,.30),1,-.5); add(A[19]+.24,pop(560,.30),1,.5); add(A[19]+.42,thud(.24))
kk=W(11,8)+.26
for q in (0,.10): add(kk+q,thud(.20)); add(kk+q,mar(55-q*20,.14))
wood=lambda t:np.abs(np.cos(15*t))**1.6
kf=float(tm(40.25)); n=int((kf-A[20]-.08)*sr); tq=A[20]+.08+np.arange(n)/sr; ws=bp(nz(n),700,2300); ws/=np.sqrt(np.mean(ws**2)); add(A[20]+.08,ws*wood(tq)*np.interp(tq,[A[20]+.08,A[20]+.2,kf-.15,kf],[0,1,1,0])*.035,1,.1)
# pregunta
for i,n in enumerate((62,67,71)): add(W(12,1)-.10+i*.14,mar(n,.24),1,(-.4,.4,.5)[i]); add(W(12,1)-.10+i*.14,pop(430+90*i,.20))
for i in (0,1): add(A[22]+(-.12,.50)[i],thud(.15),1,(-.4,.4)[i]); add((W(12,3)+.30,W(12,5)+.12)[i],pop((520,640)[i],.18),1,(-.4,.4)[i])
add(A[23]+.40,pop(560,.14)); add(A[23]+.25,mar(79,.09)); add(A[23]+.33,mar(83,.09)); add(LAST,boom(.45,.6,6))
# --- suma
gate=np.interp(tt,[S0-.015,S0,S1-.005,S1],[1,0,0,1]) if S1-S0>.3 else 1.0   # silencio total solo si se deja una pausa larga
fo=np.interp(tt,[END-.30,END-.02],[1,0])
import sys
X=X*.62*(1-.34*act)   # los efectos tambien bajan un poco bajo la voz
Y=(np.stack([v,v])+M+X)*gate*fo
if len(sys.argv)>1:
    for n,s in (('voz',np.stack([v,v])),('mus',M),('fx',X)): sf.write(f'st_{n}.wav',(s*gate*fo).T,sr,subtype='PCM_16')
def lufs(p):
    o=subprocess.run(['ffmpeg','-hide_banner','-i',p,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr; s=o[o.rindex('Summary'):]
    return float(re.search(r'I:\s+(-?[\d.]+)',s)[1]),float(re.search(r'LRA:\s+(-?[\d.]+)',s)[1]),float(re.search(r'Peak:\s+(-?[\d.]+)',s)[1])
def limit(x,c=.80):
    up=np.stack([resample_poly(q,4,1) for q in x]); pk=np.abs(up).max(0).reshape(-1,4).max(1); g=np.minimum(1,c/np.maximum(pk,1e-9)); w=int(.004*sr)
    from scipy.ndimage import minimum_filter1d,uniform_filter1d
    g=uniform_filter1d(minimum_filter1d(g,2*w+1),2*w+1); r=np.exp(-1/(.08*sr)); o=np.empty_like(g); s=1.
    for i in range(len(g)): s=min(g[i],1-(1-s)*r); o[i]=s
    return x*uniform_filter1d(o,w),o
g=db(2.05)
for it in range(4):
    Z,o=limit(Y*g); sf.write('mix.wav',Z.T,sr,subtype='PCM_24'); I,L,P=lufs('mix.wav'); print(f'pasada {it}: {I} LUFS, LRA {L}, pico {P} dBTP, limitador max {20*np.log10(o.min()):.1f} dB, activo {np.mean(o<.97)*100:.0f}%'); 
    if abs(I+14)<.1: break
    g*=db(-14-I)
