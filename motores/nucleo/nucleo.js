// Nucleo comum: tempo por PALAVRA, curvas, legenda karaoke, poeira. Cada motor define montar(P) e quadro(t).
const $=i=>document.getElementById(i),C=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),L=(a,b,x)=>a+(b-a)*x;
const R=(t,a,b)=>{const x=C((t-a)/(b-a));return x*x*(3-2*x)},Q=(t,a,b)=>{const x=C((t-a)/(b-a));return x<.5?16*x**5:1-Math.pow(-2*x+2,5)/2},O=(t,a,b)=>1-Math.pow(1-C((t-a)/(b-a)),4);
const T=(i,s)=>{(typeof i=='string'?$(i):i).style.transform=s},norm=s=>s.toLowerCase().normalize('NFD').replace(/[^a-z0-9]/g,'');
let P,W,CU,CENA={},EV=[],FIM;
// referencia de tempo: "S04" inicio da cena | "S04:amor" 1a ocorrencia | "S04:#3" indice | "@fim" fim da palavra | "+0.2"
function ref(r){if(typeof r=='number')return r;const m=/^(S\d\d)(?::(#?[^@+-]+?))?(@fim)?([+-][\d.]+)?$/.exec(r.trim());if(!m)throw Error('ref invalida: '+r);
 const c=CENA[m[1]];if(!c)throw Error('cena inexistente: '+r);let b;if(!m[2])b=m[3]?c.fim:c.ini;else{const ws=W.filter(w=>w.cena==m[1]);const w=m[2][0]=='#'?ws[+m[2].slice(1)]:ws.find(w=>norm(w.t)==norm(m[2]));if(!w)throw Error('palavra nao falada na cena: '+r);b=m[3]?w.fim:w.ini}return b+(m[4]?+m[4]:0)}
const ev=(t,s,g=1,p=0,d)=>EV.push({t,s,g,p,d});
function palavras(ws,t,cor,n){let h='';ws.forEach((w,i)=>{const b=ws[i+1]?Math.min(ws[i+1].ini,w.fim+.45):w.fim+.15;h+=`<span style="color:${t>=w.ini&&t<b?cor:'inherit'}">${w.t}</span>`+(n&&n.has(i)?'\n':' ')});return h.trimEnd()}
function legenda(t,o){const el=$('leg'),k=CU.findIndex(c=>t>=c.a&&t<c.b),c=CU[k];if(!c||(o.mudo||[]).some(([a,b])=>c.w[0].ini>=a-.01&&c.w[0].ini<b)){el.innerHTML='';return}
 const v=(o.verso||[]).some(([a,b])=>c.w[0].ini>=a-.01&&c.w[0].ini<b);el.className=v?'v':'';const h=palavras(c.w,t,o.cor,new Set([c.q-1]));el.innerHTML=o.chip?`<b>${h}</b>`:h;el.style.opacity=Math.min(R(t,c.a,c.a+.12),1-R(t,c.b-.1,c.b))}
const GR=[...Array(90)].map((_,i)=>({x:i*733%1080,y:i*1277%1920,z:.3+(i*37%70)/100,p:i*1.7}));
function poeira(t,c,a){const x=$('po').getContext('2d');x.clearRect(0,0,1080,1920);if(!a)return;for(const p of GR){const X=(p.x+t*16*p.z+Math.sin(t*.7+p.p)*22+2160)%1080,Y=((p.y-t*20*p.z+Math.cos(t*.5+p.p)*16)%1920+1920)%1920,r=(p.z>.85?9:2.2)*p.z;x.globalAlpha=a*(p.z>.85?.16:.6)*(.55+.45*Math.sin(t*2+p.p));const g=x.createRadialGradient(X,Y,0,X,Y,r*2);g.addColorStop(0,c);g.addColorStop(1,'transparent');x.fillStyle=g;x.fillRect(X-r*2,Y-r*2,r*4,r*4)}}
function grao(t,a){const f=Math.round(t*30);T('grao',`translate(${-(f*37%110)}px,${-(f*53%110)}px)`);$('grao').style.opacity=a}
window.iniciar=(p,tp)=>{P=p;W=tp.palavras;FIM=tp.fim;tp.cenas.forEach((c,i)=>CENA[c.id]={...c,i});CU=tp.legendas.map((c,i,a)=>({w:W.slice(c.i0,c.i1),q:c.quebra,a:W[c.i0].ini-.07,b:0}));CU.forEach((c,i)=>{const f=c.w[c.w.length-1].fim,n=CU[i+1];c.b=Math.min(f+.35,n?n.a:9e9)});montar(p);return EV};
