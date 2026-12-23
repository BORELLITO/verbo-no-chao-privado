"""Nucleo: liga plano do episodio + tempos reais das palavras ao motor do quadro e gera o video mudo e os efeitos sonoros.
  python -m motores.nucleo.render <plano.json> <palavras.json> <saida> [previa]     (previa = so quadros parados)
O motor e escolhido por plano["motor"]; cada motor vive isolado na propria pasta."""
import copy, importlib, json, os, shutil, subprocess, sys, tempfile
from pathlib import Path
NUC = Path(__file__).resolve().parent; RAIZ = NUC.parents[1]
MOTORES = ("fora_mesa", "dores_luz", "historias_pintura")
ESCUROS = ("dores_luz", "historias_pintura")   # usam a versao clara da logo oficial


def _html(motor):
    return (f"<!doctype html><meta charset=utf8><link rel=stylesheet href=nucleo.css><link rel=stylesheet href=motor.css><div id=palco></div><div id=leg></div>"
            f"<canvas id=po width=1080 height=1920></canvas><img id=grao src=grao.png><img id=logo src=logo.png><script src=nucleo.js></script><script src=motor.js></script>")


def _chrome():
    for c in ("google-chrome", "google-chrome-stable", "chromium"):
        if shutil.which(c): return shutil.which(c)
    raise RuntimeError("Chrome nao encontrado")


def montar(plano, obra_path, d, validar=True):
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
    if m in ESCUROS: a = np.asarray(lg).copy(); a[a[..., :3].max(2) < 110, :3] = (236, 232, 250); lg = Image.fromarray(a)
    n = round(lg.width * .1); c = Image.new("RGBA", (lg.width + 2 * n,) * 2); c.alpha_composite(lg, (n, n)); c.convert("RGBa").resize((252, 252), Image.LANCZOS).convert("RGBA").save(d / "logo.png")
    (d / "index.html").write_text(_html(m), encoding="utf8"); (d / "plano.json").write_text(json.dumps(plano, ensure_ascii=False), encoding="utf8"); return plano


class Pagina:
    def __init__(s, d, plano, tempos):
        from playwright.sync_api import sync_playwright
        s.pw = sync_playwright().start(); s.b = s.pw.chromium.launch(executable_path=_chrome(), args=["--allow-file-access-from-files", "--force-color-profile=srgb"]); s.g = s.b.new_page(viewport={"width": 1080, "height": 1920}); s.err = []
        s.g.on("pageerror", lambda e: s.err.append(str(e))); s.g.goto((d / "index.html").as_uri()); s.g.wait_for_load_state("load"); s.g.evaluate("document.fonts.ready")
        s.ev = s.g.evaluate("([p,t])=>iniciar(p,t)", [plano, tempos]); s.g.wait_for_timeout(700); s.checar()
        s.g.evaluate("async()=>{await Promise.all([...document.images].map(i=>i.decode().catch(()=>{throw Error('imagem ausente: '+i.src)})));await document.fonts.ready}")
    def checar(s):
        if s.err: raise RuntimeError("motor: " + " | ".join(s.err[:3]))
    def foto(s, t, q=93, logo=False):
        s.g.evaluate("([t,l])=>{quadro(t);document.getElementById('logo').style.display=l?'block':'none'}", [t, logo]); x = s.g.screenshot(type="jpeg", quality=q); s.checar(); return x
    def fim(s): s.b.close(); s.pw.stop()


def _faixa(d, plano, tempos, a, b, out, ff):
    pg = Pagina(d, plano, tempos)
    p = subprocess.Popen([ff, "-v", "error", "-y", "-f", "image2pipe", "-framerate", "30", "-c:v", "mjpeg", "-i", "-", "-c:v", "libx264", "-crf", "14", "-preset", "veryfast", "-pix_fmt", "yuv420p", str(out)], stdin=subprocess.PIPE)
    for f in range(a, b): p.stdin.write(pg.foto(f / 30))
    p.stdin.close(); assert p.wait() == 0; pg.fim()


def renderizar(plano, tempos, obra_path, saida, ff="ffmpeg", d=None):
    """Gera saida (mp4 mudo, 30 qps) e saida.wav (efeitos). Divide em faixas para usar todos os nucleos."""
    from multiprocessing import get_context
    d = Path(d or tempfile.mkdtemp(prefix="motor_")); plano = montar(plano, obra_path, d); pg = Pagina(d, plano, tempos); ev = pg.ev; pg.fim()
    N = round(tempos["fim"] * 30); k = max(1, min(4, os.cpu_count() or 1)); c = [round(N * i / k) for i in range(k + 1)]; ps = []; ctx = get_context("spawn")
    for i in range(k): q = ctx.Process(target=_faixa, args=(d, plano, tempos, c[i], c[i + 1], d / f"p{i}.mp4", ff)); q.start(); ps.append(q)
    for q in ps: q.join()
    if any(q.exitcode for q in ps): raise RuntimeError("faixa do motor falhou")
    (d / "l.txt").write_text("".join(f"file p{i}.mp4\n" for i in range(k))); subprocess.run([ff, "-v", "error", "-y", "-f", "concat", "-i", str(d / "l.txt"), "-c", "copy", str(saida)], check=True)
    from motores.nucleo import som
    som.sintetizar(ev, tempos["fim"], str(saida) + ".wav"); return {"motor": plano["motor"], "quadros": N, "efeitos": len(ev)}


def previa(plano, tempos, obra_path, saida, instantes=None, d=None, larg=216):
    import io
    from PIL import Image
    d = Path(d or tempfile.mkdtemp(prefix="motor_")); plano = montar(plano, obra_path, d); pg = Pagina(d, plano, tempos)
    if not instantes: instantes = [c["ini"] + (c["fim"] - c["ini"]) * f for c in tempos["cenas"] for f in (.12, .5, .92)]
    co = 9; h = larg * 16 // 9; S = Image.new("RGB", (co * larg, -(-len(instantes) // co) * h))
    for i, t in enumerate(instantes): S.paste(Image.open(io.BytesIO(pg.foto(t, logo=True))).resize((larg - 4, h - 4), Image.LANCZOS), (i % co * larg, i // co * h))
    for t in instantes:   # fundo claro demais em volta da logo apaga o nome do canal
        z = Image.open(io.BytesIO(pg.foto(t))).convert("L").crop((414, 84, 666, 336)); v = sum(z.resize((1, 1), Image.BOX).getdata())
        if plano["motor"] in ESCUROS and v > 205: print(f"VNC_MOTOR_AVISO {t:.1f}s: fundo claro ({v}) apaga a logo; usar gama/claro na cena")
    pg.fim(); S.save(saida, quality=88); return instantes


def tem_capa(plano): return bool(plano.get("motor")) and (RAIZ / "motores" / plano["motor"] / "capa.py").exists()


def capa(plano, cfg, obra_path, d=None):
    """Capa 1080x1920 no estilo do proprio motor. Devolve (imagem, erros)."""
    import io
    from PIL import Image
    d = Path(d or tempfile.mkdtemp(prefix="capa_")); p = importlib.import_module(f"motores.{plano['motor']}.capa").plano_capa(copy.deepcopy(plano), cfg)
    tp = {"palavras": [{"t": "-", "ini": 98, "fim": 99, "cena": "S01"}], "legendas": [{"i0": 0, "i1": 1, "quebra": 1}], "cenas": [{"id": "S01", "ini": 0, "fim": 99}], "fim": 99}
    p = montar(p, obra_path, d, validar=False); pg = Pagina(d, p, tp); im = Image.open(io.BytesIO(pg.foto(5, 97, True))).convert("RGB"); pg.fim(); e = []
    for x in p["cenas"]["S01"].get("elementos", []):
        if x["e"] in ("tira", "etiqueta") and (x["y"] < 300 or x["y"] + x["h"] > 1620 or x["x"] < 40 or x["x"] + x["w"] > 1040): e.append(f"texto da capa fora da area segura: {x['texto']}")
    return im, e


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
