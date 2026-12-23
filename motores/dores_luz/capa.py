"""Capa do motor DORES: a cena do versiculo com a luz plena e o titulo do episodio em letra grande. Titulo entre y 1010 e 1620 (area segura da grade)."""


def plano_capa(plano, cfg):
    k = plano.get("capa_motor") or {}; s = k.get("cena") or next(s for s, c in plano["cenas"].items() if c.get("verso"))
    c = {**plano["cenas"][s], "z0": 1, "z1": 1, "verso": "S01", **(k.get("ajuste") or {})}
    return {"motor": plano["motor"], "luz": plano["luz"], "obras": plano["obras"], "cenas": {"S01": c},
            "capa_texto": {"quadro": f"DORES DA VIDA · EPISÓDIO {cfg['number']}", "linhas": cfg["title_lines"], "ref": cfg["reference"]}}
