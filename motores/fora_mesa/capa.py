"""Capa do motor FORA: mesma mesa, mesmo recorte de abertura, titulo em tiras. Texto dentro da area segura da grade (y 300 a 1620)."""


def plano_capa(plano, cfg):
    q = cfg["cover_quadro"]; rec = dict(next(e for c in plano["cenas"].values() for e in c["elementos"] if e["e"] in ("recorte", "foto", "tela"))); k = dict(plano.get("capa_motor") or {}); dxs = k.pop("dx", None) or (-60, 40, 0); rec.update(k); rec.update(em=0, x=rec.get("x", 95), y=k.get("y", 430)); rec.pop("sai", None); rec.pop("pedacos", None); rec.pop("estacao", None)
    if rec["e"] == "tela": rec.update(e="foto", w=k.get("w", 880), x=k.get("x", 100), caixa=k.get("caixa") or rec.get("caixa"))
    el = [{"e": "etiqueta", "texto": q["kicker"], "x": 86, "y": 335, "em": 0, "rot": -1.2, "z": 70}, rec]; n = len(q["big"]); y0, dy = (1040, 165) if n < 3 else (905, 152)   # titulo de 3 linhas sobe para caber na area segura
    for i, t in enumerate(q["big"]): el.append({"e": "tira", "id": f"c{i}", "texto": t, "y": y0 + i * dy, "dx": dxs[i % len(dxs)], "rot": (-2.2, 1.6, -1.2)[i % 3], "fs": 124, "em": 0, **({"cor": "laranja"} if i == n - 1 else {})})
    y = y0 + n * dy + 40; el.append({"e": "etiqueta", "texto": q["tagline"], "x": 150, "y": y, "em": 0, "rot": .8, "z": 71}); el.append({"e": "etiqueta", "texto": cfg["reference"], "x": 150, "y": y + 88, "em": 0, "rot": -.6, "z": 72})
    return {"motor": plano["motor"], "paleta": plano.get("paleta", "papel"), "obras": plano["obras"], "estacoes": {"A": [0, 0]}, "cenas": {"S01": {"estacao": "A", "camera": {"zoom": [1, 1], "giro": 0}, "elementos": el}}}
