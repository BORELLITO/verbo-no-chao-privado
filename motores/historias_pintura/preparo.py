"""Preparo do motor HISTORIAS: pintura em cor plena; separa a figura da frente para titulo atras, foco e travessia. So usa motores.nucleo."""
import cv2
import numpy as np
from motores.nucleo import arte as A


def clarear(im, g):
    """Abre pintura muito escura sem estourar a luz nem mudar a cor. g = gama (< 1 abre as sombras) ou [gama, preto, branco]: preto e branco esticam a luz e mantem o fundo escuro, sem lavar."""
    g, p, b = g if isinstance(g, (list, tuple)) else (g, 0, 1)
    x = im.astype(np.float32) / 255; l = x.max(2, keepdims=True); n = np.clip((l - p) / (b - p), 0, 1) ** g; return (255 * np.clip(x * n / np.clip(l, .02, 1), 0, 1)).astype(np.uint8)


def texturas(m, d):
    """Materiais das montagens, desenhados aqui (sem foto de ninguem): folha de ouro, veludo e parede de museu. Sempre iguais: semente fixa."""
    r = np.random.default_rng(7); J = lambda n, c: cv2.imwrite(str(d / n), c.clip(0, 255).astype(np.uint8), [1, 91])
    if m in ("galeria", "retabulo", "mosaico"):
        h = 1400; v = np.clip(.62 + .16 * A.ruido(h, h, ((160, .5), (40, .35), (9, .3), (2, .25)), r), 0, 1.15); q = np.zeros((h, h), np.float32); q[::140] = 1; q[:, ::140] = 1; v = v - .5 * cv2.GaussianBlur(q, (0, 0), 1.5)
        J("ouro.jpg", np.stack([40 + 70 * v, 92 + 110 * v, 140 + 115 * v], 2) * np.clip(v + .25, 0, 1.1)[..., None])
    if m == "teatro":
        h, w = 1500, 760; x, y = np.linspace(0, 1, w)[None], np.linspace(0, 1, h)[:, None]; f = x * 9.5 + .1 * np.sin(y * 5 + x * 7) + .02 * A.ruido(h, w, ((200, 1),), r); l = np.clip((.5 + .5 * np.sin(2 * np.pi * f)) ** 1.5 * .85 + .1 + .1 * np.sin(2 * np.pi * f * 2.03 + 1) + .025 * A.ruido(h, w, ((3, 1), (1, .7)), r), 0, 1.1) * (1 - .3 * y)
        g = np.clip(1 - np.abs(np.arange(w) - (w - 46)) / 20, 0, 1)[None, :, None] ** .5; o = np.stack([60 + 60 * l, 120 + 90 * l, 165 + 85 * l], 2) * (.6 + .4 * np.sin(y * h / 3.2))[..., None]; J("veludo.jpg", np.stack([18 + 30 * l, 8 + 22 * l, 34 + 168 * l], 2) * (1 - g) + o * g)
    if m == "galeria":
        h = 1200; Y, X = np.mgrid[0:h, 0:h] / 150.; a, b = (X % 2) - 1, ((Y * .75) % 2) - 1; k = np.cos(2 * np.pi * (np.hypot(a, b) * 1.6 + .25 * np.cos(5 * np.arctan2(b, a)))); v = .55 + .16 * cv2.GaussianBlur(((k > .25) & (np.abs(np.sin(np.pi * X) * np.sin(np.pi * Y * .75)) > .08)).astype(np.float32), (0, 0), 1.4) + .05 * A.ruido(h, h, ((2, .5), (1, .5)), r); J("parede.jpg", np.stack([30 * v, 26 * v, 92 * v], 2) * 1.15)


PROF = ("onnx-community/depth-anything-v2-small", "4472b7362082ad9968fee890ca0f1e5aca36b93d")   # Apache-2.0, versao fixa


def _rede(x):
    import onnxruntime as ort
    from huggingface_hub import hf_hub_download
    if not hasattr(_rede, "s"): _rede.s = ort.InferenceSession(hf_hub_download(PROF[0], "onnx/model.onnx", revision=PROF[1]), providers=["CPUExecutionProvider"])
    return _rede.s.run(None, {_rede.s.get_inputs()[0].name: x})[0].squeeze()


def profundidade(im):
    """Mapa de distancia (255 = perto) e da vez de sair na troca, com a borda presa ao contorno das figuras (filtro guiado) para nada esticar."""
    h, w = im.shape[:2]; k = 518 / min(h, w); H, W = (min(1036, max(14, round(v * k / 14) * 14)) for v in (h, w))
    x = cv2.resize(im, (W, H), interpolation=cv2.INTER_AREA)[..., ::-1].astype(np.float32) / 255; x = ((x - (.485, .456, .406)) / (.229, .224, .225)).transpose(2, 0, 1)[None].astype(np.float32)
    z = _rede(x).astype(np.float32); a, b = np.percentile(z, (2, 98)); z = np.clip((z - a) / max(b - a, 1e-4), 0, 1)
    f = min(1, 1100 / max(h, w)); g = cv2.cvtColor(cv2.resize(im, (round(w * f), round(h * f)), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2GRAY).astype(np.float32) / 255; z = cv2.resize(z, g.shape[::-1], interpolation=cv2.INTER_CUBIC)
    try: fig = cv2.resize(A.mascara(im), g.shape[::-1], interpolation=cv2.INTER_AREA)   # a figura inteira sai junta: cabeca e corpo com a mesma vez
    except AssertionError: fig = np.zeros_like(g)
    z = cv2.dilate(z, np.ones((5, 5))); r = (19, 19); m = lambda v: cv2.blur(v, r); mg, mz = m(g), m(z); A_ = (m(g * z) - mg * mz) / (m(g * g) - mg * mg + 1e-3); z = np.clip(m(A_) * g + m(mz - A_ * mg), 0, 1); b = lambda v, q: cv2.GaussianBlur(v, (0, 0), q)
    fig = np.clip((b(fig, 12) - .35) / .3, 0, 1); grupo = b(np.maximum(fig, np.clip((b(z, 10) - .38) / .2, 0, 1)), 7)   # quem esta perto sai junto, com borda redonda e macia
    vez = .55 * b(z, 10) * (1 - grupo) + .86 * grupo
    return (255 * np.dstack([z * 0, vez, z])).clip(0, 255).astype(np.uint8)   # BGR: vermelho = distancia, verde = vez de sair


def preparar(plano, obra_path, d):
    if plano.get("montagem") or plano.get("capa_modelo"): texturas(plano.get("montagem") or plano["capa_modelo"], d)
    for s, c in plano["cenas"].items():
        m = plano["obras"][c["obra"]]; im = A.abrir(obra_path(c["obra"]), c.get("caixa") or m.get("caixa"), 2600)
        if m.get("luz"): im = clarear(im, m["luz"])
        f, r = f"{s}_f.jpg", f"{s}_r.png"; c["arqs"] = {"f": f, "r": r, "w": im.shape[1], "h": im.shape[0]}
        fr = c.get("frente")
        if fr:
            a = A.perto(im, fr["perto"]) if fr.get("perto") else A.mascara(im, *(fr.get("limiar") or (60, 140)), apagar=fr.get("apagar") or (), faixa=fr.get("faixa"), fecho=fr.get("fecho"))
            if fr.get("cheio"):   # objeto inteirico (barco, casa): o miolo do contorno nunca fica vazado
                h, w = a.shape; z = np.zeros((h, w), np.uint8); cv2.fillPoly(z, [np.array([[x * w, y * h] for x, y in fr["perto"]], np.int32)], 1); k = max(5, w // 110) | 1
                a = np.maximum(a, cv2.GaussianBlur(cv2.erode(z, np.ones((k, k))).astype(np.float32), (0, 0), max(1.5, w / 700)))
            A.png(d / r, im, a); A.jpg(d / f, A.fundo(im, a, fr.get("desfoque", 0)))
        else: A.jpg(d / f, im)
        if plano.get("montagem") == "profundidade" and not fr: c["arqs"]["z"] = f"{s}_z.png"; cv2.imwrite(str(d / c["arqs"]["z"]), profundidade(im))
    return plano
