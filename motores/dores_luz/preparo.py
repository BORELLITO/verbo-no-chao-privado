"""Preparo do motor DORES: preto e branco frio, figura separada do fundo, fonte de luz pintada de ouro. So usa motores.nucleo."""
import cv2, numpy as np
from motores.nucleo import arte as A


def silhueta(im, pol, lim):
    """Recorte de figura escura contra ceu claro (arvore, rocha, gente de costas): dentro do contorno, so o que for mais escuro que lim. Guarda galho e cabelo, que o recorte comum perde."""
    h, w = im.shape[:2]; z = np.zeros((h, w), np.uint8); cv2.fillPoly(z, [np.array([[x * w, y * h] for x, y in pol], np.int32)], 1)
    l = cv2.GaussianBlur(im.astype(np.float32).max(2), (0, 0), max(.8, w / 1100)); return cv2.GaussianBlur(z.astype(np.float32), (0, 0), w / 90) * np.clip((lim - l) / 28 + .5, 0, 1)


def margem(im, m):
    """Aumenta a pintura com a propria parede ou o proprio ceu, desfocados: [esq, topo, dir, base] em fracao do tamanho. Da espaco para por a pessoa ao lado da luz. So onde a borda e lisa."""
    h, w = im.shape[:2]; e, t, d, b = int(m[0] * w), int(m[1] * h), int(m[2] * w), int(m[3] * h); o = cv2.copyMakeBorder(im, t, b, e, d, cv2.BORDER_REPLICATE); s = max(8, w / 14)
    k = np.zeros(o.shape[:2], np.float32); k[t:t + h, e:e + w] = 1; k = cv2.GaussianBlur(cv2.erode(cv2.copyMakeBorder(k, 1, 1, 1, 1, cv2.BORDER_REPLICATE), np.ones((int(s) | 1, int(s) | 1)))[1:-1, 1:-1], (0, 0), s / 2.5)
    q = cv2.resize(cv2.GaussianBlur(cv2.resize(o, None, fx=.25, fy=.25, interpolation=cv2.INTER_AREA), (0, 0), s / 4), (o.shape[1], o.shape[0]), interpolation=cv2.INTER_CUBIC)
    g = np.random.default_rng(3).normal(0, 1, o.shape[:2]).astype(np.float32); g = cv2.GaussianBlur(g, (0, 0), 1.2) * 9   # textura leve: a margem nao pode parecer plastico
    return (o * k[..., None] + (q + g[..., None]) * (1 - k[..., None])).clip(0, 255).astype(np.uint8)


def preparar(plano, obra_path, d):
    for s, c in plano["cenas"].items():
        m = plano["obras"][c["obra"]]; im = A.abrir(obra_path(c["obra"]), c.get("caixa") or m.get("caixa"), 1700); f, r = f"{s}_f.jpg", f"{s}_r.png"; g = c.get("gama", 1.35)
        if c.get("margem"): im = margem(im, c["margem"])
        c["arqs"] = {"f": f, "r": r, "p": im.shape[0] / im.shape[1]}
        if c["tipo"] == "figura":
            
            try: a = A.mascara(im, *(c.get("limiar") or (60, 140)), apagar=c.get("apagar") or ())
            except AssertionError as e: raise AssertionError(f"{s}: {e} (ou troque o tipo para paisagem)") from None
            A.png(d / r, A.pb(im, g=g, hi=c.get("claro") or (236, 222, 214)), a)
            b = A.fundo(im, a, 45); h = int(b.shape[1] * 16 / 9)
            if b.shape[0] < h: b = cv2.copyMakeBorder(b, 0, h - b.shape[0], 0, 0, cv2.BORDER_REPLICATE)
            A.jpg(d / f, cv2.resize(A.pb(b[:h], g=1.5), (1080, 1920)))
        else:
            b = A.pb(im, hi=c.get("claro") or (236, 222, 214), g=c.get("gama", .95))
            if c.get("perto"):   # figura da frente em camada propria: anda mais que o fundo e fica na frente da luz
                a = silhueta(im, c["perto"], c["silhueta"]) if c.get("silhueta") else A.perto(im, c["perto"], c.get("macio", False)); c["arqs"]["n"] = f"{s}_n.png"; A.png(d / c["arqs"]["n"], b, a); b = A.fundo(b, a, 0)
            A.jpg(d / f, b)
            if c["tipo"] == "janela":   # so a area da fonte de luz ganha ouro: retangulo normalizado + claridade
                x0, y0, x1, y1 = c["fonte"]; H, W = im.shape[:2]; l = im.astype(np.float32).max(2); w = np.zeros((H, W), np.float32); w[int(y0 * H):int(y1 * H), int(x0 * W):int(x1 * W)] = 1
                w = cv2.GaussianBlur(w, (0, 0), W / 80) * np.clip((l - c.get("corte", 60)) / 90, 0, 1); o = np.clip(l / 255 * 1.35, 0, 1) ** 1.2; A.png(d / r, np.dstack([o * 70, o * 165, o * 250]).clip(0, 255).astype(np.uint8), w)
    return plano
