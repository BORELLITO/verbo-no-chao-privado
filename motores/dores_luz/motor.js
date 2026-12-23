// MOTOR DORES DA VIDA - "Uma luz". Mundo sem cor; um unico ponto dourado, SEMPRE no mesmo lugar da tela, que cresce ate amanhecer no versiculo.
const LIL='#cdb4ff';let CE=[],VS=[],SOL0,SOL1;
window.montar=p=>{const pl=$('palco');pl.innerHTML='';let i=0;
 for(const s in p.cenas){const c=p.cenas[s],k=CENA[s],d=document.createElement('div');d.className='cena';const o={c,s,d,a:k.ini,b:k.fim,i:i++};
  if(c.tipo=='figura')d.innerHTML=`<img class="f bg" src=${c.arqs.f}><div class="f sol"></div><img class=nv src=nevoa.png style="width:2700px;top:540px"><img class=fg src=${c.arqs.r}><div class="f sb" style="mix-blend-mode:multiply"></div><img class=nv2 src=nevoa.png style="width:3000px;top:860px">`;
  else if(c.tipo=='janela'){d.innerHTML=`<img class=bg src=${c.arqs.f}><img class=fg src=${c.arqs.r}>`}
  else if(c.tipo=='paisagem')d.innerHTML=`<img class=bg src=${c.arqs.f}><div class="f sol" style="mix-blend-mode:screen"></div><img class=nv src=nevoa.png style="width:2700px;top:620px">`;
  else throw Error('tipo de cena desconhecido: '+c.tipo);
  if(c.base)d.querySelector('.bg').style.maskImage='linear-gradient(#000 86%,transparent 99%)';pl.append(d);CE.push(o);if(c.verso)VS.push([ref(c.verso),k.fim]);if(o.i)ev(k.ini-.75,'sopro',.2,0,1.6)}
 const v=Object.entries(p.cenas).find(([s,c])=>c.verso);SOL0=CENA[v[0]].ini;SOL1=ref(v[1].verso)+(p.amanhecer_dur||3.4);ev(.02,'grave',.22);ev(ref(v[1].verso),'grave',.26);
 pl.insertAdjacentHTML('beforeend','<div class=luz id=lu></div><div class=som></div><div class=vg></div>');if(p.capa_texto)capa(p.capa_texto)};
// capa: mesma cena do versiculo com a luz plena; titulo ajustado para caber em 900 px
function capa(x){const d=document.createElement('div');d.className='capa';d.innerHTML=`<div class=k>${x.quadro}</div>${x.linhas.map((l,i)=>`<div class="l${i==x.linhas.length-1?' u':''}">${l}</div>`).join('')}<div class=r>${x.ref}</div>`;$('palco').append(d);const ls=[...d.querySelectorAll('.l')],m=Math.max(...ls.map(e=>e.offsetWidth)),f=Math.min(150,128*900/m);ls.forEach(e=>e.style.fontSize=f+'px')}
// forca da luz: fraca antes do verso, amanhece nele, recua um pouco e termina plena
const forca=t=>{if(P.capa_texto)return 1;const s=R(t,SOL0,SOL1),f=R(t,CE[CE.length-1].a,CE[CE.length-1].a+3);return C(s-(t>SOL1?.28*R(t,SOL1+1,SOL1+4)*(1-f):0))};
window.quadro=t=>{const [X,Y]=P.luz,S=forca(t);
 for(const o of CE){const {c,d,a,b}=o,en=o.i?R(t,a-.45,a+.35):1,fora=t>b+.4&&o.i<CE.length-1;d.style.visibility=en<=0||fora?'hidden':'visible';d.style.opacity=en;if(en<=0||fora)continue;const s=S*(1-(c.recuo||0)*(1-R(t,b-.6,b+.4))),u=C((t-a)/(b-a+.5)),g=q=>d.querySelector(q);
  const pos=(el,e,k0,k1,b0)=>{const z=L(e[k0]??1,e[k1]??1.08,u);el.style.width=1080*z*(e.larg||1)+'px';el.style.height='auto';el.style.left=(e.x??540)-1080*z*(e.larg||1)*(e.cx??.5)+'px';el.style.top=(e.y??0)-(e.cy??0)*1080*z*(e.larg||1)*e.prop+'px'};
  if(c.tipo=='figura'){pos(g('.fg'),{...c,prop:c.arqs.p},'z0','z1');T(g('.bg'),`scale(${L(1.15,1.21,u)})`);g('.bg').style.filter=`brightness(${L(.55,.78,s)}) contrast(1.12)`;g('.fg').style.filter=`brightness(${L(.85,1.35,R(t,a,a+2.4))*L(1,c.contraluz?.72:1,s)})`;
   T(g('.nv'),`translateX(${-500-(t-a)*30}px)`);T(g('.nv2'),`translateX(${-100-(t-a)*52}px)`);for(const q of ['.nv','.nv2']){g(q).style.opacity=.5;g(q).style.filter=`sepia(${s}) saturate(${1+s*2.2}) brightness(${L(.42,.95,s)})`}
   g('.sb').style.background=`radial-gradient(ellipse 720px 880px at ${L(X,540,.45)}px ${Y}px,#fff 0,#e4e0e0 46%,#6c6a78 88%)`}
  if(c.tipo=='janela'||c.tipo=='paisagem'){const e={larg:c.larg||1,x:X,y:Y,cx:c.ponto[0],cy:c.ponto[1],prop:c.arqs.p,z0:c.z0,z1:c.z1};pos(g('.bg'),e,'z0','z1');g('.bg').style.filter=`brightness(${L(.72,c.tipo=='paisagem'?1.0:.95,Math.max(s,R(t,a,a+3)*.8))}) contrast(1.18)`;if(c.tipo=='janela'){pos(g('.fg'),e,'z0','z1');g('.fg').style.opacity=.8+.07*Math.sin(t*2.1)}else T(g('.nv'),`translateX(${-500-(t-a)*30}px)`),g('.nv').style.opacity=.35}
  const so=g('.sol');if(so)so.style.background=`radial-gradient(circle at ${X}px ${Y}px,rgba(255,236,190,${L(.35,1,s)}) 0,rgba(255,190,96,${L(.22,.95,s)}) ${L(34,120,s)}px,rgba(236,140,50,${L(.05,.6,s)}) ${L(110,430,s)}px,rgba(150,80,40,${L(0,.35,s)}) ${L(240,900,s)}px,transparent ${L(400,1500,s)}px)`}
 const at=CE.filter(o=>t>=o.a-.05).pop()||CE[0],jan=CE.reduce((m,o)=>o.c.tipo=='janela'&&!o.c.halo?Math.max(m,R(t,o.a-.4,o.a+.4)*(1-R(t,o.b-.4,o.b+.3))):m,0),s=S*(1-CE.reduce((m,o)=>Math.max(m,(o.c.recuo||0)*R(t,o.a-.45,o.a+.8)*(1-R(t,o.b-.6,o.b+.4))),0)),g=L(.72,1,s),r=L(1,1.8,s),l=$('lu');l.style.left=X-900+'px';l.style.top=Y-900+'px';l.style.opacity=(1-jan)*(.94+.06*Math.sin(t*1.7));l.style.background=`radial-gradient(rgba(255,214,140,${.95*g}) 0,rgba(255,170,74,${.42*g}) ${2.2*r}%,rgba(255,140,50,${.17*g}) ${11*r}%,rgba(255,130,50,${.05*g}) ${28*r}%,transparent 60%)`;
 legenda(t,{cor:LIL,verso:VS});poeira(t,'#ffd9a0',.55);grao(t,.36)};
