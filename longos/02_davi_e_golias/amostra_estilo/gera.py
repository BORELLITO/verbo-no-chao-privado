from playwright.sync_api import sync_playwright
import os
def pedras(n):return '<div class=ps>'+''.join(f'<img src=pedra{i}.png class="{"on" if i<=n else ""}">' for i in range(1,6))+'</div>'
CSS='''@font-face{font-family:P;src:url(PlayfairDisplay-Bold.woff2)}@font-face{font-family:L;src:url(Lora-Variable.ttf);font-weight:400 700}@font-face{font-family:A;src:url(AtkinsonHyperlegibleNext-Bold.ttf)}
*{margin:0;box-sizing:border-box}body{width:1920px;height:1080px;overflow:hidden;position:relative;background:#0b0c0f;color:#fff;font-family:A}
.f{position:absolute;inset:0;background-size:cover}.lg{position:absolute;right:56px;top:44px;width:128px;border-radius:50%;clip-path:circle(47.5%);filter:drop-shadow(0 2px 10px #000a)}
.c{position:absolute;left:0;right:0;bottom:62px;text-align:center;font-size:62px;line-height:1.18;text-shadow:0 0 4px #000,0 3px 14px #000,0 0 40px #000c}
.ps{position:absolute;left:64px;top:52px;display:flex;gap:16px}.ps img{width:74px;opacity:.28;filter:grayscale(1) brightness(.55)}.ps img.on{opacity:1;filter:drop-shadow(0 6px 10px #0009)}
h1{font-family:P;font-weight:700;line-height:1.02;letter-spacing:-.01em;position:absolute}.cr{position:absolute;font-size:25px;opacity:.85;text-shadow:0 1px 8px #000}'''
F={
'1_abertura':'''<div class=f style="background:#15130f"></div><img src=fetti.jpg style="position:absolute;right:-60px;top:-130px;height:1330px;-webkit-mask-image:linear-gradient(90deg,transparent,#000 34%)"><div class=f style="background:linear-gradient(90deg,#15130f 22%,#15130f00 62%),linear-gradient(0deg,#0b0c0fe8,#0b0c0f00 34%)"></div>
<h1 style="left:96px;top:290px;font-size:158px">Quem<br>matou<br>Golias?</h1><div class=c>Um versículo parece dizer<br>que foi outro homem</div>''',
'2_vale':'''<div class=f style="background-image:url(ela.jpg);background-position:50% 55%;filter:saturate(.82) contrast(1.08) brightness(.86) sepia(.12)"></div><div class=f style="background:linear-gradient(0deg,#0b0c0fd0,#0b0c0f00 36%),linear-gradient(180deg,#0b0c0f70,#0b0c0f00 30%)"></div>
<h1 style="left:96px;top:120px;font-size:150px;text-shadow:0 4px 30px #0008">Vale de Elá</h1><div class=cr style="left:104px;top:296px;font-size:34px">Foto atual do lugar, em Israel</div><div class=c>Os filisteus num monte. Israel no outro.<br>O vale no meio</div>''',
'3_altura':'''<div class=f style="background:radial-gradient(circle at 62% 45%,#3b4149,#1a1d22 75%)"></div>'''+pedras(2)+'''
<h1 style="left:96px;top:215px;font-size:120px">A altura<br>de Golias</h1>
<div style="position:absolute;left:660px;right:90px;top:880px;height:3px;background:#fff8"></div>
<svg style="position:absolute;left:716px;top:515px" width=137 height=365 viewBox="0 0 150 401"><g fill="#aeb6bf"><ellipse cx=75 cy=29 rx=23 ry=29 /><path d="M64 54h22v16c28 4 38 12 41 36l9 100c1 13-13 14-15 2L108 118l-3 90 7 178c0 9 8 8 9 15H84l-8-170h-2l-8 170H29c1-7 9-6 9-15l7-178-3-90-13 90c-2 12-16 11-15-2l9-100c3-24 13-32 41-36z"/></g></svg>
<img src=golias.png id=g1><img src=golias.png id=g2>
<div class=lb style="left:785px;top:452px">1,70 m</div><div class=lb style="left:1105px;top:322px">2,06 m</div><div class=lb style="left:1530px;top:98px">2,97 m</div>
<style>.lb{position:absolute;transform:translateX(-50%);font-size:46px}#g1,#g2{position:absolute}.lb2{position:absolute;transform:translateX(-50%);font-size:31px;color:#d9dee4;top:896px;white-space:nowrap}.c{bottom:32px}</style>
<div class=lb2 style="left:785px">pessoa hoje</div><div class=lb2 style="left:1105px">manuscrito do Mar Morto</div><div class=lb2 style="left:1530px">texto hebraico tradicional</div>
<script>for(const [i,h,x] of [['g1',442,1090],['g2',637,1500]]){const g=document.getElementById(i);const u=h/468;g.style.height=548*u+'px';g.style.top=(880-536*u)+'px';g.style.left=(x-(606-428)*u)+'px'}</script><div class=c style="font-size:54px">Quase três metros, ou pouco mais de dois?</div>''',
'4_armadura':'''<div class=f style="background:#17191b"></div><img src=elmo.jpg style="position:absolute;right:-60px;top:-190px;width:1330px;filter:contrast(1.15) brightness(.88);-webkit-mask-image:linear-gradient(90deg,transparent 2%,#000 34%)"><div class=f style="background:linear-gradient(0deg,#0b0c0fe0,#0b0c0f00 36%)"></div>'''+pedras(3)+'''
<img src=pedra3.png style="position:absolute;left:84px;top:225px;width:215px;filter:drop-shadow(0 26px 22px #000b)"><h1 style="left:96px;top:470px;font-size:124px">A armadura<br>de Saul</h1><div class=cr style="right:60px;bottom:26px">Elmo grego antigo, imagem ilustrativa</div><div class=c>“Nunca tinha usado aquilo”</div>''',
'5_a_pedra':'''<img src=fugel.jpg style="position:absolute;left:-190px;top:-12px;filter:contrast(1.08) saturate(1.1)"><div class=f style="background:radial-gradient(ellipse at 50% 42%,#0000 48%,#0b0c0fb0 100%),linear-gradient(0deg,#0b0c0fd8,#0b0c0f00 32%)"></div>'''+pedras(4)+'''<div class=c>E Davi não espera.<br>Ele corre na direção dele</div>''',
'6_dois_versiculos':'''<div class=f style="background-image:url(isa.jpg);filter:brightness(.34) contrast(1.1) blur(1.5px)"></div><div class=f style="background:radial-gradient(#0b0c0f40,#0b0c0fc0)"></div>'''+pedras(5)+'''
<style>.v{position:absolute;top:300px;width:760px}.v b{font:600 38px L;color:#e2c891;display:block;margin-bottom:26px}.v p{font:600 82px/1.16 L}.v i{font-style:normal;background:#e2b64c;color:#17130a;padding:0 14px;border-radius:6px}</style>
<div class=v style="left:120px"><b>2 Samuel 21:19, texto hebraico</b><p>Elanã matou Golias</p></div><div style="position:absolute;left:955px;top:300px;width:3px;height:330px;background:#fff5"></div><div class=v style="left:1040px"><b>1 Crônicas 20:5</b><p>Elanã matou Lami, <i>irmão</i> de Golias</p></div><div class=c>Um copista pode ter trocado<br>uma palavra pela outra</div>'''}
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome');g=b.new_page(viewport={'width':1920,'height':1080})
    os.makedirs('out',exist_ok=True)
    for k,h in F.items():
        open('t.html','w').write(f'<meta charset=utf-8><style>{CSS}</style>{h}<img class=lg src=logo.png>');g.goto('file:///home/claude/longo2/t.html');g.evaluate('document.fonts.ready');g.wait_for_timeout(300);g.screenshot(path=f'out/{k}.png')
