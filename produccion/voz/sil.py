# sil.py : silabas por segundo, tramo a tramo. lento(q) = tramo mas lento (>=5 silabas seguidas sin puntuacion en medio)
import re
D='aáeéoóíú'   # vocales fuertes o con tilde
def sil(w):
    w=re.sub(r'[^a-záéíóúüñ]','',w.lower()); w=re.sub(r'qu(?=[eéií])','k',w); w=re.sub(r'gu(?=[eéií])','g',w); w=re.sub(r'y$','i',w) if len(w)>1 else ('i' if w=='y' else w)
    n=0
    for g in re.findall(r'[aeiouáéíóúü]+',w):
        n+=1
        for a,b in zip(g,g[1:]):
            if a in D and b in D: n+=1
    return max(n,1)
def tramos(W,m=5):
    r=[]
    for i in range(len(W)):
        s=0
        for j in range(i,len(W)):
            s+=sil(W[j][0]); fin=re.search(r'[.,!?:]+$',W[j][0]) or j==len(W)-1
            if s>=m:
                e=W[j][2] if fin else W[j+1][1]; r.append((round(s/(e-W[i][1]),1),' '.join(w[0] for w in W[i:j+1]))); break
            if fin: break
    return r
def lento(W): return min(tramos(W)) if tramos(W) else (9,'')
def rapido(W): return max(tramos(W)) if tramos(W) else (0,'')
def zona(W,a,b):  # silabas/s desde la palabra a hasta el principio de la siguiente a b
    k=[re.sub(r'\W','',w[0].lower()) for w in W]; i=k.index(a); j=k.index(b,i); return round(sum(sil(w[0]) for w in W[i:j+1])/((W[j+1][1] if j+1<len(W) and not re.search(r'[.,!?:]+$',W[j][0]) else W[j][2])-W[i][1]),1)
