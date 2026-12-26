const A=ALIGN,CH=CHUNKS,B0=.3515,BT=.53569,TM=TIEMPOS,END=TM.end,LAST=TM.last,DU=.28,HBP=.94,HB0=TM.hb;
const cl=x=>Math.max(0,Math.min(1,x)),ez=x=>1-Math.pow(1-cl(x),3),ex=x=>x>=1?1:1-Math.pow(2,-10*cl(x)),bk=x=>{x=cl(x);const c=1.9;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)},io=x=>{x=cl(x);return x*x*(3-2*x)};
const $=i=>document.getElementById(i),$$=q=>[...document.querySelectorAll(q)],sin=Math.sin,cos=Math.cos,PI=Math.PI,exp=Math.exp,abs=Math.abs,max=Math.max,min=Math.min;
const T=v=>{v=String(v);if(!v.includes(':'))return+v;const [l,i,o]=v.split(':');return A[l].w[+i][1]+(+o||0)};
const E=$$('.s');const S=E.map((e,k)=>{const a=+e.dataset.a,b=k<E.length-1?+E[k+1].dataset.a:END,N=(q,f)=>[...e.querySelectorAll(q)].map(f);
 return{e,a,b,k,f:e.dataset.f,sub:e.dataset.sub,im:N('.im',i=>[i,i.dataset.k.split(',').map(Number),i.dataset.wh.split(',').map(Number)]),w:N('.w',w=>w),pop:N('.pop',i=>[i,+i.dataset.pt]),disc:N('[data-disc]',i=>i),rot:N('.rot',i=>i)}});
window.SC=S;
const fit=()=>$$('.hl .p,.hd .p').forEach(p=>{const m=p.closest('.tL,.tR')?500:968,s=p.closest('.s'),d=s.style.display;s.style.display='block';const w=p.firstElementChild.offsetWidth;if(w>m){p.style.fontSize=parseFloat(p.style.fontSize)*m/w+'px';console.log('ajuste',p.textContent,w)}s.style.display=d});
window.ready=Promise.all([document.fonts.load('100px Prata'),document.fonts.load('700 60px Inter'),...[...document.images].map(i=>i.complete?1:new Promise(r=>{i.onload=r;i.onerror=()=>{console.log('IMG?',i.src);r()}}))]).then(fit);
// subtitulos
const subs=[];CH.forEach((c,l)=>{let i=0;c.forEach((n,j)=>{const d=document.createElement('div');d.className='ch';const W=A[l].w.slice(i,i+n);W.forEach(([x,t],q)=>{const s=document.createElement('span');s.textContent=x;d.append(s);d.append(' ')});$('sub').append(d);
 subs.push({d,W,a:W[0][1]-.07,l,sp:[...d.children],end:A[l].b});i+=n})});
subs.forEach((s,k)=>{const n=subs[k+1];s.b=n&&n.l==s.l?n.a:min(s.end+.3,n?n.a:END+1)});subs[subs.length-1].b=END+1;
const bump=(t,c,w)=>exp(-Math.pow((t-c)/w,2)),beat=t=>(t-B0)/BT;
const quiet=t=>TM.q.some(([a,b])=>t>a&&t<b);
const pulse=t=>{if(t<B0||t>LAST+1||quiet(t))return 0;const last=t>LAST-.02,q=last?(t-LAST+.02)/BT:beat(t)%1;return (last?.03:.012)*exp(-q*4.5)};
const hit=(t,t0,am,f=13)=>t<t0?0:am*exp(-(t-t0)*f*.45)*sin((t-t0)*f*2);
const hb=t=>{if(t<HB0)return 0;const q=(t-HB0)%HBP;return exp(-q*9)+(q>.26?.7*exp(-(q-.26)*9):0)};
const dash=(p,v)=>{const L=p._L||(p._L=p.getTotalLength());p.style.strokeDasharray=L;p.style.strokeDashoffset=L*(1-v);p.style.opacity=v>0?1:0};
const tf=(id,s)=>{(typeof id=='string'?$(id):id).style.transform=s},at=(id,s)=>$(id).setAttribute('transform',s);
const org=(id,o)=>{$(id).style.transformOrigin=o};
const spin=(f,b,th)=>{const c=cos(th);[[f,c>0],[b,c<=0]].forEach(([i,on])=>{const e=$(i);e.style.opacity=on?1:0;e.style.transform=`scaleX(${max(.14,abs(c))})`;e.style.filter=`brightness(${1.25-.35*abs(sin(th))}) contrast(1.05)`})};
const tw=t=>2.5*sin(2*PI*2.6*t);
const dots=(id,n,fn)=>{const g=$(id);if(!g.childNodes.length){let h='';for(let i=0;i<n;i++)h+='<circle/>';g.innerHTML=h}[...g.children].forEach(fn)};
const pv=(id,a)=>$(id).style.background=`radial-gradient(90% 62% at 50% 45%,rgba(194,47,72,0) 38%,rgba(194,47,72,${(a*.6).toFixed(3)}) 78%,rgba(150,20,45,${a.toFixed(3)}) 100%)`;
const HM=[800,925],HC=[558.9,729.6],AS=3.252,AR=74.73;
const F={
 hook(t){const u=io((t-.10)/.92),k=T('0:5')+.10,z=.80*Math.pow(2.55/.80,u)*(1+.10*cl((t-1)/2.4))*(1+.035*exp(-max(0,t-k)*7)*(t>=k)),r=AR*u,x=540+(HC[0]-622)*.8*(1-u),y=850+(HC[1]-592)*.8*(1-u)+30*u,j=hit(t,k,14,15);
  $('cor').style.transform=`translate(${x+j}px,${y}px) rotate(${r}deg) scale(${z}) translate(${-HC[0]}px,${-HC[1]}px)`;$('cor').style.opacity=1-io((u-.42)/.34);
  $('mac').style.width='2700px';$('mac').style.height='1906px';$('mac').style.transform=`translate(${x+j}px,${y}px) rotate(${r-AR}deg) scale(${z/AS}) translate(${-HM[0]}px,${-HM[1]}px)`;$('mac').style.opacity=u>.4?1:0;
  const v=cl((t-.12)/(k-.12)),n=Math.round(59000*(1-Math.pow(1-v,2.4)));$('n59').textContent=n.toLocaleString('de-DE');tf('n59',`scale(${.86+.14*v+(t>=k?.16*exp(-(t-k)*8):0)})`);$('an59').style.opacity=ez((t-k)/.1);tf('an59',`scale(${.6+.4*bk((t-k)/.3)})`);
  const q=io((t-TM.ir-.02)/.42),R=1400-1235*q;$('iris').style.background=t>TM.ir?`radial-gradient(circle at 540px 880px,rgba(26,4,11,0) ${R}px,rgba(26,4,11,.97) ${R+26}px)`:'none'},
 hom(t,a){const u=bk((t-a)/.4),k=T('2:6')-.03;org('hom','50% 100%');tf('hom',`translateY(${(1-u)*500}px) rotate(${2.2*sin(PI*beat(t))+hit(t,k,4)}deg)`);dash($('x1'),ez((t-k)/.14));dash($('x2'),ez((t-k-.11)/.14))},
 ct(t){const g=$('gl');g.setAttribute('r',90+90*hb(t));g.style.opacity=.45+.5*hb(t)},
 nerve(t,a){const u=ez((t-a)/.75);S[5].e.querySelectorAll('.nv').forEach((p,i)=>{dash(p,u);p.setAttribute('stroke-width',[50,16,6][i]*(1+.55*hb(t)+.10*sin(t*37)))});pv('pv1',.12+.55*hb(t))},
 dia(t,a){[...$('pain').children].forEach((c,i)=>{const q=(((t-HB0)/HBP+i*.33)%1);c.setAttribute('r',18+190*q);c.style.opacity=(1-q)*.95});pv('pv2',.10+.5*hb(t));
  const d=T('4:3')-.05,n=T('4:5')-.04,u=io((t-n)/.35);$('noche').style.background=`rgba(16,10,52,${.70*u})`;const b=bk((t-d)/.3),X=540-620*ex((t-n)/.45),mx=1160-620*bk((t-n)/.42);
  $('sol').innerHTML=(t>d&&t<n+.5?`<g transform="translate(${X} 215) scale(${b}) rotate(${t*40})"><circle r=66 fill="#ffd9a8"/>${[...Array(12)].map((_,i)=>`<path d="M0 -92 V-122" transform="rotate(${i*30})" stroke="#ffd9a8" stroke-width=13 stroke-linecap=round />`).join('')}</g>`:'')+(t>n?`<g transform="translate(${mx} 225) rotate(-18)"><path d="M26 -84 A88 88 0 1 0 84 40 A70 70 0 0 1 26 -84Z" fill="#fbf7f3"/></g>`:'')},
 grupo(t,a){[['n2',a+.04,0],['n1',T('5:3')-.08,-1],['n3',T('5:6')-.10,1]].forEach(([q,k,s])=>{const u=bk((t-k)/.36);org(q,'50% 90%');$(q).style.opacity=ez((t-k)/.1);tf(q,`translate(${s*(1-u)*260}px,${(1-u)*420}px) rotate(${1.6*sin(PI*beat(t)+s)}deg)`)});S[8].e.querySelectorAll('.q').forEach((e,i)=>{const k=[T('5:3'),T('5:6')][i]+.05,u=bk((t-k)/.3);e.style.opacity=ez((t-k)/.1);e.style.transformBox='fill-box';e.style.transformOrigin='50% 80%';e.style.transform=`scale(${.4+.6*u}) rotate(${10*sin(t*7+i*2)}deg)`})},
 puntas(t,a){const R=[0,-14,12,-20,17];for(let i=0;i<5;i++){const u=bk((t-a-.03-i*.075)/.38);org('pt'+i,'50% 60%');tf('pt'+i,`translateY(${(1-u)*900}px) rotate(${R[i]+(1-u)*60+3*sin(PI*beat(t)+i)}deg) scale(${1+(i?0:.05*sin(PI*beat(t)))})`)}},
 drill(t,a){const on=io((t-a-.15)/.2);tf('drl',`rotate(${33+2*sin(t*9)}deg) translateY(${-260*(1-ex((t-a)/.3))+4*sin(2*PI*5.2*t)*on}px)`);spin('pf1','pf2',tw(t));org('tb','50% 100%');tf('tb',`rotate(${.8*sin(t*61)*on}deg)`);
  dots('dus',34,(c,i)=>{const p=.55,q=((t+i*.0383)%p)/p,s=i%2?1:-1,vx=s*(60+i*47%230),vy=-(150+i*61%260);c.setAttribute('cx',540+vx*q);c.setAttribute('cy',866+vy*q+520*q*q);c.setAttribute('r',(4+i%5*2.2)*(1-q*.6));c.setAttribute('fill',['#f0afa6','#fbf7f3','#e0b48a'][i%3]);c.style.opacity=on*(1-q)})},
 macro(t,a){S[11].e.querySelectorAll('.el').forEach((e,i)=>{const u=ez((t-a-.02-i*.13)/.28);e.style.strokeDashoffset=-t*420*(i%2?-1:1);e.style.opacity=u;e.style.transformBox='fill-box';e.style.transformOrigin='50% 50%';e.style.transform=`scale(${1.5-.5*u})`});const k=T('5:21')-.02,p=t>k?exp(-(t-k)*3):0;$('pul').setAttribute('r',150+240*p);$('pul').style.opacity=.25+.75*p;pv('pv3',.75*p)},
 yes(t,a){const k=T('6:1')-.02,d=t-k,u=bk((t-a)/.3);org('tj','50% 100%');const y=d>0?-150*abs(sin(PI*min(1.5,d/.36)))*exp(-d*1.6):0;tf('tj',`translateY(${(1-u)*500+y}px) scale(${1+.06*hit(t,k,1)},${1-.06*hit(t,k,1)}) rotate(${hit(t,k,7,9)}deg)`);const c=bk((t-k-.10)/.3);$('chk').style.transformOrigin='800px 600px';tf('chk',`scale(${c})`);$('chk').style.opacity=ez((t-k-.1)/.08);dash($('chkp'),ez((t-k-.22)/.2));
  const g=$('chi');if(!g.childNodes.length){let h='';for(let i=0;i<44;i++)h+=`<rect x=-10 y=-10 width=${14+i%4*6} height=${14+i%3*7} rx=${i%3?4:12} fill="${['#f0afa6','#fbf7f3','#3b0d1b','#ffd9d2'][i%4]}"/>`;g.innerHTML=h}
  [...g.children].forEach((c,i)=>{const an=i/44*2*PI+i*.7,sp=360+i*97%560,e=d;c.style.opacity=e>0?1:0;c.setAttribute('transform',`translate(${540+cos(an)*sp*(1-exp(-max(0,e)*3.4))} ${830+sin(an)*sp*(1-exp(-max(0,e)*3.4))+380*e*e}) rotate(${e*300+i*40})`)})},
 chew(t,a){const o=.5+.5*cos(2*PI*(t-T('7:5'))/.40),u=bk((t-a)/.36),q=1-o;$('up').setAttribute('transform',`translate(${8*sin(t*8)} ${-(1-u)*700-74*q})`);tf('dn',`translate(${-6*sin(t*8)}px,${(1-u)*700+16*q}px)`);dots('mig',16,(c,i)=>{const ph=((t-T('7:5'))/.40+1000)%1,s=i%2?1:-1;c.setAttribute('cx',540+s*(70+(i*53%190)*ez(ph)+20));c.setAttribute('cy',784-(60+i*31%90)*sin(PI*ph)*.9+60*ph);c.setAttribute('r',4+i%4*2.6);c.setAttribute('fill',['#c22f48','#3b0d1b','#fbf7f3'][i%3]);c.style.opacity=t>T('7:4')?1-ph:0})},
 rim(t,a){const s=.74+.05*(t-a)+.03*pulse(t)*10,u=ez((t-a-.05)/.62);$('crw').style.transform=`translate(540px,860px) rotate(${-4+5*(t-a)}deg) scale(${s}) translate(-622px,-592px)`;dash($('rim'),u);$('rim').setAttribute('stroke-width',30+10*sin(t*14))},
 name(t,a){const d=t-a,p=.47,i=Math.floor(d/p)%4,q=(d%p)/p,s=q<.22?q/.22:q>.80?(1-q)/.20:1,k=T('8:3')-.05;for(let j=0;j<4;j++){const e=$('ld'+j);e.style.opacity=j==i?1:0;e.style.transform=`scale(${1+.08*exp(-max(0,t-k)*6)*(t>k)}) scaleX(${.12+.88*sin(s*PI/2)})`}
  $('hal').setAttribute('r',320+(t>k?260*ez((t-k)/.8):0));$('hal').style.opacity=t>k?.9*(1-cl((t-k)/.8))+.35:.35},
 paper(t,a){const k=T('9:3')-.12,u=io((t-k)/.5),v=bk((t-a)/.42),z=.74+(1.0-.74)*u+.015*(t-a),x=(-15)*(1-u)+(540-945*z)*u,y=(505+(1-v)*900)*(1-u)+(820-367*z)*u;$('pap').style.transform=`translate(${x}px,${y}px) scale(${z})`;$('h1').style.transform=`scaleX(${ez((t-k-.2)/.4)})`;$('h2').style.transform=`scaleX(${ez((t-k-.55)/.25)})`},
 find(t,a){const u=bk((t-a)/.42);org('pol','50% 50%');tf('pol',`rotate(${-3.5*u+14*(1-u)+hit(t,a+.25,1.5,8)}deg) scale(${.7+.3*u+.02*(t-a)})`);const k=a+.42;dash($('cir'),ez((t-k)/.35));$('cir').setAttribute('r',100+7*sin(t*12))},
 time(t,a,s){if(t-a>DU)s.e.style.transform=`scale(${1+.016*(t-a-DU)})`;const u=io((t-a-.12)/.75);dash($('tl'),max(.001,u));$('tk').style.opacity=.45*u;const Y=k=>1165-k*14.6;[['d59',a+.08],['d14',T('10:7')-.05],['d0',a+.35]].forEach(([q,k])=>{const e=$(q),b=bk((t-k)/.3);e.style.transformBox='fill-box';e.style.transformOrigin='50% 50%';e.style.transform=`scale(${t<k?0:b*(1+.10*sin(t*9))})`});
  const k=T('10:0'),v=cl((t-k-.1)/1.1);dash($('brk'),ez((t-k+.05)/.55));$('n40').textContent='+'+Math.round(40000*(1-Math.pow(1-v,2.2))).toLocaleString('de-DE');org('mini','50% 50%');tf('mini',`rotate(${6*sin(PI*beat(t))}deg) scale(${bk((t-a-.15)/.35)})`)},
 split(t,a){const k=T('11:8')+.26,g=io((t-k-.10)/.32),x=540*(1.0)+(1-ex((t-a)/.35))*540-140*g;$('hL').style.clipPath=`inset(0 ${1080-x}px 0 0)`;$('hR').style.clipPath=`inset(0 0 0 ${x}px)`;$('hL').style.filter=`grayscale(${g}) brightness(${1-.35*g})`;at('lin',`translate(${x-540} 0)`);
  const c=S[19].e;c.querySelectorAll('.tL,.tR').forEach(e=>{const L=e.classList.contains('tL');e.style.left=(L?x/2-270:x+(1080-x)/2-270)+'px';e.style.right='auto';e.style.width='540px';e.style.transform=`scale(${L?1-.27*g:1+.12*g})`;e.style.opacity=L?1-.45*g:1});
  $('oo').style.transform=`translateX(${x-540}px) scale(${bk((t-a-.2)/.3)})`;const pl=x/2;tf('pfL',`translate(${pl-270}px,0) rotate(${8+3*sin(t*7)}deg) scale(${1-.25*g})`);$('pfL').style.opacity=1-.35*g;spin('qf1','qf2',t<k?tw(t):.3);
  at('plR',`translate(${x+(1080-x)/2} ${865+34*sin(t*13)}) scale(${1+.15*g})`);const qq=bk((t-k)/.3);$('xL').style.opacity=ez((t-k)/.1);at('xL',`translate(${pl+92-10*g} 1070) scale(${(.4+.6*qq)*(.70-.06*g)}) rotate(${9*sin(t*7)})`)},
 pick(t,a){const u=ex((t-a)/.35);at('plb',`translate(${560+46*sin(t*15)+(1-u)*700} ${800+5*sin(t*31)}) rotate(82) scale(.86)`);dots('dus2',18,(c,i)=>{const q=((t+i*.05)%.6)/.6,s=i%2?1:-1;c.setAttribute('cx',560+s*(40+i*37%200)+s*40*q);c.setAttribute('cy',800+190*q*q-60*q);c.setAttribute('r',(4+i%4*2)*(1-q*.5));c.setAttribute('fill',['#f0afa6','#fbf7f3'][i%2]);c.style.opacity=1-q})},
 ask(t,a){const u=bk((t-a)/.38);org('nq','50% 100%');tf('nq',`translateY(${(1-u)*500}px) rotate(${2.5*sin(PI*beat(t))}deg)`);S[21].e.querySelectorAll('.q').forEach((e,i)=>{const k=T('12:1')-.10+i*.14,v=bk((t-k)/.3);e.style.opacity=ez((t-k)/.1);e.style.transformBox='fill-box';e.style.transformOrigin='50% 80%';e.style.transform=`scale(${.4+.6*v}) rotate(${12*sin(t*6+i*2)}deg)`})},
 vs(t,a){[['cA',0],['cB',1]].forEach(([q,i])=>{const u=bk((t-a-i*.10)/.38),b=beat(t),f=T(i?'12:6':'12:3'),p=t>f?.10*exp(-(t-f)*4.5):0;org(q,'50% 50%');tf(q,`translateY(${(1-u)*900-22*max(0,sin(PI*b+i*PI))}px) rotate(${(i?2.2:-2.2)+(1-u)*(i?14:-14)}deg) scale(${1+p})`)});tf('vf',`rotate(${14+3*sin(t*7)}deg)`);spin('vf1','vf2',tw(t));at('vp',`rotate(20) translate(0 ${26*sin(t*13)})`)},
 fin(t,a){const u=ez((t-a)/.9),z=1.7-.9*u,k=pulse(t);$('cor2').style.transform=`translate(540px,850px) rotate(${26*(1-u)}deg) scale(${z*(1+k)}) translate(-622px,-592px)`;S[23].e.querySelectorAll('.dot').forEach((d,j)=>d.setAttribute('cy',+d.dataset.y-13*max(0,sin((t-a)*10-j*.9))))}
};
window.seek=t=>{const P=pulse(t);let mode='d';
 for(const s of S){const on=t>=s.a&&t<s.b+DU+.02&&t<=END+.1;s.e.style.display=on?'block':'none';if(!on)continue;
 if(t>=s.a+.06||s.k==0)mode=s.sub;
 const q=(t-s.a)/DU,v=ex(q),m=s.e.dataset.in,blur=(1-v)*16;let tr='',fl='';
 if(q<1){if(m=='up')tr=`translateY(${(1-v)*1920}px)`;if(m=='left')tr=`translateX(${(1-v)*1080}px)`;if(m=='zoom')tr=`scale(${1+(1-v)*.35})`;if(m!='cut'&&blur>.4)fl=`blur(${blur}px)`}
 s.e.style.transform=tr;s.e.style.filter=fl;s.e.style.opacity=m=='zoom'?min(1,.25+q*3):1;
 const p=cl((t-s.a)/(s.b+DU-s.a));
 for(const [i,k,wh] of s.im){if(i.id=='mac')continue;const u=ex((t-s.a)/.5);let z=(k[4]+(k[5]-k[4])*u+(k[6]-k[5])*p)*(1+P);const [W,H]=wh,free=i.dataset.free;if(!free)z=max(z,1080/W,1920/H);
  let x=k[2]-k[0]*z,y=k[3]-k[1]*z;if(!free){x=min(0,max(1080-W*z,x));y=min(0,max(1920-H*z,y))}
  i.style.transform=`translate(${x}px,${y}px) scale(${z})`;i.style.width=W+'px';i.style.height=H+'px'}
 for(const d of s.disc)d.style.transform=`scale(${.7+.3*bk((t-s.a)/.45)+P*2})`;for(const r of s.rot)r.setAttribute('transform',`rotate(${(t-s.a)*16})`);
 for(const w of s.w){const t0=+w.dataset.t;if(t0<=0){w.style.opacity=1;continue}const h=w.closest('.hl,.hd'),o=ez((t-t0)/.12),u=bk((t-t0)/.28);w.style.opacity=o;w.style.transform=`translateY(${(1-u)*(h?40:26)}px) scale(${(h?.72:.84)+(h?.28:.16)*u})`}
 for(const [e,t0] of s.pop){const u=bk((t-t0)/.34);e.style.opacity=ez((t-t0)/.12);e.style.transform=`scale(${.5+.5*u})`}
 if(F[s.f])F[s.f](t,s.a,s)}
 for(const s of subs){const on=t>=s.a&&t<s.b;s.d.style.display=on?'block':'none';if(!on)continue;s.d.className='ch '+mode;const u=bk((t-s.a)/.22);s.d.style.transform=`translateY(${(1-u)*24}px) scale(${.92+.08*u})`;let k=-1;s.W.forEach((w,i)=>{if(t>=w[1]-.05)k=i});if(t>s.end+.12&&s.W[s.W.length-1][1]<s.end)k=-1,s.sp.forEach(x=>{x.className='';x.style.opacity=1});else s.sp.forEach((x,i)=>{x.className=i==k?'on':'';x.style.opacity=i<=k?1:.42})}
 const g=Math.floor(t*12);$('grain').style.backgroundPosition=`${(g*197)%640}px ${(g*331)%640}px`};
