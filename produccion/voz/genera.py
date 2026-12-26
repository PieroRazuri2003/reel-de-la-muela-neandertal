# genera.py carpeta parte/total semillas ref.wav [bloques] : todo el guion con UNA sola voz de referencia (Chatterbox multilingue)
import sys,time,torch,soundfile as sf
from chatterbox.mtl_tts import ChatterboxMultilingualTTS as C
from texto import L
BL=[(0,3),(3,6),(6,9),(9,11),(11,14)]
out=sys.argv[1]; p,n=map(int,sys.argv[2].split('/')); S=[int(x) for x in sys.argv[3].split(',')]; ref=sys.argv[4]; bl=[int(x) for x in sys.argv[5].split(',')] if len(sys.argv)>5 else range(len(BL))
torch.set_num_threads(4//n); m=C.from_local('mod/cb','cpu'); m.prepare_conditionals(ref,exaggeration=.55)
for i,(s,b) in enumerate([(s,b) for s in S for b in bl]):
    if i%n!=p: continue
    T=time.time(); torch.manual_seed(s*100+b); w=m.generate(' '.join(L[k][0] for k in range(*BL[b])),language_id='es',exaggeration=.55,cfg_weight=.5,temperature=.75)
    sf.write(f'{out}/b{b}_s{s}.wav',w.squeeze().numpy(),m.sr); print(f'\nHECHO b{b}_s{s} {w.shape[-1]/m.sr:.1f}s en {time.time()-T:.0f}s',flush=True)
print('\nFIN')
