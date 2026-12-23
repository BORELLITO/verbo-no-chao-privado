// MOTOR FORA DO CONTEXTO - "Mesa de investigacao". Pecas a 12 quadros/s; camera a 30. Uma ESTACAO da mesa por ideia; voltar a uma estacao = virada.
const PX=1560,PY=2060,LAR='#d9480f';let EL=[],ES={},CAM=[],MUDO=[];
const h12=t=>Math.floor(t*12)/12,jit=(t,n)=>Math.sin(Math.floor(t*6)*12.9+n*7)*.35;
function caneta(forma,b,s){const {x,y,w,h}=b,r=(n,k)=>Math.sin(n*91.7+s*13.1)*k;
 if(forma=='circulo'){const X=x-22,Y=y-14,A=w+44,B=h+28;return [`M${X+18} ${Y+B*.62}C${X-12} ${Y+4} ${X+A*.3} ${Y-10} ${X+A*.52} ${Y-6}C${X+A*.9} ${Y} ${X+A+22} ${Y+B*.42} ${X+A-14} ${Y+B*.78}C${X+A*.8} ${Y+B+16} ${X+A*.24} ${Y+B+14} ${X+34} ${Y+B*.9}C${X-14} ${Y+B*.72} ${X+6} ${Y+B*.3} ${X+A*.16} ${Y+B*.1}`]}
 if(forma=='risco')return [`M${x-14} ${y+h*.6+r(1,6)}C${x+w*.3} ${y+h*.42+r(2,6)} ${x+w*.62} ${y+h*.56} ${x+w+14} ${y+h*.36+r(3,6)}`];
 if(forma=='sublinhado')return [`M${x+20} ${y+h+4}C${x+w*.35} ${y+h-8} ${x+w*.65} ${y+h+14} ${x+w-14} ${y+h-2}`];
 if(forma=='x')return [`M${x} ${y}C${x+w*.4} ${y+h*.35} ${x+w*.7} ${y+h*.7} ${x+w} ${y+h}`,`M${x+w} ${y}C${x+w*.6} ${y+h*.4} ${x+w*.3} ${y+h*.7} ${x} ${y+h}`];
 throw Error('caneta: forma desconhecida '+forma)}
function seta(a,b){const mx=(a[0]+b[0])/2+(b[1]-a[1])*.25,my=(a[1]+b[1])/2-(b[0]-a[0])*.25,an=Math.atan2(b[1]-my,b[0]-mx),q=(d)=>`${b[0]-46*Math.cos(an+d)} ${b[1]-46*Math.sin(an+d)}`;return [`M${a[0]} ${a[1]}Q${mx} ${my} ${b[0]} ${b[1]}`,`M${q(.55)}L${b[0]} ${b[1]}L${q(-.55)}`]}
window.montar=p=>{$('palco').innerHTML='<div id=cam><div id=w></div></div><div class=vf></div>';const w=$('w');const pos=Object.values(p.estacoes),mc=Math.max(...pos.map(q=>q[0]))+1,mr=Math.max(...pos.map(q=>q[1]))+1;
 const ch=document.createElement('div');ch.className='chao';ch.style=`left:-1200px;top:-1200px;width:${mc*PX+2400}px;height:${mr*PY+2400}px`;w.append(ch);
 for(const k in p.estacoes){const d=document.createElement('div');d.style=`left:${p.estacoes[k][0]*PX}px;top:${p.estacoes[k][1]*PY}px;width:1080px;height:1920px`;w.append(d);const s=document.createElementNS('http://www.w3.org/2000/svg','svg');s.setAttribute('width',1080);s.setAttribute('height',1920);s.style='left:0;top:0;overflow:visible;z-index:50';s.setAttribute('fill','none');s.setAttribute('stroke','#d8301c');s.setAttribute('stroke-linecap','round');d.append(s);ES[k]={d,s,box:{}}}
 let z=1;for(const sc in p.cenas){const c=p.cenas[sc],E=ES[c.estacao];(c.sem_legenda||[]).forEach(m=>MUDO.push([ref(m[0]),ref(m[1])+.02]));
  for(const e of c.elementos||[]){const a=ref(e.em??sc),o={e,a,sai:e.sai?ref(e.sai):1e9,n:EL.length,E};
   if(e.e=='caneta'){let ps=[];if(e.forma=='seta')ps=seta(e.de,e.ate);else for(const id of [].concat(e.alvo)){const b=E.box[id];if(!b)throw Error(sc+': alvo da caneta nao existe: '+id);ps.push(...caneta(e.forma,b,ps.length+o.n))}
    o.p=ps.map(d=>{const q=document.createElementNS('http://www.w3.org/2000/svg','path');q.setAttribute('d',d);q.setAttribute('stroke-width',e.forma=='risco'?14:12);E.s.append(q);const l=q.getTotalLength();q.style.strokeDasharray=l;return [q,l]});o.dur=e.dur||.28*ps.length+.45;ev(a,'caneta',.13,0,o.dur)}
   else{const d=document.createElement('div');d.className='sb '+e.e;const H=e.h;d.style=`left:${e.x}px;top:${e.y}px;width:${e.w}px;${H?`height:${H}px;`:''}transform-origin:50% 60%;z-index:${e.z||z++}`;
    if(e.e=='recorte')d.innerHTML=`<img src=${e.arq} style="width:100%">`;else if(e.e=='foto')d.innerHTML=`<img src=${e.arq}><i></i>`;else if(e.e=='etiqueta'){d.className='sb etq';d.style.width='auto';d.style.height='auto';d.textContent=e.texto}
    else if(e.e=='tira')d.innerHTML=`<img src=${e.arq} style="width:100%;height:100%"><div class=tx style="font-size:${e.fs}px">${e.texto}</div>`;
    else if(e.e=='pagina'){d.className='sb pag';d.innerHTML=`<img src=${e.arq} style="width:100%"><div class=r>${e.ref}</div><div class=v></div>`;o.ws=W.filter(q=>q.cena==e.cena).slice(e.apos||0);let k=-1;o.qb=new Set(e.linhas.map(n=>k+=n));o.ra=ref(e.ref_em||sc);o.ma=ref(e.marca_em);MUDO.push([o.ws[0].ini-.02,o.ws[o.ws.length-1].fim])}
    else throw Error('elemento desconhecido: '+e.e);
    E.d.append(d);o.d=d;E.box[e.id||'_'+o.n]={x:e.x+16,y:e.y+20,w:e.w-32,h:(H||0)-40};if(a>.02||e.e=='tira')ev(a,'papel',e.cor=='laranja'?.62:e.e=='tira'?.36:.28,e.x+e.w/2>560?.4:-.4);if(e.cor=='laranja')ev(a+.02,'grave',.22);if(e.desce){o.da=ref(e.desce.em);const b=E.box[e.id];o.dy=e.desce.dy;b.y+=0}}
   EL.push(o)}
  const t0=CENA[sc].ini,q=c.camera||{},prev=CAM[CAM.length-1],mesma=prev&&prev.k==c.estacao;CAM.push({t:t0,k:c.estacao,z:q.zoom||[1,1.05],rz:q.giro??(CENA[sc].i%2?1:-1),mesma,foco:(q.foco||[]).map(f=>({...f,a:ref(f.em)}))});if(prev&&!mesma)ev(t0-.42,'voo',.3,0,.8)}};
function vista(t){let i=0;while(i<CAM.length-1&&t>=CAM[i+1].t-.36)i++;const v=k=>{const c=CAM[k],n=CAM[k+1],f=C((t-c.t)/((n?n.t:FIM)-c.t+.01)),[a,b]=p2(c.k);let z=L(c.z[0],c.z[1],f),dx=0,dy=0;for(const q of c.foco){const e=R(t,q.a,q.a+(q.dur||.8));dx=L(dx,q.x-540,e);dy=L(dy,q.y-830,e);z=L(z,q.z,e)}return {x:a+540+dx,y:b+838+dy,z,rx:L(4,0,O(f,0,.6)),rz:c.rz*L(1.5,-.3,f)}};
 const p2=k=>{const e=P.estacoes[k];return[e[0]*PX,e[1]*PY]};const B=v(i);if(!i)return{...B,b:0};const e=Q(t,CAM[i].t-.36,CAM[i].t+.3);if(e>=1)return{...B,b:0};const A=v(i-1),far=!CAM[i].mesma,m={b:far?Math.sin(Math.PI*e)**2*12:0};for(const k of ['x','y','z','rx','rz'])m[k]=L(A[k],B[k],e);if(far)m.z*=1-.2*Math.sin(Math.PI*e);return m}
window.quadro=t=>{const h=h12(t);for(const o of EL){const {e,a}=o;if(o.p){const n=o.p.length;o.p.forEach(([q,l],i)=>{const k=C((h-a)/o.dur*n-i);q.style.strokeDashoffset=l*(1-k);q.style.opacity=k<=0?0:1-C((h-o.sai)*8)});continue}
  const D={esq:[-900,0],dir:[900,0],baixo:[0,700],cima:[0,-700]}[e.de||(o.n%2?'dir':'esq')],k=a<=.02&&e.e!='tira'?1:O(h,a,a+.34),r=(e.rot||0),q=1-k;let x=D[0]*q,y=D[1]*q,rr=r+q*(r||2)*4+jit(t,o.n)*(e.e=='tira'?1:.6),op=h<a-1e-6?0:1;
  if(o.da!=null)y+=o.dy*O(h,o.da,o.da+.35);if(h>=o.sai){const u=C((h-o.sai)/.6),s=o.n%2?5:-5;x+=s*18*u;y+=1150*u*u;rr+=s*u*5;op*=1-C((u-.7)*4)}
  T(o.d,`translate(${x}px,${y}px) rotate(${rr}deg) scale(${1+q*.4})`);o.d.style.opacity=op;
  if(o.ws){o.d.querySelector('.r').style.opacity=O(h,o.ra,o.ra+.3);let s=palavras(o.ws,t,LAR,o.qb);if(e.marca){const [i,j]=e.marca,sp=s.split(/(?<=<\/span>)/);sp[i]=sp[i].replace('<span',`<span class=mk><span`);sp[j]+='</span>';s=sp.join('').replace('class=mk',`style="background:linear-gradient(#ffb44c,#ffb44c) no-repeat 0 70%/${O(h,o.ma,o.ma+.5)*100}% 74%;padding:0 12px;margin:0 -12px"`)}o.d.querySelector('.v').innerHTML=s}}
 const c=vista(t);$('w').style.transformOrigin=`${c.x}px ${c.y}px`;T('w',`translate(${540-c.x}px,${830-c.y}px) rotateX(${c.rx}deg) rotateZ(${c.rz}deg) scale(${c.z})`);$('cam').style.filter=c.b>.4?`blur(${c.b}px)`:'none';
 legenda(t,{cor:LAR,chip:1,mudo:MUDO});poeira(t,'#fff',0);grao(t,.14)};
