"""Preparo do motor HISTORIAS: pintura em cor plena; separa a figura da frente para titulo atras, foco e travessia. So usa motores.nucleo."""
import numpy as np
from motores.nucleo import arte as A


def clarear(im, g):
    """Abre as sombras de pintura muito escura (gama g < 1), sem estourar a luz nem mudar a cor."""
    x = im.astype(np.float32) / 255; l = x.max(2, keepdims=True); return (255 * np.clip(x * np.clip(l, .02, 1) ** (g - 1), 0, 1)).astype(np.uint8)


def preparar(plano, obra_path, d):
    for s, c in plano["cenas"].items():
        m = plano["obras"][c["obra"]]; im = A.abrir(obra_path(c["obra"]), c.get("caixa") or m.get("caixa"), 2600)
        if m.get("luz"): im = clarear(im, m["luz"])
        f, r = f"{s}_f.jpg", f"{s}_r.png"; c["arqs"] = {"f": f, "r": r, "w": im.shape[1], "h": im.shape[0]}
        fr = c.get("frente")
        if fr:
            a = A.perto(im, fr["perto"]) if fr.get("perto") else A.mascara(im, *(fr.get("limiar") or (60, 140)), apagar=fr.get("apagar") or (), faixa=fr.get("faixa"), fecho=fr.get("fecho"))
            A.png(d / r, im, a); A.jpg(d / f, A.fundo(im, a, fr.get("desfoque", 0)))
        else: A.jpg(d / f, im)
    return plano
