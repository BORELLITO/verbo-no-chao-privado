// MOTOR HISTORIAS DA BIBLIA - "Dentro da pintura". Cor plena; luz abre no rosto; titulo atras da figura; a camera atravessa a figura e entra na proxima cena; foco troca de personagem.
let CE=[],VS=[];const OURO='#f3cf8e';
window.montar=p=>{const pl=$('palco');pl.innerHTML='';const ks=Object.keys(p.cenas);
 ks.forEach((s,i)=>{const c=p.cenas[s],k=CENA[s],d=document.createElement('div');d.className='cena';d.style.zIndex=100-i;const tr=c.saida||'fusao';if(!['fusao','atravessar','vela'].includes(tr))throw Error('saida desconhecida: '+tr);
  if(!['revelar','foco','passeio'].includes(c.tipo))throw Error('tipo de cena desconhecido: '+c.tipo);if(tr=='atravessar'&&!c.frente)throw Error(s+': atravessar exige frente (figura recortada)');
  d.innerHTML=`<img class=bg src=${c.arqs.f}>`+(c.titulo?`<div class=tit style="top:335px;font-size:${c.corpo||350}px;line-height:1">${c.titulo}</div>`:'')+(c.frente?`<img class=fg src=${c.arqs.r}>`:'')+(c.tipo=='revelar'?'<div class="f lz"></div>':'')+(c.fogo?'<div class=fogo></div>':'');
  pl.append(d);CE.push({c,s,d,i,a:i?k.ini:0,b:k.fim,tr,n:ks.length});if(c.verso)VS.push([ref(c.verso),k.fim]);if(tr=='atravessar'){ev(k.fim-1.2,'voo',.5,0,1.7);ev(k.fim+.15,'grave',.5)}else if(i)ev(k.ini-.7,'sopro',.16,0,1.4);if(c.galo)ev(ref(c.galo),'galo',c.galo_vol||.5);if(c.fogo)ev(k.ini,'fogo',.22,0,k.fim-k.ini);
  (c.harpa||[]).forEach((m,j)=>ev(k.ini+.5+j*.3,'harpa',.3,((j%5)-2)*.2,440*2**((m-69)/12)))});
 ev(.02,'grave',.55);pl.insertAdjacentHTML('beforeend','<div class=som style="z-index:200"></div><div class=vg style="z-index:201"></div><div class="f" id=ve style="z-index:150"></div><div class=sel id=sel style="z-index:202">HISTÓRIAS DA BÍBLIA</div><div class=pas id=pas style="z-index:202"></div>');$('pas').textContent=p.passagem||'';if(p.capa_texto)capa(p.capa_texto)};
// capa: rosto do episodio com o nome atras e o titulo embaixo, ajustado para caber em 900 px
function capa(x){const d=document.createElement('div');d.className='capa';d.innerHTML=`<div class=k>${x.quadro}</div>${x.linhas.map(l=>`<div class=l>${l}</div>`).join('')}<div class=r>${x.ref}</div>`;$('palco').append(d);$('sel').style.display='none';const ls=[...d.querySelectorAll('.l')],m=Math.max(...ls.map(e=>e.offsetWidth)),f=Math.min(140,120*900/m);ls.forEach(e=>e.style.fontSize=f+'px')}
// pontos: [x,y,z] = ponto da pintura (0..1) no centro da tela e ampliacao sobre "cobrir a tela"
const cobre=c=>Math.max(1080/c.arqs.w,1330/c.arqs.h);
function por(el,c,x,y,z,sx,sy){const s=cobre(c)*z,w=c.arqs.w*s,h=c.arqs.h*s;let l=sx-x*w,t=sy-y*h;l=C(l,1080-w,0);t=C(t,Math.min(0,1330-h),0);el.style.width=w+'px';el.style.height=h+'px';el.style.left=l+'px';el.style.top=t+'px'}
window.quadro=t=>{const fl=1+.05*Math.sin(t*9)+.04*Math.sin(t*5.3);
 for(const o of CE){const {c,d,a,b,i}=o,ult=i==o.n-1,at=o.tr=='atravessar',ini=i?a-({atravessar:.9,vela:.02}[CE[i-1].tr]??.5):0,fim=b+(at?.35:o.tr=='vela'?0:.5);const vis=t>=ini-.02&&(ult||t<=fim);d.style.visibility=vis?'visible':'hidden';if(!vis)continue;const g=q=>d.querySelector(q),u=C((t-ini)/(b-ini)),e=R(t,a,b);
  const z=at?Math.pow(R(t,b-1.0,b+.35),1.7):0,pt=c.pontos,n=pt.length-1,w=e*n,k=Math.min(n-1,Math.floor(w)),f0=n?w-k:0,f=c.suave?f0*f0*(3-2*f0):f0,A=pt[Math.max(0,k)],B=pt[Math.max(0,k)+(n?1:0)],q=j=>L(A[j],B[j],n?f:0);
  d.style.opacity=at||o.tr=='vela'?1:ult?1:1-R(t,b-.35,b+.5);const vem=i&&CE[i-1].tr=='atravessar'?L(1.35,1,R(t,ini,a+1.1)):1;
  por(g('.bg'),c,q(0),q(1),q(2)*vem*(1+z*1.2)*L(1,1.05,u),c.sx||540,c.sy||620);const F=g('.fg');
  if(F){const r=c.frente,m=L(r.z0??1,r.z1??1.1,e)*(1+z*7),s=cobre(c)*q(2)*m*vem;const ax=(r.ancora||A)[0],ay=(r.ancora||A)[1],sx=L(L(r.x0??540,r.x1??r.x0??540,e),r.passa??1080,z),sy=L(L(r.y0??620,r.y1??r.y0??620,e),900,z);F.style.width=c.arqs.w*s+'px';F.style.height=c.arqs.h*s+'px';F.style.left=sx-ax*c.arqs.w*s+'px';F.style.top=sy-ay*c.arqs.h*s+'px';
   let bf=z*22,bb=0,lf=1-z*.4,lb=1;if(c.foco){const h=R(t,ref(c.foco),ref(c.foco)+1.3);bf+=h*9;lf*=1-h*.35;bb=(1-h)*7;lb=L(.55,.97,h)}F.style.filter=`blur(${bf}px) brightness(${lf})`;g('.bg').style.filter=`blur(${bb}px) brightness(${lb*(c.fogo?fl:1)})`;F.style.opacity=1-R(t,b-.1,b+.32)*(at?1:0);if(at)g('.bg').style.opacity=1-R(t,b-.6,b)}
  const tt=g('.tit');if(tt){T(tt,`translateY(${L(30,-14,u)}px) scale(${L(.98,1.05,u)*(1+z*1.6)})`);tt.style.opacity=R(t,.9,2)*(1-R(t,b-.9,b-.3))}
  const lz=g('.lz');if(lz){const r=R(t,-1.3,2.6);lz.style.background=`radial-gradient(circle at ${L(38,50,r)}% ${L(46,49,r)}%,#0000 0,#0000 ${L(1,44,r)}%,rgba(0,0,0,${L(1,.2,r)}) ${L(13,95,r)}%)`;lz.style.opacity=1-R(t,b-1,b-.4)}
  const fg=g('.fogo');if(fg)fg.style.opacity=(+c.fogo<1?c.fogo:.7)*fl*R(t,ini,a+1)}
 const kv=CE.reduce((m,o)=>o.tr=='vela'&&o.i<o.n-1?Math.max(m,R(t,o.b-.7,o.b-.05)*(1-R(t,o.b+.08,o.b+1))):m,0);$('ve').style.background=kv>0?`radial-gradient(circle at 50% 32%,#0000 ${L(95,-8,kv)}%,#070302 ${L(140,0,kv)}%)`:'none';
 const p0=CE[0];$('sel').style.opacity=R(t,.3,1)*(1-R(t,Math.min(p0.b-.6,ref(P.selo_ate||p0.b-.6)),Math.min(p0.b-.2,ref(P.selo_ate||p0.b-.6)+.4)));const pa=P.passagem_em?ref(P.passagem_em):1e9;$('pas').style.opacity=R(t,pa,pa+.6)*(1-R(t,pa+3.4,pa+4));
 legenda(t,{cor:OURO,verso:VS,mudo:P.selo_ate?[[0,ref(P.selo_ate)]]:[]});poeira(t,'#ffcf8a',.7*R(t,.6,2.5));grao(t,.34)};
