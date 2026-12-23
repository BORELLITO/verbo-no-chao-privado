"""Preparo do motor HISTORIAS: pintura em cor plena; separa a figura da frente para titulo atras, foco e travessia. So usa motores.nucleo."""
from motores.nucleo import arte as A


def preparar(plano, obra_path, d):
    for s, c in plano["cenas"].items():
        m = plano["obras"][c["obra"]]; im = A.abrir(obra_path(c["obra"]), c.get("caixa") or m.get("caixa"), 2600); f, r = f"{s}_f.jpg", f"{s}_r.png"; c["arqs"] = {"f": f, "r": r, "w": im.shape[1], "h": im.shape[0]}
        fr = c.get("frente")
        if fr:
            a = A.mascara(im, *(fr.get("limiar") or (60, 140)), apagar=fr.get("apagar") or (), faixa=fr.get("faixa"), fecho=fr.get("fecho"))
            A.png(d / r, im, a); A.jpg(d / f, A.fundo(im, a, fr.get("desfoque", 0)))
        else: A.jpg(d / f, im)
    return plano
