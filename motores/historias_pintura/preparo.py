"""Preparo do motor HISTORIAS: pintura em cor plena; separa a figura da frente para titulo atras, foco e travessia. So usa motores.nucleo."""
import cv2
import numpy as np
from motores.nucleo import arte as A


def clarear(im, g):
    """Abre pintura muito escura sem estourar a luz nem mudar a cor. g = gama (< 1 abre as sombras) ou [gama, preto, branco]: preto e branco esticam a luz e mantem o fundo escuro, sem lavar."""
    g, p, b = g if isinstance(g, (list, tuple)) else (g, 0, 1)
    x = im.astype(np.float32) / 255; l = x.max(2, keepdims=True); n = np.clip((l - p) / (b - p), 0, 1) ** g; return (255 * np.clip(x * n / np.clip(l, .02, 1), 0, 1)).astype(np.uint8)


def preparar(plano, obra_path, d):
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
    return plano
