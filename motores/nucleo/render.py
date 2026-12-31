"""Nucleo: liga plano do episodio + tempos reais das palavras ao motor do quadro e gera o video mudo e os efeitos sonoros.
  python -m motores.nucleo.render <plano.json> <palavras.json> <saida> [previa]     (previa = so quadros parados)
O motor e escolhido por plano["motor"]; cada motor vive isolado na propria pasta."""
import copy, importlib, json, os, shutil, subprocess, sys, tempfile
from pathlib import Path
NUC = Path(__file__).resolve().parent; RAIZ = NUC.parents[1]
MOTORES = ("fora_mesa", "dores_luz", "historias_pintura")


def _html(escuro):
    return (f"<!doctype html><meta charset=utf8><link rel=stylesheet href=nucleo.css><link rel=stylesheet href=motor.css><div id=palco></div><div id=leg></div>"
            f"<canvas id=po width=1080 height=1920></canvas><img id=grao src=grao.png>{"<div id=lgs></div>" if escuro else ""}<img id=logo src=logo.png><script src=nucleo.js></script><script src=motor.js></script>")


def _chrome():
    for c in ("google-chrome", "google-chrome-stable", "chromium"):
        if shutil.which(c): return shutil.which(c)
    raise RuntimeError("Chrome nao encontrado")


def _chave(plano, obra_path):
    """Identidade do preparo: plano + arquivo de cada obra + codigo do motor e do nucleo + versoes. Mudou qualquer um, prepara de novo."""
    import hashlib
    h = hashlib.sha256(json.dumps(plano, sort_keys=True, ensure_ascii=False).encode()); obras = set()
    def ver(x):
        if isinstance(x, dict): obras.update([x["obra"]] if isinstance(x.get("obra"), str) else []); [ver(v) for v in x.values()]
        elif isinstance(x, list): [ver(v) for v in x]
    ver({k: v for k, v in plano.items() if k != "obras"})
    for o in sorted(obras): h.update(o.encode() + hashlib.sha256(Path(obra_path(o)).read_bytes()).digest())
    for p in (NUC, RAIZ / "motores" / plano["motor"]):
        for f in sorted(p.iterdir()):
            if f.is_file() and f.suffix not in (".md", ".pyc") and f.name != "trava.json": h.update(f.name.encode() + f.read_bytes())
    for f in ("assets/vnc_logo.png", "contracts/pip_versoes.txt", "motores/travas.py"): h.update((RAIZ / f).read_bytes())
    return h.hexdigest()[:24]


def montar(plano, obra_path, d, validar=True):
    """Prepara a pasta do motor. Com VNC_CACHE_MOTOR, o preparo identico (recortes, fundos, papeis) e copiado em vez de refeito."""
    base = os.environ.get("VNC_CACHE_MOTOR")
    if not base: return _montar(plano, obra_path, d, validar)
    from motores import travas
    erros = travas.validar(plano)
    if erros and validar: raise SystemExit("VNC_MOTOR_TRAVA " + " | ".join(erros))
    k = _chave(plano, obra_path); c = Path(base) / k
    if not (c / "plano.json").exists():
        t = Path(tempfile.mkdtemp(prefix="novo_", dir=(Path(base).mkdir(parents=True, exist_ok=True) or base))); _montar(plano, obra_path, t, False); t.rename(c); print("VNC_CACHE_MOTOR novo", k)
    else: print("VNC_CACHE_MOTOR reaproveitado", k)
    shutil.copytree(c, d, dirs_exist_ok=True); return json.loads((d / "plano.json").read_text(encoding="utf8"))


def _montar(plano, obra_path, d, validar=True):
    from motores.nucleo import arte
    from motores import travas
    m = plano["motor"]; assert m in MOTORES, f"motor desconhecido: {m}"
    erros = travas.validar(plano)
    if erros and validar: raise SystemExit("VNC_MOTOR_TRAVA " + " | ".join(erros))
    d.mkdir(parents=True, exist_ok=True); arte.comuns(d); plano = importlib.import_module(f"motores.{m}.preparo").preparar(copy.deepcopy(plano), obra_path, d)
    for f in NUC.iterdir():
        if f.suffix in (".css", ".js", ".ttf", ".woff2"): shutil.copy(f, d)
    for f in ("motor.js", "motor.css"): shutil.copy(RAIZ / "motores" / m / f, d)
    from PIL import Image; import numpy as np
    lg = Image.open(RAIZ / "assets/vnc_logo.png").convert("RGBA")
    if travas.fundo_escuro(plano): a = np.asarray(lg).copy(); a[a[..., :3].max(2) < 110, :3] = (236, 232, 250); lg = Image.fromarray(a)
    n = round(lg.width * .1); c = Image.new("RGBA", (lg.width + 2 * n,) * 2); c.alpha_composite(lg, (n, n)); c.convert("RGBa").resize((226, 226), Image.LANCZOS).convert("RGBA").save(d / "logo.png")
    (d / "index.html").write_text(_html(travas.fundo_escuro(plano)), encoding="utf8"); (d / "plano.json").write_text(json.dumps(plano, ensure_ascii=False), encoding="utf8"); return plano


class Pagina:
    def __init__(s, d, plano, tempos):
        from playwright.sync_api import sync_playwright
        s.pw = sync_playwright().start(); s.b = s.pw.chromium.launch(executable_path=_chrome(), args=["--allow-file-access-from-files", "--force-color-profile=srgb"]); s.g = s.b.new_page(viewport={"width": 1080, "height": 1920}); s.g.set_default_timeout(240000); s.err = []
        s.g.on("pageerror", lambda e: s.err.append(str(e))); s.g.goto((d / "index.html").as_uri()); s.g.wait_for_load_state("load"); s.g.evaluate("document.fonts.ready")
        s.ev = s.g.evaluate("([p,t])=>iniciar(p,t)", [plano, tempos]); s.g.wait_for_timeout(700); s.checar()
        s.g.evaluate("async()=>{await Promise.all([...document.images].map(i=>i.decode().catch(()=>{throw Error('imagem ausente: '+i.src)})));await document.fonts.ready}")
    def checar(s):
        if s.err: raise RuntimeError("motor: " + " | ".join(s.err[:3]))
    def foto(s, t, q=93, logo=False):
        s.g.evaluate("([t,l])=>{quadro(t);document.getElementById('logo').style.display=l?'block':'none'}", [t, logo]); x = s.g.screenshot(type="jpeg", quality=q); s.checar(); return x
    def limites(s, tempos):
        """Mede na pagina o que a trava do plano nao ve: legenda com mais de 2 linhas, larga demais ou na zona dos botoes."""
        e = []
        for l in tempos["legendas"]:
            w = tempos["palavras"][l["i0"]:l["i1"]]; r = s.g.evaluate("t=>{quadro(t);const e=document.getElementById('leg');if(!e.innerText.trim())return null;const r=document.createRange();r.selectNodeContents(e);const b=r.getBoundingClientRect();return [b.left,b.right,b.bottom,b.height/parseFloat(getComputedStyle(e).lineHeight),e.innerText]}", (w[0]["ini"] + w[-1]["fim"]) / 2)
            if r and (r[0] < 130 or r[1] > 950 or r[2] > 1352 or r[3] > 2.6): e.append(f"legenda fora da area segura: {r[4]!r} (base {r[2]:.0f}, linhas {r[3]:.1f})")
            for x in s.g.evaluate("t=>{quadro(t);return [...document.querySelectorAll('.tira .tx')].filter(q=>+q.parentElement.style.opacity>.9).map(q=>{const r=document.createRange();r.selectNodeContents(q);const b=r.getBoundingClientRect();return [b.left,b.right,b.bottom,q.innerText]}).filter(b=>b[0]>0&&b[0]<1080&&b[1]>930&&b[2]>800&&b[2]<1920)}", w[-1]["fim"]):
                m = f"tira passa sob os icones da direita: {x[3]!r} (vai ate x {x[1]:.0f}, limite 930)"
                if not any(x[3] in y for y in e): e.append(m)
        s.checar(); return e
    def fim(s): s.b.close(); s.pw.stop()


def _faixa(d, plano, tempos, a, b, out, ff):
    pg = Pagina(d, plano, tempos)
    p = subprocess.Popen([ff, "-v", "error", "-y", "-f", "image2pipe", "-framerate", "30", "-c:v", "mjpeg", "-i", "-", "-c:v", "libx264", "-crf", "14", "-preset", "veryfast", "-pix_fmt", "yuv420p", str(out)], stdin=subprocess.PIPE)
    for f in range(a, b): p.stdin.write(pg.foto(f / 30))
    p.stdin.close(); assert p.wait() == 0; pg.fim()


def renderizar(plano, tempos, obra_path, saida, ff="ffmpeg", d=None):
    """Gera saida (mp4 mudo, 30 qps) e saida.wav (efeitos). Divide em faixas para usar todos os nucleos."""
    from multiprocessing import get_context
    d = Path(d or tempfile.mkdtemp(prefix="motor_")); plano = montar(plano, obra_path, d); pg = Pagina(d, plano, tempos); ev = pg.ev; er = pg.limites(tempos); pg.fim()
    if er: raise SystemExit("VNC_MOTOR_TRAVA " + " | ".join(er[:4]))
    N = round(tempos["fim"] * 30); k = max(1, min(4, os.cpu_count() or 1)); c = [round(N * i / k) for i in range(k + 1)]; ps = []; ctx = get_context("spawn")
    for i in range(k): q = ctx.Process(target=_faixa, args=(d, plano, tempos, c[i], c[i + 1], d / f"p{i}.mp4", ff)); q.start(); ps.append(q)
    for q in ps: q.join()
    if any(q.exitcode for q in ps): raise RuntimeError("faixa do motor falhou")
    (d / "l.txt").write_text("".join(f"file p{i}.mp4\n" for i in range(k))); subprocess.run([ff, "-v", "error", "-y", "-f", "concat", "-i", str(d / "l.txt"), "-c", "copy", str(saida)], check=True)
    from motores.nucleo import som
    som.sintetizar(ev, tempos["fim"], str(saida) + ".wav"); return {"motor": plano["motor"], "quadros": N, "efeitos": len(ev)}


LOGO_MAX = 150   # brilho maximo do fundo atras de "CHAO" (letra clara); medido no DORES 20: 168 a 214 ja apagava


def avisos(pg, plano, tempos, instantes=()):
    """Defeitos que so aparecem no quadro pronto: fundo claro atras da logo e cena parada."""
    import io
    import numpy as np
    from PIL import Image
    f = lambda t: np.asarray(Image.open(io.BytesIO(pg.foto(t))).convert("L"), dtype=float); r = pg.limites(tempos)
    if plano["motor"] in ("dores_luz", "historias_pintura"):
        for t in instantes:
            v = f(t)[260:293, 488:601].mean()
            if v > LOGO_MAX: r.append(f"{t:.1f}s: fundo claro ({v:.0f}) apaga a logo; usar gama/claro na cena")
    for c in tempos["cenas"]:
        a, b = c["ini"] + .9, min(c["fim"], tempos.get("voz", 9e9)) - .7
        if b - a < 1.2 or c["id"] not in plano["cenas"]: continue
        d = np.abs(f(a)[330:1180:6, ::6] - f(b)[330:1180:6, ::6]).mean()
        if d < 4: r.append(f"{c['id']}: cena quase parada (diferenca {d:.1f}); dar mais camera ou profundidade")
    return r


def previa(plano, tempos, obra_path, saida, instantes=None, d=None, larg=216, avisar=True):
    import io
    from PIL import Image
    d = Path(d or tempfile.mkdtemp(prefix="motor_")); plano = montar(plano, obra_path, d); pg = Pagina(d, plano, tempos)
    if not instantes: instantes = [c["ini"] + (c["fim"] - c["ini"]) * f for c in tempos["cenas"] for f in (.12, .5, .92)]
    co = 9 if larg < 300 else 5; h = larg * 16 // 9; S = Image.new("RGB", (co * larg, -(-len(instantes) // co) * h))
    for i, t in enumerate(instantes): S.paste(Image.open(io.BytesIO(pg.foto(t, logo=True))).resize((larg - 4, h - 4), Image.LANCZOS), (i % co * larg, i // co * h))
    for x in avisos(pg, plano, tempos, instantes) if avisar else (): print("VNC_MOTOR_AVISO", x)
    pg.fim(); S.save(saida, quality=88); return instantes


def tem_capa(plano): return bool(plano.get("motor")) and (RAIZ / "motores" / plano["motor"] / "capa.py").exists()


TEXTO_MIN, LETRA_MIN = 3.0, 64   # contraste do titulo (letra grande, WCAG) e altura da letra do titulo: abaixo disso some na miniatura do celular


def legibilidade(pg, shot):
    """Mede a capa pronta: tira so a letra, compara as duas imagens e calcula o contraste entre a tinta e o que esta atras dela."""
    import io
    import numpy as np
    from PIL import Image
    im = lambda b: np.asarray(Image.open(io.BytesIO(b)).convert("RGB"), dtype=float) / 255; lum = lambda a: np.where(a <= .04045, a / 12.92, ((a + .055) / 1.055) ** 2.4) @ np.array([.2126, .7152, .0722])
    cx = pg.g.evaluate("[...document.querySelectorAll('.tira .tx,.etq,.capa>div')].map((x,i)=>{const r=document.createRange();r.selectNodeContents(x);const b=r.getBoundingClientRect();return [b.left,b.top,b.right,b.bottom,x.innerText,parseFloat(getComputedStyle(x).fontSize),x.matches('.tira .tx,.capa .l')]})")
    com = lum(im(shot)); pg.g.evaluate("document.head.insertAdjacentHTML('beforeend','<style id=semtexto>.tira .tx,.etq,.capa>div{color:transparent!important;text-shadow:none!important;-webkit-text-stroke:0!important}</style>')"); sem = lum(im(pg.g.screenshot(type="jpeg", quality=97))); pg.g.evaluate("document.getElementById('semtexto').remove()"); e = []; med = {}
    for x0, y0, x1, y1, tx, fs, titulo in cx:
        s = np.s_[max(0, int(y0)):int(y1), max(0, int(x0)):int(x1)]; a, b = com[s], sem[s]; m = np.abs(a - b) > .6 * np.abs(a - b).max(initial=0) if a.size else np.zeros((1, 1), bool)
        if not a.size or np.abs(a - b).max() < .02: e.append(f"texto da capa nao aparece: {tx!r}"); continue
        l1, l2 = np.median(a[m]), np.median(b[m]); c = (max(l1, l2) + .05) / (min(l1, l2) + .05); med[tx] = round(float(c), 1)
        if c < TEXTO_MIN: e.append(f"texto da capa ilegivel: {tx!r} (contraste {c:.1f}, minimo {TEXTO_MIN})")
        if titulo and fs < LETRA_MIN: e.append(f"titulo da capa pequeno demais: {tx!r} ({fs:.0f} px, minimo {LETRA_MIN})")
    return e, med


def capa(plano, cfg, obra_path, d=None):
    """Capa 1080x1920 no estilo do proprio motor. Devolve (imagem, erros)."""
    import io
    from PIL import Image
    d = Path(d or tempfile.mkdtemp(prefix="capa_")); p = importlib.import_module(f"motores.{plano['motor']}.capa").plano_capa(copy.deepcopy(plano), cfg)
    tp = {"palavras": [{"t": "-", "ini": 98, "fim": 99, "cena": "S01"}], "legendas": [{"i0": 0, "i1": 1, "quebra": 1}], "cenas": [{"id": "S01", "ini": 0, "fim": 99}], "fim": 99}
    p = montar(p, obra_path, d, validar=False); pg = Pagina(d, p, tp); shot = pg.foto(5, 97, True); im = Image.open(io.BytesIO(shot)).convert("RGB"); ilegivel, med = legibilidade(pg, shot); print("VNC_CAPA_CONTRASTE", json.dumps(med, ensure_ascii=False))
    cx = pg.g.evaluate("[...document.querySelectorAll('.capa>div')].map(x=>{const r=document.createRange();r.selectNodeContents(x);const b=r.getBoundingClientRect();return [b.left,b.top,b.right,b.bottom,x.innerText]})"); pg.fim()
    e = [f"texto da capa fora da area segura: {x[4]}" for x in cx if x[0] < 40 or x[2] > 1040 or x[1] < 860 or x[3] > 1635]   # acima de 860 cobre o rosto
    for x in p["cenas"]["S01"].get("elementos", []):
        if x["e"] in ("tira", "etiqueta") and (x["y"] < 300 or x["y"] + x["h"] > 1620 or x["x"] < 40 or x["x"] + x["w"] > 1040): e.append(f"texto da capa fora da area segura: {x['texto']}")
    return im, e + ilegivel


def tempos_de(ws, cenas, cues, adur, cauda=3.3):
    """ws: palavras alinhadas (text,start,end,scene?) | cenas: [{id,start_seconds,end_seconds}] | cues: legendas do pipeline."""
    out = []; k = 0
    for i, w in enumerate(ws):
        t = [w["text"], w["start"], w["end"]] if isinstance(w, dict) else w
        while k + 1 < len(cenas) and (t[1] + t[2]) / 2 >= cenas[k + 1]["start_seconds"]: k += 1
        out.append({"t": t[0], "ini": round(t[1], 3), "fim": round(t[2], 3), "cena": cenas[k]["id"]})
    lg = []; i = 0
    for c in cues: n = len(c["words"]); q = len(c["lines"][0].split()) if len(c["lines"]) > 1 else n; lg.append({"i0": i, "i1": i + n, "quebra": q}); i += n
    assert i == len(out), "legendas nao cobrem todas as palavras"
    return {"palavras": out, "legendas": lg, "cenas": [{"id": s["id"], "ini": s["start_seconds"], "fim": s["end_seconds"]} for s in cenas], "voz": adur, "fim": round(adur + cauda, 3)}


if __name__ == "__main__":
    pl = json.loads(Path(sys.argv[1]).read_text(encoding="utf8")); tp = json.loads(Path(sys.argv[2]).read_text(encoding="utf8")); base = Path(os.environ.get("VNC_OBRAS", RAIZ / "engine_arte/quarentena"))
    ob = lambda i: next(p for p in (base / f"{i}.jpg", base / f"{i}.png") if p.exists())
    if sys.argv[4:5] == ["previa"]: previa(pl, tp, ob, sys.argv[3], [float(x) for x in sys.argv[5:]] or None, d=os.environ.get("VNC_DIR"))
    else: print(renderizar(pl, tp, ob, sys.argv[3], d=os.environ.get("VNC_DIR")))
