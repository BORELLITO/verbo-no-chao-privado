"""VNC versao ARTE dos Shorts (gravuras e pinturas livres, 2.5D) - ordem do dono de 22/12/2026.
Gera WORK/video.mp4 (1080x1920, 30 fps) a partir de contracts/arte_<EP>.json e dos tempos das cenas (refit do Whisper).
O resto do master (voz, legenda karaoke, logo, trilha, QA) continua no vnc_master_build. Nao baixa voz, nao gasta, nao publica.

Contrato (contracts/arte_<EP>.json):
  obras:  {ID: {fonte, url, box?, foco?, sepia?, titulo, autor, lic}}   (so CC0 / dominio publico; sha256 registrado no relatorio)
  cenas:  {S01: [ {obra|card, frac?, mov?, wf?, fx?, in?, texts?, ...}, ... ]}   (frac = fim do plano como fracao da cena; sem frac = partes iguais)
Regras: 1 obra = 1 vez no video; nenhuma figura nua; sem texto/legenda desenhados aqui (a legenda entra depois)."""
import hashlib, json, os, re, subprocess, sys, time, urllib.request
from pathlib import Path
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
UA = {"User-Agent": "VerboNoChaoShorts/0.1 (+https://github.com/BORELLITO/verbo-no-chao-privado; uso de obras livres)"}
ENG = Path(__file__).resolve().parent.parent / "engine_arte"
clamp = lambda v, a, b: max(a, min(b, v))
OVS = 0.6                       # sobreposicao (dissolve) entre planos, s
GRADE = {"sat": 0.78, "warm": 1.0, "contrast": 1.10}
TONE = {"sh": [0.07, 0.09, 0.15], "hi": [1.0, 0.88, 0.66], "m": 0.30}


def conferir_licencas(obras, opener=None, sleep=None):
    """Confere na API do Commons que cada obra e dominio publico ou CC0. Sem resposta = NAO VERIFICADO = para."""
    import time, urllib.parse, urllib.request
    opener = opener or urllib.request.urlopen; sleep = sleep or time.sleep
    nomes = {urllib.parse.unquote(o["url"].split("/")[-1].split("?")[0]).replace("_", " "): o for o in obras
             if "Special:FilePath/" in o.get("url", "")}
    lista = sorted(nomes); ruins = []
    for k in range(0, len(lista), 40):
        q = urllib.parse.urlencode({"action": "query", "format": "json", "prop": "imageinfo", "iiprop": "extmetadata",
                                    "iiextmetadatafilter": "LicenseShortName", "redirects": 1,
                                    "titles": "|".join("File:" + n for n in lista[k:k + 40])})
        for tentativa in range(4):
            try:
                with opener(urllib.request.Request("https://commons.wikimedia.org/w/api.php?" + q, headers=UA), timeout=40) as r:
                    d = json.load(r)
                break
            except Exception as e:  # noqa
                if tentativa == 3: raise AssertionError(f"licenca NAO VERIFICADA (Commons sem resposta): {e}")
                sleep(5 * (tentativa + 1))
        paginas = list(d["query"]["pages"].values())
        for pg in paginas:
            info = (pg.get("imageinfo") or [{}])[0]
            lic = ((info.get("extmetadata") or {}).get("LicenseShortName") or {}).get("value", "")
            if not re.match(r"(?i)^(public domain|pd\b|pd-|cc0)", lic): ruins.append(f"{pg.get('title')}: '{lic or 'sem licenca'}'")
        assert len(paginas) == len(lista[k:k + 40]), "licenca NAO VERIFICADA: resposta incompleta do Commons"
    assert not ruins, f"obra sem dominio publico/CC0 confirmado: {ruins}"
    return len(lista)


def fetch(url, dest, tries=4):
    c = Path(os.environ["VNC_CACHE_OBRAS"]) / hashlib.sha256(url.encode()).hexdigest()[:32] if os.environ.get("VNC_CACHE_OBRAS") else None   # original ja baixado numa rodada anterior
    if c and c.exists(): b = c.read_bytes(); dest.write_bytes(b); return b
    for k in range(tries):
        try:
            b = urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=90).read()
            if c: c.parent.mkdir(parents=True, exist_ok=True); c.write_bytes(b)
            dest.write_bytes(b); return b
        except Exception as e:
            print("VNC_ARTE_FETCH_ERRO", url[:90], repr(e)[:80], flush=True); time.sleep(6 * (k + 1))
    raise RuntimeError("download falhou: " + url)


def janela(P, c, wf):
    """Janela vertical 9:16 sobre a placa: wf = fracao da LARGURA da placa; cx, cy normalizados (centro)."""
    ar = P["w"] / P["h"]; wn = min(1.0, wf); hn = wn * ar * 16 / 9           # altura relativa que a janela 9:16 ocupa
    if hn > 1.0: hn = 1.0; wn = hn * 9 / 16 / ar
    return [round(clamp(c[0], wn / 2, 1 - wn / 2), 4), round(clamp(c[1], hn / 2, 1 - hn / 2), 4), round(wn, 4)]


def movimento(P, pl, meta, k):
    foco = pl.get("foco") or meta.get("foco") or [0.5, 0.5]; kind = pl.get("mov") or meta.get("mov") or ("push", "pull", "pan")[k % 3]
    ar = P["w"] / P["h"]; hmax = min(1.0, 9 / 16 / ar)                      # largura (fracao) que preenche a altura inteira da placa
    full = hmax                                                                # janela de altura total
    wide = pl.get("wf") or meta.get("wf") or [min(1.0, full * 1.0), full * 0.78]
    w0, w1 = wide
    if kind == "push": a = janela(P, [0.5 + (foco[0] - 0.5) * 0.4, 0.5 + (foco[1] - 0.5) * 0.4], w0); b = janela(P, foco, w1)
    elif kind == "pull": a = janela(P, foco, w1); b = janela(P, [0.5 + (foco[0] - 0.5) * 0.4, 0.5 + (foco[1] - 0.5) * 0.4], w0)
    elif kind in ("pan", "pan_lr", "pan_rl"):
        lr = kind != "pan_rl" and (kind == "pan_lr" or foco[0] <= 0.5); ww = min(1.0, full * 0.86)
        a = janela(P, [0.0 if lr else 1.0, foco[1]], ww); b = janela(P, [1.0 if lr else 0.0, foco[1]], ww)
    elif kind == "tilt":
        up = foco[1] < 0.5 if pl.get("sobe") is None else not pl["sobe"]; ww = min(1.0, full * 0.92)
        a = janela(P, [foco[0], 1.0 if not up else 0.0], ww); b = janela(P, [foco[0], 0.0 if not up else 1.0], ww)
    else: a = janela(P, foco, full * 0.9); b = janela(P, foco, full * 0.84)
    if pl.get("a"): a = pl["a"]
    if pl.get("b"): b = pl["b"]
    return a, b


def limitar(a, b, dur, vmax):
    """Ritmo calmo: limita zoom (fracao/s) e deslocamento (px de saida/s) encurtando o trajeto em torno do meio (nunca mostra area nova)."""
    zoom = max(a[2], b[2]) / min(a[2], b[2]) - 1
    w = (a[2] + b[2]) / 2
    pan = 1080 * ((a[0] - b[0]) ** 2 + ((a[1] - b[1]) * 1.0) ** 2) ** 0.5 / w
    f = min(1.0, vmax["zoom"] * dur / zoom if zoom > 1e-6 else 1.0, vmax["pan_px"] * dur / pan if pan > 1e-6 else 1.0)
    m = [(a[i] + b[i]) / 2 for i in range(3)]
    return [round(m[i] + (a[i] - m[i]) * f, 4) for i in range(3)], [round(m[i] + (b[i] - m[i]) * f, 4) for i in range(3)]


def _pad_topo(plan, ob, im):
    """Acabamento: cabeca perto do topo fica sob o logo. Recorta no box, acrescenta margem no topo (cor de papel/fundo medida nos cantos) com rampa suave,
    e remapeia box/foco do plano para a nova placa (box vira [0,0,1,1])."""
    import numpy as np
    m = plan["obras"][ob]; b = m.get("box") or [0, 0, 1, 1]; W, H = im.size
    c = im.crop((int(b[0] * W), int(b[1] * H), int(b[2] * W), int(b[3] * H))); cw, ch = c.size
    a = np.asarray(c, dtype=float); k = max(4, int(0.03 * min(cw, ch)))
    cor = np.median(np.concatenate([a[:k, :k].reshape(-1, 3), a[:k, -k:].reshape(-1, 3)]), axis=0)
    ph = int(round(m["pad_top"] * ch)); out = np.empty((ch + ph, cw, 3), dtype=float); out[:ph] = cor; out[ph:] = a
    ramp = int(0.07 * ch)
    for i in range(ramp): w = 1 - i / ramp; out[ph + i] = out[ph + i] * (1 - w * w) + cor * (w * w)
    def fz(f):
        return [round(((f[0] - b[0]) / (b[2] - b[0])), 4), round((((f[1] - b[1]) / (b[3] - b[1])) * ch + ph) / (ch + ph), 4)]
    if m.get("foco"): m["foco"] = fz(m["foco"])
    for v in plan["cenas"].values():
        for pl in v:
            if pl.get("obra") == ob and pl.get("foco"): pl["foco"] = fz(pl["foco"])
    m["box"] = [0, 0, 1, 1]; m["pad_aplicado"] = True
    return Image.fromarray(out.clip(0, 255).astype("uint8"))


def baixar(plan):
    """Baixa e valida as obras do plano para engine_arte/quarentena/<ID>.jpg. Retorna (usados, ledger)."""
    q = ENG / "quarentena"; q.mkdir(parents=True, exist_ok=True)
    usados = [p["obra"] for v in plan["cenas"].values() for p in v if p.get("obra")]
    rep = sorted({o for o in usados if usados.count(o) > 1}); assert not rep, f"obras repetidas: {rep}"
    conferir_licencas([plan["obras"][o] for o in set(usados) if o in plan["obras"]])
    missing = [o for o in usados if o not in plan["obras"]]; assert not missing, f"obras sem cadastro: {missing}"
    led = []
    for ob in usados:
        m = plan["obras"][ob]; assert m.get("lic") and m.get("url"), f"obra sem licenca/url: {ob}"
        b = fetch(m["url"], q / f"{ob}.jpg"); sha = hashlib.sha256(b).hexdigest()
        if m.get("sha256"): assert sha.startswith(m["sha256"]), f"sha256 difere em {ob}: {sha}"
        im = Image.open(q / f"{ob}.jpg").convert("RGB")
        if m.get("pad_top"): im = _pad_topo(plan, ob, im)
        im.save(q / f"{ob}.jpg", quality=95)
        led.append({"obra": ob, "fonte": m.get("fonte"), "titulo": m.get("titulo"), "autor": m.get("autor"), "lic": m["lic"], "sha256": sha[:16], "px": list(im.size)})
    return usados, led


def obras_do_motor(plan):
    """Obras usadas por um plano de motor, sem repetir (a mesma obra pode voltar na mesma estacao)."""
    us = []
    for c in plan["cenas"].values():
        for o in [c.get("obra")] + [e.get("obra") for e in c.get("elementos", [])]:
            if o and o not in us: us.append(o)
    o = (plan.get("pessoa") or {}).get("obra")   # DORES, montagem "de costas": a pessoa fixa e uma obra a mais
    return us + ([o] if o and o not in us else [])


def render_motor(plan, work, report):
    """Motores independentes por quadro (pasta motores/): video mudo + efeitos sonoros, com legenda propria. Tempos: work/palavras.json."""
    import imageio_ffmpeg
    from motores.nucleo import render as M, som as antigo
    sint = antigo.sintetizar
    def anotar(ev, *a, **k): (work / "eventos.json").write_text(json.dumps(ev, ensure_ascii=False), encoding="utf8"); return sint(ev, *a, **k)
    antigo.sintetizar = anotar   # guarda o momento de cada efeito para a mesa de som (som/), sem mexer no motor selado
    _, led = baixar({"obras": plan["obras"], "cenas": {"S01": [{"obra": o} for o in obras_do_motor(plan)]}}); report["arte_obras"] = led
    tp = json.loads((work / "palavras.json").read_text(encoding="utf8")); q = ENG / "quarentena"
    report["motor"] = M.renderizar(plan, tp, lambda i: q / f"{i}.jpg", work / "video.mp4", imageio_ffmpeg.get_ffmpeg_exe())
    M.previa(plan, tp, lambda i: q / f"{i}.jpg", work / "arte_folha.jpg", larg=180, avisar=False); return work / "video.mp4"


def render_video(plan_path, refit, adur, work, report, tail_hold):
    plan = json.loads(Path(plan_path).read_text(encoding="utf8")); ep = plan["episode"]
    if plan.get("motor"): return render_motor(plan, work, report)
    if os.environ.get("VNC_VISUAL_ANTIGO") != "1": raise SystemExit("VNC_MOTOR_TRAVA plano sem motor: visual antigo bloqueado (motores/README.md)")
    q = ENG / "quarentena"; usados, led = baixar(plan)
    report["arte_obras"] = led
    shots = []; P = {}; k = 0
    ovs = float(plan.get("ovs", OVS)); atraso = float(plan.get("atraso_corte", 0.0)); vmax = plan.get("vel_max")  # ajustes de ritmo por plano
    cenas = sorted(plan["cenas"], key=lambda s: int(s[1:])); assert len(cenas) == len(refit), "cenas do plano != cenas do roteiro"
    for si, sc in enumerate(cenas):
        r = refit[sc]; t0 = 0.0 if si == 0 else r["start_seconds"] + atraso; t1 = r["end_seconds"] + atraso if si + 1 < len(cenas) else adur + tail_hold + 0.3
        pls = plan["cenas"][sc]; n = len(pls); fr = []
        for i, pl in enumerate(pls): fr.append(pl.get("frac") if pl.get("frac") else (i + 1) / n)
        assert fr[-1] == 1.0 or abs(fr[-1] - 1.0) < 1e-6, f"{sc}: frac do ultimo plano deve ser 1"
        prev = 0.0
        for i, pl in enumerate(pls):
            ini = t0 + (t1 - t0) * prev; fim = t0 + (t1 - t0) * fr[i]; prev = fr[i]
            ent = pl.get("in", "dissolve") if shots else "dissolve"
            own = ovs if (shots and ent in ("dissolve", "flare", "mist")) else 0.0
            sh = {"dur": round((fim - ini) + own, 3) + 0.001, "in": ent}
            if pl.get("card"):
                c = pl["card"]; sh.update({"kind": "card", "items": c.get("items", []), "rule": c.get("rule"), "bg": c.get("bg", {})})
            else:
                ob = pl["obra"]; meta = plan["obras"][ob]; b = meta.get("box", [0, 0, 1, 1]); im = Image.open(q / f"{ob}.jpg")
                Pm = {"w": (b[2] - b[0]) * im.width, "h": (b[3] - b[1]) * im.height}; P[ob] = {"box": b, "sepia": bool(meta.get("sepia", False))}
                a, bb = movimento(Pm, pl, meta, k); k += 1
                if vmax: a, bb = limitar(a, bb, sh["dur"], vmax)
                fx = {"parallax": 70, "bloom": 0.35, "haze": 0.04, "grade": GRADE, "tone": TONE, "dust": True}; fx.update(meta.get("fx", {})); fx.update(pl.get("fx", {}))
                sh.update({"src": ob, "a": a, "b": bb, "fx": fx})
            if pl.get("texts"): sh["texts"] = [{**x, "t0": x.get("t0", 0.5) + own, "t1": x.get("t1", sh["dur"] - 0.5) + (own if "t1" in x else 0)} for x in pl["texts"]]
            shots.append(sh)
    cfg = {"fps": 30, "w": 1080, "h": 1920, "overlap_s": ovs, "caption_style": "none", "plates": P, "shots": shots, "min_wf": 0.12}
    total = sum(s["dur"] for s in shots) - ovs * sum(1 for s in shots[1:] if s["in"] in ("dissolve", "flare", "mist"))
    report["arte_planos"] = len(shots); report["arte_video_s"] = round(total, 2)
    sj = work / "shots_arte.json"; sj.write_text(json.dumps(cfg, ensure_ascii=False), encoding="utf8")
    out = work / "arte_video.mp4"
    env = dict(os.environ); env["PYTHONHASHSEED"] = "0"
    p = subprocess.run([sys.executable, str(ENG / "engine_v.py"), str(sj), str(out)], cwd=str(ENG.parent / "engine_arte"), env=env, capture_output=True, text=True)
    for line in (p.stdout or "").splitlines():
        if not re.fullmatch(r"[A-Za-z0-9+/=]{200,}", line): print("ENG", line[:200])
    if p.returncode != 0 or not out.exists():
        print((p.stderr or "")[-1500:]); raise RuntimeError("motor vertical falhou")
    # remuxa para o nome esperado (sem audio) e confere duracao
    import imageio_ffmpeg
    FF = imageio_ffmpeg.get_ffmpeg_exe()
    subprocess.run([FF, "-v", "error", "-y", "-i", str(out), "-an", "-vf", "fps=30,format=yuv420p", "-c:v", "libx264", "-preset", "veryfast", "-crf", "14", str(work / "video.mp4")], check=True)
    sheet = Path(str(out) + ".sheet.jpg")
    if sheet.exists(): (work / "arte_folha.jpg").write_bytes(sheet.read_bytes())
    return work / "video.mp4"


if __name__ == "__main__" and len(sys.argv) == 3 and sys.argv[1] == "baixar":
    _p = json.loads(Path(sys.argv[2]).read_text(encoding="utf8"))
    if _p.get("motor"): _p["cenas"] = {"S01": [{"obra": o} for o in obras_do_motor(_p)]}
    baixar(_p); print("VNC_ARTE_BAIXADAS_OK"); sys.exit(0)
