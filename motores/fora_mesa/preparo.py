"""Preparo do motor FORA: meio-tom com borda branca, papel rasgado, mesa. So usa motores.nucleo."""
import cv2, json, numpy as np
from pathlib import Path
from PIL import ImageFont
from motores.nucleo import arte as A
from motores.nucleo.render import NUC


def _meiotom(im, g):
    l = cv2.createCLAHE(3, (6, 6)).apply(cv2.cvtColor(im, cv2.COLOR_BGR2GRAY)); return l, g


def recorte(im, a, out, g=.8, borda=15, larg=1100):
    K = 2 * larg / im.shape[1]; l, _ = _meiotom(im, g); l = cv2.resize(l, None, fx=K, fy=K, interpolation=cv2.INTER_CUBIC if K > 1 else cv2.INTER_AREA).astype(np.float32) / 255
    a = np.ones_like(l) if a is None else cv2.resize(a, (l.shape[1], l.shape[0]))
    lo, h = np.percentile(l[a > .5], [2, 98]); l = np.clip((l - lo) / (h - lo + 1e-6), 0, 1) ** g
    yy, xx = np.mgrid[0:l.shape[0], 0:l.shape[1]]; t = np.pi / 4; p = 9.; u = (xx * np.cos(t) + yy * np.sin(t)) * np.pi / p; v = (-xx * np.sin(t) + yy * np.cos(t)) * np.pi / p
    l = .55 * l + .45 * np.clip((l - (.5 + .25 * (np.cos(u) + np.cos(v)) * .62)) * 6 + .5, 0, 1)
    if borda:
        q = borda * 2 + 20; l = np.pad(l, ((q, 0), (q, q))); a = np.pad(a, ((q, 0), (q, q)))
        d = cv2.dilate((a > .5).astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (borda * 4 + 1,) * 2)); d = cv2.GaussianBlur((cv2.GaussianBlur(d.astype(np.float32), (0, 0), 9) > .5).astype(np.float32), (0, 0), 1.3)
        c = a * (22 + l * 226) + (1 - a) * 250
        ys, xs = np.where(d > .5); y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1; c, d = c[y0:y1, x0:x1], d[y0:y1, x0:x1]   # sem margem vazia: x,y,w do plano = borda real
    else: c = 22 + l * 226; d = np.ones_like(l)
    A.png(out, np.dstack([c * .97, c * .985, c]).clip(0, 255).astype(np.uint8), d); return c.shape


def papel(out, w, h, r, rug=6, cor=(247, 250, 252)):
    p = 20; e = lambda n: np.interp(np.arange(n), np.linspace(0, n, max(4, n // 11)), r.normal(0, 1, max(4, n // 11))) * rug * .55 + r.normal(0, 1, n) * .9
    W, H = w + 2 * p, h + 2 * p; t, b, l, ri = e(W), e(W), e(H), e(H); yy, xx = np.mgrid[0:H, 0:W]
    o = ((yy > p + t[xx[0]]) & (yy < h + p + b[xx[0]]) & (xx > p + l[:, None]) & (xx < w + p + ri[:, None])).astype(np.float32)
    c = np.array(cor) + A.ruido(H, W, ((50, 2), (7, 2), (1, 2.2)), r)[..., None] - ((1 - cv2.GaussianBlur(o, (0, 0), 5)) * 26)[..., None]
    A.png(out, c.clip(0, 255).astype(np.uint8), cv2.GaussianBlur(o, (0, 0), .9)); return W, H


def estampa(im, out, cor, forca=.62, ponto=(.5, .5), W=1400, H=2260):
    """Mesa forrada (dono, 30/12/2026 21:33: a pintura ocupa o video todo): a pintura impressa em meio-tom na propria cor da mesa, de ponta a ponta, por baixo dos recortes. Nunca compete com a peca nem com a legenda."""
    h, w = im.shape[:2]; k = max(W / w, H / h); im = cv2.resize(im, (round(w * k) + 1, round(h * k) + 1), interpolation=cv2.INTER_CUBIC if k > 1 else cv2.INTER_AREA); h, w = im.shape[:2]
    x, y = (int(np.clip(p * n - m / 2, 0, n - m)) for p, n, m in ((ponto[0], w, W), (ponto[1], h, H))); im = im[y:y + H, x:x + W]
    l = cv2.createCLAHE(2.2, (5, 5)).apply(cv2.cvtColor(im, cv2.COLOR_BGR2GRAY)).astype(np.float32) / 255; a, b = np.percentile(l, (2, 98)); l = np.clip((l - a) / (b - a + 1e-6), 0, 1)
    yy, xx = np.mgrid[0:H, 0:W]; u, v = (xx + yy) * .7071 * np.pi / 7, (yy - xx) * .7071 * np.pi / 7; l = .6 * l + .4 * np.clip((l - (.5 + .155 * (np.cos(u) + np.cos(v)))) * 5 + .5, 0, 1)
    c = np.array(cor[::-1], np.float32); esc = c * (1 - forca) ; clr = np.minimum(c * (1 + .42 * forca) + 40 * forca, 255); o = esc + (clr - esc) * l[..., None] ** 1.05
    A.jpg(out, (o + A.ruido(H, W, ((3, 1.6), (1, 1.8)), np.random.default_rng(5))[..., None]).clip(0, 255).astype(np.uint8))


def segunda_cor(nome):
    """Outra cor do mesmo catalogo, a mais distante com a MESMA claridade: assim a logo e a caneta continuam legiveis nas duas folhas."""
    p = json.loads((Path(__file__).parent / "paletas.json").read_text(encoding="utf8")); a = np.array(p[nome]["mesa"], float)
    return max((v["mesa"] for k, v in p.items() if k != nome and v["escuro"] == p[nome]["escuro"]), key=lambda c: np.abs(np.array(c) - a).sum())


def preparar(plano, obra_path, d):
    r = np.random.default_rng(12); W, H = 2600, 4200
    n = A.ruido(H, W, ((900, 5), (300, 3), (40, 1.2), (3, 2.2), (1, 2.4)), r); cor = json.loads((Path(__file__).parent / "paletas.json").read_text(encoding="utf8"))[plano.get("paleta", "papel")]; plano["escuro"] = cor["escuro"]
    A.jpg(d / "mesa.jpg", (np.array(cor["mesa"][::-1]) + n[..., None]).clip(0, 255).astype(np.uint8))
    mt = plano.get("montagem", "mesa"); plano["cor_mesa"] = ",".join(map(str, cor["mesa"]))
    if mt in ("julgamento", "quebracabeca"): A.jpg(d / "mesa2.jpg", (np.array(segunda_cor(plano.get("paleta", "papel"))[::-1]) + n[..., None]).clip(0, 255).astype(np.uint8))
    if mt == "dossie" or plano.get("capa_pasta"): A.jpg(d / "kraft.jpg", (np.array((104, 146, 184)) + A.ruido(1010, 1000, ((200, 5), (30, 4), (3, 4), (1, 4)), r)[..., None]).clip(0, 255).astype(np.uint8)); papel(d / "folha.png", 1000, 1010, r, 4, (226, 240, 246))
    feitas = {}
    for s, c in plano["cenas"].items():
        for i, e in enumerate(c.get("elementos", [])):
            if e["e"] in ("recorte", "foto"):
                k = (e["obra"], e["e"], str(e.get("caixa")))
                if k not in feitas:
                    m = plano["obras"][e["obra"]]; im = A.abrir(obra_path(e["obra"]), e.get("caixa") or m.get("caixa"), 1600); f = f"o_{len(feitas)}.png"
                    a = None if e["e"] == "foto" else A.mascara(im, *(m.get("limiar") or (50, 130)), apagar=e.get("apagar") or m.get("apagar") or ())
                    feitas[k] = (f, recorte(im, a, d / f, e.get("gama") or m.get("gama", .8), 0 if e["e"] == "foto" else 15))
                e["arq"], sh = feitas[k]; e["h"] = round((e["w"] - (36 if e["e"] == "foto" else 0)) * sh[0] / sh[1]) + (40 if e["e"] == "foto" else 0)
            elif e["e"] == "estampa":
                m = plano["obras"][e["obra"]]; e["arq"] = f"e_{s}_{i}.jpg"; e.setdefault("w", 1400); e.setdefault("h", 2260); e.setdefault("x", 540 - e["w"] // 2); e.setdefault("y", -170)
                estampa(A.abrir(obra_path(e["obra"]), e.get("caixa") or m.get("caixa"), 2600), d / e["arq"], cor["mesa"], e.get("forca", .62), e.get("ponto", (.5, .5)), e["w"], e["h"])
            elif e["e"] == "tira":
                fs = e.get("fs", 86); lg = lambda z: ImageFont.truetype(str(NUC / "ArchivoBlack-Regular.ttf"), z).getlength(e["texto"]) - .02 * z * len(e["texto"])
                while lg(fs) > 850: fs -= 1
                w, h = int(lg(fs)) + 76, round(fs * 1.3); e["fs"] = fs; e["arq"] = f"t_{s}_{i}.png"; e["w"], e["h"] = papel(d / e["arq"], w, h, r, cor=(88, 178, 255) if e.get("cor") == "laranja" else (247, 250, 252))
                if "x" not in e: e["x"] = (1080 - e["w"]) // 2 + e.get("dx", 0)
            elif e["e"] == "tela":   # montagem pintura: uma obra so, em resolucao para a camera chegar perto
                m = plano["obras"][e["obra"]]; e["arq"] = "tela.png"; sh = recorte(A.abrir(obra_path(e["obra"]), e.get("caixa") or m.get("caixa"), 3400), None, d / "tela.png", e.get("gama") or m.get("gama", .8), 0, 1700); e["h"] = round(1000 * sh[0] / sh[1])
            elif e["e"] == "quebra": e["arq"] = f"q_{s}.png"; e["h"] = e.get("alt", 900); papel(d / e["arq"], 900, e["h"], r, 4, (226, 240, 246)); e.setdefault("x", 90)
            elif e["e"] == "pagina": e["arq"] = f"p_{s}.png"; e["w"], e["h"] = papel(d / e["arq"], 900, e.get("alt", 930), r, 4, (226, 240, 246)); e.setdefault("x", 70)
            elif e["e"] == "etiqueta": e["w"] = int(ImageFont.truetype(str(NUC / "AtkinsonHyperlegibleNext-Bold.ttf"), 36).getlength(e["texto"]) + 3.6 * len(e["texto"])) + 44; e["h"] = 66
    return plano
