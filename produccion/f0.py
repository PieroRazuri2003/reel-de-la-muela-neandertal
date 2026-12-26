import librosa,numpy as np,sys,glob
for f in sorted(sum([glob.glob(g) for g in sys.argv[1:]],[])):
    y,sr=librosa.load(f,sr=16000); p,v,_=librosa.pyin(y,fmin=110,fmax=520,sr=sr,frame_length=1024,hop_length=256); q=p[~np.isnan(p)]
    if len(q)<6: print(f,'--'); continue
    st=12*np.log2(q/np.median(q)); k=max(3,len(q)//6)
    print(f"{f.split('/')[-1][:-4]:7s} dur {len(y)/sr:.2f} med {np.median(q):.0f} rango {np.percentile(st,95)-np.percentile(st,5):.1f}st ini {np.median(q[:k]):.0f} fin {np.median(q[-k:]):.0f} max {np.percentile(q,97):.0f}")
