# escoge.py [PESO] : para cada frase elige la toma clara, fluida y alegre, y que todas suenen a la misma persona -> med/elegidas.json
# Lee med/f_*.json (fino.py), med/v_*.json (voces.py) y med/t_*.json (contorno.py). Con med/fijas.json {"02":["y1/02a_07"]} se limita una frase
# a las tomas que mejor se entienden con la musica puesta (conmusica.py). PESO: cuanto importa el parecido entre frases.
import json,glob,re,sys,os,numpy as np
from sil import lento,sil
A={}
for f in sorted(glob.glob('med/f_*.json')+glob.glob('med/v_*.json')+glob.glob('med/t_*.json')):
    for l in open(f): q=json.loads(l); A.setdefault(q['f'],{}).update(q)
Q=[q for q in A.values() if 'W' in q and 'E' in q]
def arrastre(q):   # segundos por letra de la palabra mas arrastrada
    r=[]; W=q['W']
    for i in range(len(W)-1):
        s=W[i+1][1]-W[i][1]
        if re.search(r'[.,!?:]$',W[i][0]): s=W[i][2]-W[i][1]+.03
        r.append(s/max(len(re.sub(r'\W','',W[i][0])),3))
    return max(r) if r else 0
def hueco(q):      # pausas que no estan en la puntuacion
    return max([0]+[d for t,d in q['H'] if not any(re.search(r'[.,!?:]$',w[0]) and abs(t-w[2])<.22 for w in q['W'])])
for q in Q:
    k=os.path.basename(q['f']); q['s']=k[:2]; q['Ev']=np.concatenate([np.array(e)/np.sqrt(2) for e in q['E']]); q['le']=lento(q['W']); q['ss']=sum(sil(w[0]) for w in q['W'])/(q['d']-sum(d for _,d in q['H']))
    q['base']=(60*(q['cl']-1)+25*min(0,q['pc'][0]-.9)-1.1*q['er'][1]-.5*q['er'][0]      # claridad y errores de los reconocedores
        -60*max(0,arrastre(q)-.085)-12*hueco(q)+2.2*min(q['le'][0],7.8)+1.2*min(q['ss'],8.2)-16   # fluidez: silabas por segundo, tambien en el tramo mas lento
        +.35*min(q['rng'],14)+.5*min(q['plano'],3)-.12*max(0,215-q['hz'])-.10*max(0,q['hz']-265)-.4*max(0,abs(12*np.log2(q['hz']/235))-1.5)**2)   # melodia y tono alegre
    for w,c in q.get('T',[]):   # una afirmacion que termina subiendo suena a pregunta; un salto brusco, rara
        if c and not w.endswith('?'): q['base']-=3*max(0,max(c[-2:])-min(c[:-1])-1.5)+1.5*max(0,max(c)-8)
if __name__=='__main__':
    PESO=float(sys.argv[1]) if len(sys.argv)>1 else 45; FIJA=json.load(open('med/fijas.json')) if os.path.exists('med/fijas.json') else {}; rng=np.random.default_rng(1); best=None
    CC=[sorted([q for q in Q if q['s']==s and (s not in FIJA or q['f'][:-4] in FIJA[s])],key=lambda q:-q['base'])[:12] for s in sorted({k[:2] for k in json.load(open('textos.json'))})]
    def val(c):
        E=np.array([q['Ev'] for q in c]); n=len(c); sim=((E@E.T).sum(1)-1)/(n-1); hz=np.array([q['hz'] for q in c]); d=12*np.log2(hz/np.median(hz))
        return sum(q['base'] for q in c)/n*13+PESO*13*(sim.mean()+.5*sim.min())/2-.25*(np.maximum(0,np.abs(d)-1.5)**2).sum(),sim
    for r in range(25):
        c=[k[rng.integers(len(k))] for k in CC]; v=val(c)[0]; m=True
        while m:
            m=False
            for i,K in enumerate(CC):
                for q in K:
                    k=c[:i]+[q]+c[i+1:]; z=val(k)[0]
                    if z>v+1e-9: c,v,m=k,z,True
        if best is None or v>best[0]: best=(v,c)
    v,c=best; sim=val(c)[1]; print(len(Q),'tomas | misma voz: media %.2f, peor %.2f'%(sim.mean(),sim.min()))
    for q,s in zip(c,sim): print(q['f'],'voz %.2f'%s,'%d Hz'%q['hz'],'melodia',q['rng'],'claridad',q['cl'],'errores',q['er'],'%.2f s'%q['d'],'silabas/s %.1f'%q['ss'],'mas lento',q['le'])
    json.dump([q['f'] for q in c],open('med/elegidas.json','w'))
