"""Capa do motor FORA: a mesma mesa, foto e titulo em tiras. Texto dentro da area segura da grade (y 300 a 1620).
Seis composicoes (dono, 30/12/2026: "a questao de variar serve para as capas tambem"): a do video sorteado ou, nos feitos na Mesa, a de `capa_motor.modelo`. Nunca igual as 3 ultimas."""
MODELOS = ("mesa", "julgamento", "quebracabeca", "mural", "pintura", "dossie")


def _fotos(plano, n, primeira):
    """n fotos diferentes do proprio episodio, comecando pela da abertura."""
    r = [primeira]
    for c in plano["cenas"].values():
        for e in c["elementos"]:
            if e["e"] == "foto" and e["obra"] not in [x["obra"] for x in r] and len(r) < n: r.append({k: v for k, v in e.items() if k in ("e", "obra", "caixa", "gama")})
    return r


def plano_capa(plano, cfg):
    q = cfg["cover_quadro"]; k = dict(plano.get("capa_motor") or {}); mo = k.pop("modelo", None) or plano.get("montagem", "mesa"); outras = k.pop("fotos", None); dxs = k.pop("dx", None) or (-60, 40, 0)
    assert mo in MODELOS, f"capa desconhecida: {mo}"
    rec = dict(next(e for c in plano["cenas"].values() for e in c["elementos"] if e["e"] in ("recorte", "foto", "tela"))); rec.update(k); rec.update(em=0, x=rec.get("x", 95), y=k.get("y", 430)); [rec.pop(a, None) for a in ("sai", "pedacos", "estacao", "desce")]
    if rec["e"] == "tela": rec.update(e="foto", w=k.get("w", 880), x=k.get("x", 100), caixa=k.get("caixa") or rec.get("caixa"))
    n = len(q["big"]); y0, dy = (1040, 165) if n < 3 else (905, 152); topo = mo in ("mural", "dossie"); x = {}   # titulo de 3 linhas sobe para caber na area segura
    if topo: y0, dy = 425, 150
    ft = [{a: b for a, b in f.items() if a in ("e", "obra", "caixa", "gama", "apagar", "limiar")} for f in _fotos(plano, 3, rec)]
    if outras: ft = [ft[0]] + [{"e": "foto", **f} for f in outras]
    por = lambda f, x, y, w, rot, z, **m: {**f, "x": x, "y": y, "w": w, "rot": rot, "z": z, "em": 0, **m}
    if mo == "mesa" or (mo in ("julgamento", "mural") and len(ft) < 2): fs = [rec]
    elif mo == "julgamento": fs = [por(ft[0], 30, 415, 600, -3.2, 5), por(ft[1], 455, 560, 595, 3, 6)]
    elif mo == "quebracabeca": fs = [por({**ft[0], "e": "foto"}, 100, 440, 880, -1.2, 5, pedacos=True, em=4.86)]
    elif mo == "pintura": fs = [por({**ft[0], "e": "foto"}, 8, 362, 1064, 0, 5)]
    elif mo == "dossie": fs = [por({**ft[0], "e": "foto"}, 190, y0 + n * dy + 60, 700, 2.2, 5)]; x = {"capa_pasta": y0 + n * dy - 40}
    else:
        b = y0 + n * dy; fs = [por(f, *p) for f, p in zip(ft, ((40, b + 20, 500, -3, 5), (545, b + 50, 490, 2.6, 6), (530, b + 405, 470, -1, 7)))]
    if mo == "pintura": y0, dy = (1090, 150) if n < 3 else (985, 142)
    es = [{a: b for a, b in e.items() if a in ("e", "obra", "forca", "ponto", "caixa")} for c in plano["cenas"].values() for e in c["elementos"] if e["e"] == "estampa"][:1]   # mesa forrada tambem na capa (dono, 30/12/2026 21:33)
    el = [*es, {"e": "etiqueta", "texto": q["kicker"], "x": 86, "y": 335, "em": 0, "rot": -1.2, "z": 90}, *fs]
    if mo == "mesa": pass
    else: dxs = {"julgamento": (0, 0, 0), "quebracabeca": (-15, 15, 0), "mural": (-15, 0, 15), "pintura": (-15, 0, 15), "dossie": (0, 0, 0)}[mo]
    for i, t in enumerate(q["big"]): el.append({"e": "tira", "id": f"c{i}", "texto": t, "y": y0 + i * dy, "dx": dxs[i % len(dxs)], "rot": (-2.2, 1.6, -1.2)[i % 3], "fs": 124, "em": 0, "z": 60 + i, **({"cor": "laranja"} if i == n - 1 else {})})
    y = 1450 if topo else min(1466, y0 + n * dy + 40); lx = 56 if mo == "mural" else 90 if mo == "dossie" else 150; el.append({"e": "etiqueta", "texto": q["tagline"], "x": lx, "y": y, "em": 0, "rot": .8, "z": 91}); el.append({"e": "etiqueta", "texto": cfg["reference"], "x": lx, "y": y + 88, "em": 0, "rot": -.6, "z": 92})
    return {**x, "motor": plano["motor"], "paleta": plano.get("paleta", "papel"), "obras": plano["obras"], "estacoes": {"A": [0, 0]}, "cenas": {"S01": {"estacao": "A", "camera": {"zoom": [1, 1], "giro": 0}, "elementos": el}}}
