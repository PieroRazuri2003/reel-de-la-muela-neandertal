# -*- coding: utf-8 -*-
import json,math
from PIL import Image
CR=json.load(open('as/circ.json'))
def wh(p): return Image.open(p).size
D='#3b0d1b';P='#f0afa6';R='#c22f48';C='#fbf7f3'
css='''<!doctype html><meta charset=utf-8><style>
@font-face{font-family:Prata;src:url(fonts/fontsource-prata-6.0.0/package/files/prata-latin-400-normal.woff2)}
@font-face{font-family:Inter;font-weight:100 900;src:url(fonts/fontsource-variable-inter-6.0.0/package/files/inter-latin-wght-normal.woff2)}
*{box-sizing:border-box;margin:0}body{width:1080px;height:1920px;overflow:hidden;background:#3b0d1b;position:relative}
.s{position:absolute;inset:0;overflow:hidden;display:none;isolation:isolate}
.im{position:absolute;left:0;top:0;transform-origin:0 0}.im img,.im svg{position:absolute;left:0;top:0;width:100%;height:100%}
.dark{background:radial-gradient(120% 80% at 50% 38%,#6b2034 0,#3b0d1b 58%,#260710 100%)}
.cream{background:radial-gradient(95% 65% at 50% 42%,#fffdfa 0,#fbf7f3 45%,#eadfd8 100%)}
.pink{background:radial-gradient(100% 70% at 50% 40%,#f9cec7 0,#f0afa6 55%,#e29a91 100%)}
.red{background:radial-gradient(100% 70% at 50% 40%,#d8405a 0,#c22f48 55%,#98203a 100%)}
.shade{position:absolute;inset:0;background:linear-gradient(180deg,rgba(30,5,13,.86) 0,rgba(30,5,13,.66) 20%,rgba(30,5,13,.12) 34%,rgba(30,5,13,0) 50%,rgba(30,5,13,.55) 62%,rgba(30,5,13,.88) 74%,rgba(30,5,13,.96) 100%)}
.shade2{position:absolute;inset:0;background:linear-gradient(180deg,rgba(30,5,13,.45) 0,rgba(30,5,13,0) 20%,rgba(30,5,13,0) 50%,rgba(30,5,13,.55) 62%,rgba(30,5,13,.9) 74%,rgba(30,5,13,.96) 100%)}
.t{position:absolute;left:40px;right:40px;text-align:center;font-family:Inter;font-weight:720;letter-spacing:-.02em;font-size:62px;line-height:1.2;z-index:3}
.w{display:inline-block;white-space:pre;opacity:0}
.p{font-family:Prata;font-weight:400;letter-spacing:-.01em;line-height:1.12}
.on-d{color:#fbf7f3;text-shadow:0 3px 24px rgba(20,2,8,.7)}.on-l{color:#3b0d1b}
.hl .w{background:#f0afa6;color:#3b0d1b;text-shadow:none;padding:13px 32px 13px;border-radius:18px}
.hd .w{background:#3b0d1b;color:#fbf7f3;text-shadow:none;padding:13px 32px 13px;border-radius:18px}
.cap{position:absolute;left:50px;right:50px;top:1500px;text-align:center;font:560 30px/1.3 Inter;letter-spacing:-.005em;z-index:3}
.cap.d{color:#f7d9d3;text-shadow:0 2px 12px rgba(20,2,8,.9)}.cap.l{color:#6d3a46}
.chip{display:inline-block;font:680 31px/1 Inter;padding:11px 22px 13px;border-radius:40px;margin-bottom:12px}
.d .chip{background:rgba(251,247,243,.96);color:#3b0d1b;text-shadow:none}.l .chip{background:#c22f48;color:#fff}
.pop{opacity:0}.a{position:absolute}
.tag{position:absolute;font:680 46px/1 Inter;padding:14px 28px 17px;border-radius:16px;white-space:nowrap;z-index:3}
.n{position:absolute;left:0;right:0;text-align:center;font-family:Prata;line-height:1;letter-spacing:-.02em;z-index:3}
#grain{position:absolute;inset:-40px;background:url(as/grain.png);mix-blend-mode:overlay;opacity:.09;z-index:9}
svg{position:absolute;inset:0;width:1080px;height:1920px;overflow:visible}
.disc{position:absolute;border-radius:50%}
.frame{position:absolute;background:#fffaf6;padding:16px;box-shadow:0 34px 80px rgba(20,2,8,.5)}
.fx{position:absolute;inset:0;pointer-events:none}
#sub{position:absolute;left:0;right:0;top:1262px;height:230px;z-index:7;display:flex;align-items:center;justify-content:center}
.ch{text-wrap:balance;position:absolute;left:70px;right:70px;text-align:center;font:780 70px/1.27 Inter;letter-spacing:-.024em}
.ch span{display:inline-block;padding:0 9px;margin:0 1px;border-radius:14px}
.ch.d{color:#fff;text-shadow:0 0 3px rgba(30,5,13,.9),0 4px 26px rgba(30,5,13,.95)}.ch.l{color:#3b0d1b}
.ch.d span.on{background:#f0afa6;color:#3b0d1b;text-shadow:none}.ch.l span.on{background:#3b0d1b;color:#fbf7f3}
</style><body>
'''
H=''
def sc(a,tr,body,cls='',f='',sub='d'):
    global H; H+=f'<div class="s {cls}" data-a="{a}" data-in={tr} data-f="{f}" data-sub={sub}>{body}</div>\n'
def im(f,k,ov='',st='',free=0,id=''):
    w,h=wh(f); v=f'<svg viewBox="0 0 {w} {h}">{ov}</svg>' if ov else ''
    return f'<div class=im data-wh="{w},{h}" data-k="{k}" {"data-free=1" if free else ""} {"id="+id if id else ""} style="{st}"><img src={f}>{v}</div>'
def w(x,t): return f'<span class=w data-t={t:.3f}>{x}</span>'
def tx(x,top,t,k='on-d',sz=62,dt=.05): 
    W=x.split(); return f'<div class="t {k}" style="top:{top}px;font-size:{sz}px">'+' '.join(w(a+('&nbsp;' if i<len(W)-1 else ''),t+i*dt) for i,a in enumerate(W))+'</div>'
def big(x,top,t,sz=100,k='on-d hl'): return f'<div class="t {k}" style="top:{top}px"><span class=p style="font-size:{sz}px">{w(x,t)}</span></div>'
def cap(x,k='d',chip='',top=None): return f'<div class="cap {k}" {f"style=top:{top}px" if top else ""}>'+(f'<span class=chip>{chip}</span><br>' if chip else '')+x+'</div>'
def rays(c,o=.16,y=830): return f'<svg style="opacity:{o}"><g transform="translate(540 {y})"><g class=rot>'+''.join(f'<path d="M0 0 L{1700*math.cos(i*.3927):.0f} {1700*math.sin(i*.3927):.0f} L{1700*math.cos(i*.3927+.19):.0f} {1700*math.sin(i*.3927+.19):.0f}Z" fill="{c}"/>' for i in range(16))+'</g></g></svg>'
def disc(c,r=400,y=850): return f'<div class=disc data-disc=1 style="left:{540-r}px;top:{y-r}px;width:{2*r}px;height:{2*r}px;background:{c}"></div>'
def png(n,x,y,wd,id='',st=''): W,h=wh(f'as/{n}.png'); return f'<img class=a {"id="+id if id else ""} src=as/{n}.png style="left:{x-wd/2:.0f}px;top:{y}px;width:{wd}px;height:{wd*h/W:.0f}px;{st}">'
def mask(n,x,y,wd,id,col,st=''): W,h=wh(f'as/{n}.png'); return f'<div class=a id={id} style="left:{x-wd/2:.0f}px;top:{y}px;width:{wd}px;height:{wd*h/W:.0f}px;background:{col};-webkit-mask:url(as/{n}.png) 0 0/100% 100%;{st}"></div>'
SH='<div class=shade></div>';SH2='<div class=shade2></div>'
Z='Zubova et al., 2026, PLOS One, CC BY 4.0'
MP="M340 660 C340 545 440 505 540 555 C640 505 740 545 740 660 C740 770 695 820 680 915 C668 990 650 1090 607 1090 C562 1090 575 935 540 935 C505 935 518 1090 473 1090 C430 1090 412 990 400 915 C385 820 340 770 340 660Z"
HAT=''.join(f'<path d="M{725-i*10} {600+i*5} Q {690-i*12} 760 {664-i*8} {1030-i*12}" opacity="{.5-i*.045:.2f}"/>' for i in range(8))
MOL=f'<path d="{MP}" fill="{C}"/><g stroke="{D}" stroke-width=4 fill=none>{HAT}</g><path d="{MP}" fill=none stroke="{D}" stroke-width=13 stroke-linejoin=round />'
PAL=lambda id:f'<g id={id}><path d="M-14 -430 L14 -430 L11 330 L0 430 L-11 330Z" fill="#dcb68c" stroke="{D}" stroke-width=7 stroke-linejoin=round /><path d="M-4 -400 L-3 300 M5 -380 L4 250" stroke="#b98a5c" stroke-width=3 fill=none /></g>'
from tiempos import V,tm,END,LAST; T=lambda l,i,o=0: round(V[l]['w'][i][1]+o,3)
I=lambda l,o=0: round(V[l]['a']+o,3)
# ---- 0: muela entera -> agujero, contador
sc(0,'cut',rays(P,.10,830)+im('as/macro.jpg','0,0,0,0,1,1,1','','filter:brightness(1.16) contrast(1.04);-webkit-mask:radial-gradient(50% 50% at 50% 50%,#000 72%,transparent 100%)',1,'mac')+f'<img id=cor src=as/corona2.png style="position:absolute;left:0;top:0;transform-origin:0 0;width:{wh("as/corona2.png")[0]}px">'+
 '<div class=fx id=sh0 style="background:linear-gradient(180deg,rgba(30,5,13,.9) 0,rgba(30,5,13,.7) 24%,rgba(30,5,13,.08) 36%,rgba(30,5,13,0) 54%,rgba(30,5,13,.55) 65%,rgba(30,5,13,.93) 77%)"></div>'
 +'<div class="n on-d" id=n59 style="top:225px;font-size:236px">0</div><div class="t on-d hl" id=an59 style="top:478px"><span class=p style="font-size:92px"><span class=w data-t=-1>AÑOS</span></span></div>'
 +cap('Zubova et al., 2026, PLOS One, CC BY 4.0','d','Un estudio propone')+'<div class=fx id=iris></div>','dark','hook')
# ---- 1: con una piedra
sc(I(1),'cut',im('as/exp.jpg','817,735,600,850,1.9,1.17,1.25')+SH+tx('SIN',240,I(1,.05),'on-d',70)+big('ANESTESIA',330,I(1,.16),118)+cap(Z,'d','Experimento del estudio con una muela moderna'),'dark','')
# ---- 2: no era un humano moderno
t2=I(2,-.03); tn=T(2,7,-.06)
sc(t2,'left',disc('#f7ddd8',380,870)+png('hombre',560,520,310,'hom')+f'<svg><path id=x1 d="M330 600 L760 1180" fill=none stroke="{R}" stroke-width=30 stroke-linecap=round /><path id=x2 d="M760 600 L330 1180" fill=none stroke="{R}" stroke-width=30 stroke-linecap=round /></svg>'
 +tx('NO ERA UN',240,t2+.05,'on-l')+big('HUMANO MODERNO',325,t2+.18,84,'on-l hd')+cap('Grabado de Waterhouse Hawkins, 1863 (dominio público)','l'),'cream','hom','l')
NEA='Neanderthal Museum, CC BY-SA 4.0 (Wikimedia Commons)'
sc(tn,'zoom',im('as/neafull.jpg','890,780,560,850,1.35,.98,1.05')+SH+tx('NO ERA UN',240,0)+big('HUMANO MODERNO',325,0,84)+cap(NEA),'dark','')
# ---- 3: dolor
t3=I(3,-.05); t3b=T(3,5,-.06)
CTP='<g fill=none stroke-linecap=round><path class=nv d="M545 440 C558 620 552 900 542 1160 C538 1290 545 1360 548 1420" stroke="#ff4a66" stroke-width=50 opacity=.30 /><path class=nv d="M545 440 C558 620 552 900 542 1160 C538 1290 545 1360 548 1420" stroke="#ff5a74" stroke-width=16 /><path class=nv d="M545 440 C558 620 552 900 542 1160 C538 1290 545 1360 548 1420" stroke="#ffe3de" stroke-width=8 /></g>'
sc(t3,'up',im('as/ct2.jpg','790,900,540,880,.40,.50,.53','','mix-blend-mode:screen',1)+f'<svg><circle id=gl cx=500 cy=690 r=130 fill="{R}" style="mix-blend-mode:screen;filter:blur(40px)"/></svg>'+tx('CARIES HASTA',240,t3+.12)+big('LA PULPA',325,t3+.3,112)+cap(Z,'d','Tomografía de la muela'),'dark','ct')
sc(t3b,'zoom',im('as/ct2.jpg','640,760,540,890,.60,.72,.77',CTP,'mix-blend-mode:screen',1,'ctz')+SH+tx('CARIES HASTA',240,0)+big('LA PULPA',325,0,112)+cap(Z,'d','Tomografía de la muela')+'<div class=fx id=pv1></div>','dark','nerve')
t4=I(4,-.05); t4b=T(4,6,-.05)
sc(t4,'zoom',im('as/neafull.jpg','880,850,540,950,1.4,1.46,1.58',f'<g id=pain>'+''.join(f'<circle cx=800 cy=930 r=10 fill=none stroke="{R}" stroke-width=9 />' for _ in range(3))+'</g>')+'<div class=fx id=noche></div>'+SH2+'<svg><g id=sol></g></svg>'+cap(NEA)+'<div class=fx id=pv2></div>','dark','dia')
sc(t4b,'left','<div class=fx style="background:linear-gradient(180deg,#5d3140 0,#a08296 22%,#3b0d1b 62%)"></div>'+im('as/cueva.jpg','962,700,560,850,.98,1.02,1.22','','-webkit-mask:linear-gradient(180deg,transparent 0,#000 16%,#000 78%,transparent 100%)',1)+'<div class=fx style="background:linear-gradient(180deg,rgba(30,5,13,.5) 0,rgba(30,5,13,0) 26%,rgba(30,5,13,0) 50%,rgba(30,5,13,.6) 63%,#2b0813 76%)"></div>'
 +f'<svg class=pop data-pt={t4b+.18:.2f} style="transform-origin:540px 400px"><g transform="translate(540 330)"><path d="M0 60 C-46 6 -52 -18 -52 -34 a52 52 0 0 1 104 0 C52 -18 46 6 0 60Z" fill="{R}"/><circle cx=0 cy=-34 r=20 fill="{C}"/></g></svg>'
 +f'<div class="t on-d" style="top:410px;font-size:52px">{w("Cueva&nbsp;Chagyrskaya,&nbsp;Siberia",t4b+.26)}</div>'+cap(Z),'dark','')
# ---- 4: el taladro
t5=I(5,-.06); t5b=T(5,7,-.06); t5c=T(5,12,-.06); t5d=T(5,18,-.06)
sc(t5,'up',big('¿QUIÉN FUE?',290,t5+.15,100,'on-l hd')+disc(P,400,860)+png('sil1',225,610,520,'n1')+png('sil2',880,610,520,'n3')+png('nea2',540,470,600,'n2')+'<div class=fx style="background:linear-gradient(180deg,rgba(251,247,243,0) 55%,#fbf7f3 67%)"></div>'
 +f'<svg><g font-family=Prata font-size=190 text-anchor=middle><text class=q x=205 y=600 fill="{D}">?</text><text class=q x=875 y=600 fill="{R}">?</text></g></svg>'+cap(NEA,'l','No se sabe con certeza'),'cream','grupo','l')
sc(t5b,'left',rays('#fff',.22,860)+''.join(png(n,x,y,wd,'pt%d'%i,'filter:drop-shadow(0 22px 26px rgba(59,13,27,.35))') for i,(n,x,y,wd) in enumerate((('p1',540,520,360),('p4',215,640,300),('p5',880,620,220),('p2',260,960,230),('p3',830,1000,230))))
 +tx('UNA PUNTA DE JASPE',240,t5b+.06,'on-l')+big('COMO TALADRO',325,t5b+.2,96,'on-l hd')+cap('Zubova et al., 2026, PLOS One, CC BY 4.0','l','Puntas halladas en la cueva'),'pink','puntas','l')
sc(t5c,'zoom',rays(P,.10,800)+png('lado1',540,836,285,'tb','filter:drop-shadow(0 30px 40px rgba(0,0,0,.5))')+f'<div class=a id=drl style="left:540px;top:872px;width:0;height:0">'+png('perf_a1',0,-538,196,'pf1')+png('perf_a2',0,-538,202,'pf2')+'</div><svg><g id=dus></g></svg>'
 +tx('UNA PUNTA DE JASPE',240,0)+big('COMO TALADRO',325,0,96)+cap('Animación con fotos de Zubova et al., 2026, CC BY 4.0','d','Un estudio propone'),'dark','drill')
EL=''.join(f'<ellipse class=el cx={2*c[0]:.0f} cy={2*c[1]:.0f} rx={2*c[2]:.0f} ry={2*c[3]:.0f} fill=none stroke="{P}" stroke-width=20 stroke-dasharray="70 46" stroke-linecap=round />' for c in CR)
sc(t5d,'zoom',im('as/macro.jpg','1330,930,540,850,.75,.47,.50',f'<circle id=pul cx=800 cy=925 r=200 fill="{R}" style="mix-blend-mode:screen;filter:blur(50px)"/>'+EL,'filter:brightness(1.2);-webkit-mask:linear-gradient(180deg,transparent 0,#000 16%,#000 84%,transparent 100%)',1)+cap(Z,'d','Un estudio propone')+'<div class=fx id=pv3></div>','dark','macro')
# ---- 5: funciono
t6=I(6,-.05); t7=I(7,-.06); t7b=T(7,6,-.02)
sc(t6,'zoom',rays('#fff',.16,840)+'<svg id=chi></svg>'+png('lado3',540,520,430,'tj','filter:drop-shadow(0 34px 40px rgba(60,5,20,.45))')+f'<svg><g id=chk><circle cx=800 cy=600 r=112 fill="{C}"/><path id=chkp d="M748 604 l38 40 l72 -84" fill=none stroke="{R}" stroke-width=26 stroke-linecap=round stroke-linejoin=round /></g></svg>'+cap('Zubova et al., 2026, PLOS One, CC BY 4.0','d','Un estudio propone'),'red','yes')
sc(t7,'up',disc(C,400,860)+f'<svg><g id=up><g transform="translate(540 494) scale(.5 -.5) translate(-540 -1090)">{MOL}</g></g></svg>'+png('lado1',540,788,270,'dn','filter:drop-shadow(0 20px 26px rgba(59,13,27,.35))')+f'<svg><g id=mig></g></svg>'
 +tx('Y SIGUIÓ',240,t7+.08,'on-l')+big('USÁNDOLA',325,t7+.25,112,'on-l hd')+cap('Zubova et al., 2026, PLOS One, CC BY 4.0','l','Un estudio propone'),'pink','chew','l')
sc(t7b,'zoom',rays(P,.10,850)+f'<div class=a id=crw style="left:0;top:0;width:1244px;height:1184px;transform-origin:0 0"><img src=as/corona2.png style="width:1244px"><svg viewBox="0 0 1244 1184" style="width:1244px;height:1184px"><path id=rim d="M470 330 C600 300 760 320 850 400 C905 520 880 640 840 760 C790 860 700 930 560 960 C420 930 300 850 270 730 C240 600 300 420 470 330Z" fill=none stroke="#ffe9c9" stroke-width=30 stroke-linecap=round style="filter:drop-shadow(0 0 18px #ffb9a6)"/></svg></div>'
 +tx('Y SIGUIÓ',240,0)+big('USÁNDOLA',325,0,112)+cap(Z,'d','Bordes pulidos por el uso, según el estudio'),'dark','rim')
# ---- 6: nombre, articulo, hallazgo, linea de tiempo
t8=I(8,-.04); t9=I(9,-.05); t9b=T(9,6,-.05); t10=I(10,-.05)
sc(t8,'zoom',rays(P,.14,870)+f'<svg><circle id=hal cx=540 cy=880 r=330 fill="{P}" opacity=.10 style="filter:blur(30px)"/></svg>'+''.join(png(f'lado{i}',540,555,410,f'ld{i}','filter:drop-shadow(0 34px 44px rgba(0,0,0,.5))') for i in range(4))+big('CHAGYRSKAYA 64',250,T(8,3,-.06),92)+tx('PLOS ONE 2026',415,T(8,4,-.05),'on-d',56)+cap(Z),'dark','name')
sc(t9,'up',f'<div class=a id=pap style="left:0;top:0;width:1500px;height:1941px;transform-origin:0 0;box-shadow:0 30px 90px rgba(59,13,27,.35)"><img src=as/paperfull.jpg style="width:1500px"><div id=h1 class=a style="left:480px;top:324px;width:930px;height:42px;background:{P};mix-blend-mode:multiply;transform-origin:0 50%"></div><div id=h2 class=a style="left:480px;top:367px;width:440px;height:42px;background:{P};mix-blend-mode:multiply;transform-origin:0 50%"></div></div>'
 +'<div class=fx style="background:linear-gradient(180deg,rgba(251,247,243,.97) 0,rgba(251,247,243,.92) 24%,rgba(251,247,243,0) 33%,rgba(251,247,243,0) 54%,rgba(251,247,243,.97) 65%,#fbf7f3 100%)"></div>'+big('CHAGYRSKAYA 64',250,0,92,'on-l hd')+tx('PLOS ONE 2026',400,t9+.12,'on-l',60)+cap('Zubova et al., PLOS One 21(5): e0347662, 13 de mayo de 2026','l'),'cream','paper','l')
sc(t9b,'left',f'<div class=frame id=pol style="left:110px;top:470px;width:860px;height:740px"><div style="position:relative;width:100%;height:100%;overflow:hidden"><img src=as/insitu.jpg style="position:absolute;left:-250px;top:-60px;width:1240px"><svg viewBox="0 0 828 708" style="width:828px;height:708px"><circle id=cir cx=388 cy=567 r=100 fill=none stroke="{R}" stroke-width=14 stroke-linecap=round /></svg></div></div>'
 +tx('¿EL TRATAMIENTO DENTAL',240,t9b+.06,'on-l',58)+big('MÁS ANTIGUO?',322,t9b+.25,96,'on-l hd')+cap('Zubova et al., 2026, PLOS One, CC BY 4.0','l','Así apareció en la cueva'),'pink','find','l')
Y=lambda k: 1165-k*14.6
sc(t10,'up',f'''<svg><path id=tl d="M250 {Y(59)} V1165" stroke="{P}" stroke-width=12 stroke-linecap=round fill=none />
<g id=tk stroke="{P}" stroke-width=5 opacity=.45>{''.join(f'<path d="M232 {Y(k):.0f} h36"/>' for k in range(0,60,5))}</g>
<circle id=d59 cx=250 cy={Y(59)} r=30 fill="{C}" stroke="{R}" stroke-width=12 /><circle id=d14 cx=250 cy={Y(14):.0f} r=26 fill="{C}" stroke="{R}" stroke-width=12 /><circle id=d0 cx=250 cy=1165 r=16 fill="{P}"/>
<path id=brk d="M330 {Y(59)+112:.0f} C392 {Y(59)+112:.0f} 366 {(Y(59)+Y(14))/2:.0f} 420 {(Y(59)+Y(14))/2:.0f} C366 {(Y(59)+Y(14))/2:.0f} 392 {Y(14)-98:.0f} 330 {Y(14)-98:.0f}" fill=none stroke="{P}" stroke-width=9 stroke-linecap=round /></svg>'''
 +f'<div class=pop data-pt={t10+.10:.2f} style="position:absolute;left:320px;top:{Y(59)-72:.0f}px;transform-origin:0 50%;color:{C};font:400 104px/1 Prata">59.000<span style="font:640 46px/1 Inter;color:{P}"> años</span><div style="font:640 40px/1.3 Inter;color:{P}">Chagyrskaya, Siberia</div></div>'
 +png('lado0',948,Y(59)-80,150,'mini','filter:drop-shadow(0 16px 20px rgba(0,0,0,.45))')
 +f'<div class="a pop" data-pt={T(10,2,-.05)} style="left:445px;top:{(Y(59)+Y(14))/2-95:.0f}px;transform-origin:0 50%;font:400 96px/1 Prata;background:{P};color:{D};border-radius:20px;padding:12px 30px 24px;white-space:nowrap" id=mas><span id=n40>+0</span><div style="font:680 40px/1.2 Inter">años antes</div></div>'
 +f'<div class=pop data-pt={T(10,7,-.05)} style="position:absolute;left:320px;top:{Y(14)-62:.0f}px;transform-origin:0 50%;color:{C};font:400 104px/1 Prata">14.000<span style="font:640 46px/1 Inter;color:{P}"> años</span></div><div class=pop data-pt={T(10,10,-.05)} style="position:absolute;left:320px;top:{Y(14)+44:.0f}px;transform-origin:0 50%;font:640 40px/1.3 Inter;color:{P}">Villabruna, Italia</div>'
 +f'<div class=pop data-pt={t10+.35:.2f} style="position:absolute;left:300px;top:1140px;font:640 38px/1.3 Inter;color:{P}">Hoy</div>'+cap('Zubova et al., 2026 · Oxilia et al., 2015, Scientific Reports'),'dark','time')
# ---- 7: taladro o palillo
t11=I(11,-.06); t11b=T(11,11,-.06)
sc(t11,'zoom',f'<div class=a id=hL style="left:0;top:0;width:1080px;height:1920px;overflow:hidden;background:{D}"><img src=as/exp.jpg style="position:absolute;left:-640px;top:-10px;height:1570px;opacity:.55"></div><div class=a id=hR style="left:0;top:0;width:1080px;height:1920px;overflow:hidden"><div class="fx pink"></div><img src=as/surco2.jpg style="position:absolute;left:90px;top:-10px;height:1570px;opacity:.42;mix-blend-mode:multiply"></div>'
 
 +f'<svg><g id=lin><path d="M540 0 V1920" stroke="{C}" stroke-width=10 /></g></svg>'+'<div class=fx style="background:linear-gradient(180deg,rgba(30,5,13,.55) 0,rgba(30,5,13,.2) 30%,rgba(30,5,13,0) 42%,rgba(30,5,13,0) 52%,rgba(30,5,13,.8) 65%,rgba(30,5,13,.97) 74%)"></div>'+f'<div class=a id=pfL style="left:270px;top:1160px;width:0;height:0">'+png('perf_a1',0,-560,206,'qf1')+png('perf_a2',0,-560,206,'qf2')+f'</div><svg><g id=plR transform="translate(810 860)"><g transform="rotate(24) scale(.68)">{PAL("pal1")}</g></g><g id=xL><circle r=118 fill="{R}"/><text y=62 text-anchor=middle font-family=Prata font-size=190 fill="#fff">?</text></g></svg>'
 +big('¿TALADRO',300,t11+.08,78,'on-d hl tL')+big('PALILLO?',300,t11+.24,78,'on-l hd tR')+f'<div class=a id=oo style="left:480px;top:460px;width:120px;height:120px;border-radius:50%;background:{R};color:#fff;font:400 74px/108px Prata;text-align:center;z-index:4">o</div>'
 +cap('Scientific American, 13 de mayo de 2026','d','Hay expertos que dudan'),'dark','split')
sc(t11b,'zoom',im('as/surco2.jpg','890,560,540,850,1.95,1.74,1.84')+SH+f'<svg><g id=plb transform="translate(560 760)">{PAL("pal2")}</g><g id=dus2></g></svg>'+big('¿TALADRO O PALILLO?',300,0,74)+cap('Foto: Zubova et al., 2026, CC BY 4.0 · Opinión: Scientific American','d','La misma muela tiene surcos de palillo'),'dark','pick')
# ---- 8: pregunta y cierre
t12=I(12,-.05); t12b=T(12,3,-.06); t13=I(13,-.05)
sc(t12,'zoom',rays('#fff',.22,860)+disc(C,370,860)+png('nea2',540,480,600,'nq')+'<div class=fx style="background:linear-gradient(180deg,rgba(240,175,166,0) 54%,#eba79d 66%)"></div>'+f'<svg><g font-family=Prata text-anchor=middle fill="{R}"><text class=q x=190 y=640 font-size=230>?</text><text class=q x=890 y=590 font-size=280 fill="{D}">?</text><text class=q x=930 y=960 font-size=170>?</text></g></svg>'+cap(NEA,'l'),'pink','ask','l')
def card(id,x,bg,inner,lab,fg): return f'<div class=a id={id} style="left:{x}px;top:560px;width:450px;height:640px;border-radius:44px;background:{bg};box-shadow:0 30px 60px rgba(0,0,0,.4);overflow:hidden">{inner}<div style="position:absolute;left:0;right:0;bottom:34px;text-align:center;font:760 58px/1 Inter;letter-spacing:-.02em;color:{fg}">{lab}</div></div>'
sc(t12b,'up',card('cA',70,f'radial-gradient(90% 70% at 50% 40%,#d8405a,#c22f48 70%)','<div class=a id=vf style="left:225px;top:530px;width:0;height:0">'+png('perf_a1',0,-478,174,'vf1')+png('perf_a2',0,-478,180,'vf2')+'</div>','DENTISTA','#fff')+card('cB',560,f'radial-gradient(90% 70% at 50% 40%,#f9cec7,#f0afa6 75%)',f'<svg><g transform="translate(225 285)"><g id=vp transform="rotate(20)"><g transform="scale(.58)">{PAL("pal3")}</g></g></g></svg>','PALILLO',D)
 +tx('¿DENTISTA',250,t12b+.05,'on-d',84)+big('O PALILLO?',360,t12b+.22,104)+cap('Zubova et al., 2026, PLOS One, CC BY 4.0'),'dark','vs')
sc(t13,'zoom',rays(P,.12,830)+f'<img id=cor2 src=as/corona2.png style="position:absolute;left:0;top:0;transform-origin:0 0;width:1244px">'+SH2+tx('¿DENTISTA O PALILLO?',235,0,'on-d',66)
 +big('COMÉNTALO',325,t13+.08,120)+f'<svg class=pop data-pt={t13+.25:.2f} style="transform-origin:880px 640px"><path d="M800 560 h150 a40 40 0 0 1 40 40 v60 a40 40 0 0 1 -40 40 h-70 l-50 46 l6 -46 h-36 a40 40 0 0 1 -40 -40 v-60 a40 40 0 0 1 40 -40z" fill="{C}"/><g fill="{R}"><circle class=dot data-y=630 cx=825 cy=630 r=13 /><circle class=dot data-y=630 cx=875 cy=630 r=13 /><circle class=dot data-y=630 cx=925 cy=630 r=13 /></g></svg>'
 +cap('Contenido educativo. No reemplaza la consulta.<br>Voz generada con IA. Fotos: Zubova et al., 2026, CC BY 4.0'),'dark','fin')
CH=[[4,3],[3],[7,3],[5,4],[3,3,5],[7,5,6,4],[2],[3,3,4],[5],[6,4,3],[5,6],[4,5,3,3],[3,4],[4]]
for l,c in enumerate(CH): assert sum(c)==len(V[l]['w']),(l,sum(c),len(V[l]['w']))
JS=open('n.js').read().replace('ALIGN',json.dumps(V,ensure_ascii=False)).replace('CHUNKS',json.dumps(CH)).replace('TIEMPOS',json.dumps(dict(end=END,last=LAST,hb=round(float(tm(7.42)),3),q=[[round(float(tm(x)),3) for x in p] for p in ((3.28,4.6),(7.2,13.9))],ir=round(min(float(tm(3.2)),V[1]['a']-.40),3))))
open('n.html','w').write(css+H+'<div id=sub></div><div id=grain></div><script>\n'+JS+'\n</script>'); print(H.count('class="s '),'escenas')
