import soundfile as sf,numpy as np
S={n:sf.read(f'st_{n}.wav')[0] for n in ('voz','mus','fx')}; m=sf.read('mix.wav')[0]; sr=48000
R=lambda x,a,b:20*np.log10(np.sqrt(np.mean(x[int(a*sr):int(b*sr)]**2))+1e-7)
for n,a,b in (('gancho',.1,3.25),('SILENCIO',3.31,3.79),('piedra',3.8,4.6),('neandertal',4.8,7.1),('caries',7.4,10),('dolor',10.3,13.7),('taladro',14,17.4),('raspado',17.6,20.3),('Y funciono',20.6,21.3),('pausa sube',21.3,21.63),('desgaste',21.7,24.4),('nombre',24.65,26.6),('estudio',26.8,31.8),('linea t',32,35.3),('expertos',35.55,40.3),('pregunta',40.6,43.3),('cierre',43.5,44.9)):
    print(f"{n:11s} mezcla {R(m,a,b):6.1f}  voz {R(S['voz'],a,b):6.1f}  musica {R(S['mus'],a,b):6.1f}  efectos {R(S['fx'],a,b):6.1f}  voz-musica {R(S['voz'],a,b)-R(S['mus'],a,b):5.1f}")
