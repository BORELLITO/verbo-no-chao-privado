"""Capa do motor HISTORIAS: a cena de abertura (rosto com o nome atras da figura) e o titulo embaixo, dentro da area segura (ate y 1620). A composicao segue a montagem sorteada (dono, 30/12/2026): montagem nao repete nas 3 ultimas, capa tambem nao."""


def plano_capa(plano, cfg):
    k = plano.get("capa_motor") or {}; s = k.get("cena") or next(iter(plano["cenas"]))
    c = {**plano["cenas"][s], "tipo": "revelar", "saida": "fusao", **(k.get("ajuste") or {})}
    if c.get("frente"): c["frente"] = {**c["frente"], "y0": 740, "y1": 740, **((k.get("ajuste") or {}).get("frente") or {})}   # rosto acima do titulo
    for x in ("foco", "harpa", "fogo", "verso"): c.pop(x, None)
    return {"motor": plano["motor"], "obras": plano["obras"], "passagem": "", "capa_modelo": k.get("modelo") or plano.get("montagem", "dentro"), "cenas": {"S01": c},
            "capa_texto": {"quadro": f"HISTÓRIAS DA BÍBLIA · EPISÓDIO {cfg['number']}", "linhas": k.get("linhas") or cfg["title_lines"], "ref": cfg["reference"]}}
