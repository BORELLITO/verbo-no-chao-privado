"""Capa do motor DORES: a cena do versiculo com a luz plena e o titulo do episodio em letra grande. Titulo entre y 1010 e 1620 (area segura da grade)."""


def plano_capa(plano, cfg):
    k = plano.get("capa_motor") or {}; s = k.get("cena") or next(s for s, c in plano["cenas"].items() if c.get("verso"))
    m = plano.get("montagem"); c = {**plano["cenas"][s], "z0": 1, "z1": 1, "verso": "S01", **(k.get("ajuste") or {})}; x = {}
    if m == "pintura": c = {**c, "vai": [], "abre": 1, "zoom": c["zoom"], "z1": c["zoom"]} if k.get("ajuste") else {**c, "vai": [], "abre": 1, "zoom": 1.25, "z1": 1.25}; x = {"montagem": m}   # a mesma obra do video, com a luz aberta
    if m == "costas" and not c.get("sem_pessoa"): x = {"montagem": m, "pessoa": plano["pessoa"]}
    c = {a: b for a, b in c.items() if a not in ("em", "entra")}
    return {**x, "capa_dx": k.get("desloca", 0), "capa_modelo": k.get("modelo") or plano.get("montagem", "cenas"), "motor": plano["motor"], "luz": plano["luz"], "obras": plano["obras"], "cenas": {"S01": c},
            "capa_texto": {"quadro": f"DORES DA VIDA · EPISÓDIO {cfg['number']}", "linhas": cfg["title_lines"], "ref": cfg["reference"]}}
