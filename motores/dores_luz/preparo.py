"""Preparo do motor DORES: preto e branco frio, figura separada do fundo, fonte de luz pintada de ouro. So usa motores.nucleo."""
import cv2, numpy as np
from motores.nucleo import arte as A


def preparar(plano, obra_path, d):
    for s, c in plano["cenas"].items():
        m = plano["obras"][c["obra"]]; im = A.abrir(obra_path(c["obra"]), c.get("caixa") or m.get("caixa"), 1700); f, r = f"{s}_f.jpg", f"{s}_r.png"; g = c.get("gama", 1.35)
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
                a = A.perto(im, c["perto"], c.get("macio", False)); c["arqs"]["n"] = f"{s}_n.png"; A.png(d / c["arqs"]["n"], b, a); b = A.fundo(b, a, 0)
            A.jpg(d / f, b)
            if c["tipo"] == "janela":   # so a area da fonte de luz ganha ouro: retangulo normalizado + claridade
                x0, y0, x1, y1 = c["fonte"]; H, W = im.shape[:2]; l = im.astype(np.float32).max(2); w = np.zeros((H, W), np.float32); w[int(y0 * H):int(y1 * H), int(x0 * W):int(x1 * W)] = 1
                w = cv2.GaussianBlur(w, (0, 0), W / 80) * np.clip((l - c.get("corte", 60)) / 90, 0, 1); o = np.clip(l / 255 * 1.35, 0, 1) ** 1.2; A.png(d / r, np.dstack([o * 70, o * 165, o * 250]).clip(0, 255).astype(np.uint8), w)
    return plano
