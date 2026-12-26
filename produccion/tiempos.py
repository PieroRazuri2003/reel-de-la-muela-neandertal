# Tiempos comunes a la imagen (n1.py) y al sonido (mix.py). Todo se ajusta a la voz de vox.json.
import json,os,numpy as np
D=os.path.dirname(os.path.abspath(__file__))+'/'
V=json.load(open(D+'vox.json'))
B0,BT=.3515,.53569                                          # primer pulso y duracion del pulso
END0,LAST0=44.97,44.42                                      # fin del video y golpe final de la musica en el montaje original
QUITA=max(0,int((LAST0-V[-1]['b']-.05)/BT))                 # si la voz acaba antes, el final se adelanta estos pulsos enteros
LAST=round(LAST0-QUITA*BT,3); END=round(LAST+END0-LAST0,3)
# inicio y fin de cada frase en el montaje original: tm() lleva un tiempo de ese montaje a la voz actual
REF=[.04,3.3,3.8,4.65,4.81,7.147,7.307,10.067,10.207,13.758,13.938,20.321,20.581,21.293,21.653,24.453,24.633,26.661,26.781,31.842,31.942,35.316,35.516,40.305,40.545,43.306,43.446,44.411,LAST0+.1,END0]
ACT=[x for L in V for x in (L['a'],L['b'])]+[LAST+.1,END]
def tm(x): return np.interp(x,REF,ACT)
def pulso(x): return B0+round((x-B0)/BT)*BT
