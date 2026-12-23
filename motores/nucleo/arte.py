"""Nucleo dos motores: tratamento de imagem compartilhado (recorte, fundo, papel, ruido). Nenhum motor importa outro motor."""
import cv2, numpy as np
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
_s = {}


def abrir(path, caixa=None, maxw=2600):
    im = Image.open(path).convert("RGB")
    if caixa: W, H = im.size; im = im.crop((int(caixa[0] * W), int(caixa[1] * H), int(caixa[2] * W), int(caixa[3] * H)))
    if im.width > maxw: im = im.resize((maxw, round(im.height * maxw / im.width)), Image.LANCZOS)
    return np.asarray(im)[..., ::-1].copy()


def mascara(im, lo=60, hi=140, apagar=(), minimo=.004, faixa=None, fecho=None):
    """Recorte da figura (isnet). apagar: poligonos normalizados que saem do recorte (ex.: borda de escudo que parece asa)."""
    from rembg import new_session, remove
    if "s" not in _s: _s["s"] = new_session("isnet-general-use")
    m = np.asarray(remove(Image.fromarray(im[..., ::-1]), session=_s["s"], only_mask=True)).astype(np.float32)
    if faixa: m = m.copy(); m[:, :int(faixa[0] * m.shape[1])] = 0; m[:, int(faixa[1] * m.shape[1]):] = 0
    k = (fecho or max(9, im.shape[1] // 40)) | 1
    for f in (1, .5, .25, .12):   # pintura muito escura: afrouxa o limiar ate a figura aparecer
        a = np.clip((m - lo * f) / ((hi - lo) * f), 0, 1); b = cv2.morphologyEx((a > .5).astype(np.uint8), cv2.MORPH_CLOSE, np.ones((k, k))); cs, _ = cv2.findContours(b, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
        o = np.zeros_like(b)
        maior = max([cv2.contourArea(c) for c in cs] or [0])
        for c in cs:   # ilhas soltas (menos de 12% da figura principal) saem do recorte
            if cv2.contourArea(c) > max(b.size * minimo, maior * .12): cv2.drawContours(o, [c], -1, 1, -1)
        if o.mean() > .12: break
    assert o.mean() > .03, "recorte vazio: ajuste caixa/limiar ou use foto"
    o = cv2.GaussianBlur(cv2.erode(o, np.ones((3, 3))).astype(np.float32), (0, 0), 1.6)
    if apagar:
        z = np.zeros_like(b); H, W = b.shape
        for p in apagar: cv2.fillPoly(z, [np.array([[x * W, y * H] for x, y in p], np.int32)], 1)
        o *= 1 - cv2.GaussianBlur(z.astype(np.float32), (0, 0), 2.2)
    return o


def perto(im, pol, macio=False):
    """Mascara da figura da frente a partir de um contorno aproximado (pontos 0..1). Serve para pintura escura, onde o recorte automatico falha.
    Ordem: isnet so na regiao do contorno, com as sombras abertas (borda fina de cabelo e braco); se falhar, grabCut; se ele se perder ou macio=True, o contorno com borda suave."""
    H, W = im.shape[:2]
    if not macio:
        r = _isnet_na_regiao(im, pol)
        if r is not None: print("VNC_RECORTE isnet"); return r
    f = 600 / W; s = cv2.resize(im, None, fx=f, fy=f, interpolation=cv2.INTER_AREA); h, w = s.shape[:2]
    z = np.zeros((h, w), np.uint8); cv2.fillPoly(z, [np.array([[x * w, y * h] for x, y in pol], np.int32)], 1); r = z.astype(np.float32)
    if not macio:
        k = max(5, w // 60) | 1; ext = cv2.dilate(z, np.ones((k, k))); nuc = cv2.erode(z, np.ones((k * 2 + 1, k * 2 + 1)))
        g = np.where(ext == 0, cv2.GC_BGD, np.where(z == 0, cv2.GC_PR_BGD, cv2.GC_PR_FGD)).astype(np.uint8); g[nuc > 0] = cv2.GC_FGD
        cv2.setRNGSeed(7); cv2.grabCut(s, g, None, np.zeros((1, 65)), np.zeros((1, 65)), 6, cv2.GC_INIT_WITH_MASK)
        m = cv2.morphologyEx(np.isin(g, (1, 3)).astype(np.uint8), cv2.MORPH_CLOSE, np.ones((7, 7)))
        if .45 * z.sum() < m.sum() < 1.6 * z.sum(): r = m.astype(np.float32); macio = False
        else: macio = True
    print("VNC_RECORTE", "contorno suave" if macio else "grabcut")
    return cv2.GaussianBlur(cv2.resize(r, (W, H), interpolation=cv2.INTER_LINEAR), (0, 0), W / (70 if macio else 330))


def _isnet_na_regiao(im, pol):
    from rembg import new_session, remove
    H, W = im.shape[:2]; xs, ys = [p[0] for p in pol], [p[1] for p in pol]; mx, my = (max(xs) - min(xs)) * .18, (max(ys) - min(ys)) * .1
    x0, x1, y0, y1 = int(max(0, min(xs) - mx) * W), int(min(1, max(xs) + mx) * W), int(max(0, min(ys) - my) * H), int(min(1, max(ys) + my) * H); c = im[y0:y1, x0:x1]
    if "s" not in _s: _s["s"] = new_session("isnet-general-use")
    z = np.zeros((H, W), np.uint8); cv2.fillPoly(z, [np.array([[x * W, y * H] for x, y in pol], np.int32)], 1); k = max(9, int(W * .05)) | 1; zc = z[y0:y1, x0:x1]; lim = cv2.GaussianBlur(cv2.dilate(zc, np.ones((k, k))).astype(np.float32), (0, 0), W / 150)
    l = c.astype(np.float32) / 255; best = None
    for g in (1, .55):   # sombra aberta ajuda em pintura escura
        v = (255 * np.clip(l / max(.2, np.percentile(l, 99.5)), 0, 1) ** g).astype(np.uint8); m = np.asarray(remove(Image.fromarray(v[..., ::-1].copy()), session=_s["s"], only_mask=True)).astype(np.float32) / 255; m = np.clip((m - .25) / .5, 0, 1) * lim
        n, lb, st, _ = cv2.connectedComponentsWithStats((m > .5).astype(np.uint8))
        if n < 2: continue
        i = 1 + int(np.argmax(st[1:, 4])); m = m * cv2.GaussianBlur(cv2.dilate((lb == i).astype(np.uint8), np.ones((9, 9))).astype(np.float32), (0, 0), 2)
        q = ((m > .5) & (zc > 0)).sum() / max(1, zc.sum())   # quanto do contorno foi reconhecido como figura
        if q > .55 and (best is None or q > best[0]): best = (q, m)
    if best is None: return None
    o = np.zeros((H, W), np.float32); o[y0:y1, x0:x1] = cv2.GaussianBlur(cv2.erode(best[1], np.ones((3, 3))), (0, 0), 1.4); return o


def fundo(im, a, sigma=20):
    """Pintura sem a figura, desfocada (profundidade de campo)."""
    q = 300 / max(im.shape); h = cv2.dilate((a > .05).astype(np.uint8), np.ones((25, 25))) * 255
    sm = cv2.resize(im, None, fx=q, fy=q, interpolation=cv2.INTER_AREA); hs = cv2.resize(h, (sm.shape[1], sm.shape[0]), interpolation=0)
    o = cv2.resize(cv2.inpaint(sm, hs, 5, cv2.INPAINT_TELEA), (im.shape[1], im.shape[0]), interpolation=cv2.INTER_CUBIC)
    k = cv2.GaussianBlur(h, (0, 0), 12)[..., None] / 255.; r = (im * (1 - k) + o * k).astype(np.uint8)
    if sigma:
        s = cv2.resize(r, None, fx=.25, fy=.25, interpolation=cv2.INTER_AREA); r = cv2.resize(cv2.GaussianBlur(s, (0, 0), sigma / 4), (im.shape[1], im.shape[0]), interpolation=cv2.INTER_CUBIC)
    return r


def pb(im, sh=(20, 12, 8), hi=(236, 222, 214), g=1.25):
    l = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY).astype(np.float32); lo, h = np.percentile(l, (1, 99.5)); l = (np.clip((l - lo) / (h - lo + 1e-6), 0, 1) ** g)[..., None]
    return (np.array(sh) * (1 - l) + np.array(hi) * l).astype(np.uint8)


def png(path, im, a): cv2.imwrite(str(path), np.dstack([im, (np.clip(a, 0, 1) * 255).astype(np.uint8)]))
def jpg(path, im): cv2.imwrite(str(path), im, [1, 93])


def ruido(h, w, ss, r):
    o = np.zeros((h, w), np.float32)
    for s, a in ss: o += a * cv2.resize(r.normal(0, 1, (max(2, h // s), max(2, w // s))).astype(np.float32), (w, h), interpolation=cv2.INTER_CUBIC)
    return o


def comuns(d):
    """Texturas comuns: grao e nevoa."""
    r = np.random.default_rng(4); cv2.imwrite(str(d / "grao.png"), np.clip(r.normal(128, 26, (1920, 1080)), 0, 255).astype(np.uint8))
    n = np.clip(ruido(1200, 2400, ((300, 1), (120, .6), (50, .35), (20, .15)), r) * .32 + .35, 0, 1) * np.clip(np.sin(np.linspace(0, np.pi, 1200))[:, None] * 1.3, 0, 1)
    cv2.imwrite(str(d / "nevoa.png"), np.dstack([np.full((1200, 2400, 3), 255, np.uint8), (n * 150).astype(np.uint8)]))
