"""Montagem de cada FORA DO CONTEXTO: sempre sorteada, nunca igual a nenhuma das 3 ultimas (dono, 26/12/2026). O estilo visual nao muda.
  python tools/vnc_montagem.py escolher <EP>          sorteio repetivel (semente = episodio), com preferencia para as menos usadas
  python tools/vnc_montagem.py catalogo               as montagens, a ideia de cada uma e quantas vezes ja foi usada
  python tools/vnc_montagem.py exemplo <EP> <montagem> <saida.json>   converte um plano 'mesa' em outra montagem (ponto de partida e prova; nao vira episodio sozinho)"""
import copy, hashlib, json, random, re, sys
from pathlib import Path
R = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(R))
RESERVAM = ("EM_CRIACAO", "PRONTO_PARA_ASSISTIR", "FEITO_ANTES_DA_LINHA")
ler = lambda p: json.loads(Path(p).read_text(encoding="utf8"))
regra = lambda root=R: ler(root / "contracts/vnc_montagens_v1.json")
num = lambda e: int(re.search(r"\d+", str(e)).group())


def historico(ep, root=R):
    """[(episodio, montagem)] do mais novo ao mais antigo: aprovados e em andamento (reserva), sem o proprio."""
    u = {}
    for f in (root / "contracts").glob("arte_E*.json"):
        d = ler(f); g = root / f"data/linha/{d.get('episode')}.json"; g = ler(g) if g.exists() else {}
        if d.get("motor") == "fora_mesa" and (g.get("dono_aprovou") or g.get("estado") in RESERVAM): u[d["episode"]] = d.get("montagem", "mesa")
    for f in (root / "data/linha").glob("E*.json"):
        d = ler(f)
        if d.get("estado") in RESERVAM and (d.get("montagem") or {}).get("nome"): u.setdefault(d["episodio"], d["montagem"]["nome"])
    u.pop(ep, None); return sorted(u.items(), key=lambda x: -num(x[0]))


def escolher(ep, root=R, hist=None):
    d = regra(root); hist = historico(ep, root) if hist is None else hist; rec = [m for _, m in hist[:d["bloqueio"]]]; livres = [m for m in d["montagens"] if m not in rec]
    uso = [m for _, m in hist[:d["janela"]]]; r = random.Random(int(hashlib.sha256(f"montagem|{ep}|{d['versao']}".encode()).hexdigest(), 16))
    m = r.choices(livres, [1 / (1 + uso.count(k)) ** 2 for k in livres])[0]; return {"nome": m, "ultimas": rec, **{k: d["montagens"][m][k] for k in ("ideia", "abertura")}, "versao": d["versao"]}


def conferir(p, anteriores, root=R):
    """Do episodio `desde` em diante a montagem e obrigatoria, existe no catalogo, e a sorteada e nao repete as ultimas."""
    d = regra(root); m = p.get("montagem"); ep = str(p.get("episode") or "")
    if m is not None and m not in d["montagens"]: return [f"montagem desconhecida: {m} (usar {', '.join(d['montagens'])})"]
    if not re.fullmatch(r"E\d+", ep) or num(ep) < d["desde"]: return []
    if m is None: return [f"montagem obrigatoria e sorteada: python tools/vnc_montagem.py escolher {ep}"]
    e = [f"montagem {m} igual a do episodio {o['episode']}: nao repetir nenhuma das {d['bloqueio']} ultimas" for o in anteriores[:d["bloqueio"]] if o.get("montagem", "mesa") == m]
    g = root / f"data/linha/{ep}.json"; s = (ler(g).get("montagem") or {}).get("nome") if g.exists() else None
    return e + ([f"montagem do plano ({m}) nao e a sorteada para este episodio ({s})"] if s and s != m else [])


def exemplo(p, m, pontos=None):
    """Plano 'mesa' -> mesma historia em outra montagem. Serve de prova do motor e de ponto de partida."""
    p = copy.deepcopy(p); p["montagem"] = m; cs = p["cenas"]; s1 = cs["S01"]; ob = lambda c: [x for x in c["elementos"] if x["e"] in ("foto", "recorte")]
    a, b = ob(s1)[:2]; troca = b["em"]; est = [c["estacao"] for c in cs.values()]; s1["camera"] = {"zoom": [1.1, 1.1], "giro": 1, "foco": [{"em": "S01", "x": 540, "y": 820, "z": 1.0, "dur": .8}]}
    segundas = [x for x in s1["elementos"] if x["e"] != "foto" and str(x.get("em", "")).startswith("S01:")] + [b]
    if m == "mesa": return p
    if m in ("dossie", "quebracabeca", "julgamento"):
        for x in s1["elementos"]: x.pop("sai", None)
        a.pop("som_sai", None); p["estacoes"] = {k: {} for k in dict.fromkeys(est)}; p["estacoes"]["Z"] = {}
        for x in segundas: x["estacao"] = "Z"
        s1["camera"]["vai"] = [{"em": troca, "estacao": "Z", "zoom": [1, 1.05]}]; b.update(em="S01"); [x.pop("som", None) for x in segundas]
    if m == "quebracabeca":
        a["pedacos"] = True
        for s, c in cs.items():
            for i, x in enumerate(c["elementos"]):
                if x["e"] == "pagina": c["elementos"][i] = {"e": "quebra", "cena": x["cena"], "apos": x.get("apos", 0), "ref": x["ref"], "linhas": x["linhas"], "marca": x["marca"], "marca_em": x["marca_em"], "y": 350, "alt": 860, "fs": 76, "em": s + "-0.4"}
    if m == "julgamento":
        p["estacoes"]["T"] = {"corte": 742, "lado": "texto"}; p["estacoes"][s1["estacao"]] = {"lado": "dito"}; s1["camera"]["vai"].insert(0, {"em": "S01-0.07", "estacao": "T", "zoom": [1, 1.03]})
        for x, y in zip([x for x in s1["elementos"] if x["e"] == "tira" and x.get("estacao") != "Z"], (800, 900, 1008)): x.update(estacao="T", y=y)
        for i, (s, c) in enumerate(list(cs.items())[1:]):
            if c["estacao"] in p["estacoes"] and not any(x["e"] == "pagina" for x in c["elementos"]): p["estacoes"][c["estacao"]] = {"lado": "dito" if i % 2 == 0 else "texto"}
        for s in ("S06", "S10"):   # tela dividida: a folha nova sobe so ate o meio e a anterior fica em cima, para comparar
            c = cs[s]; p["estacoes"][c["estacao"]]["corte"] = 742; c["elementos"] = [x for x in c["elementos"] if x["e"] != "foto"]; t = [x for x in c["elementos"] if x["e"] == "tira"]
            for x, y in zip(t, (850, 975)): x["y"] = y
    if m == "mural":
        g = [(0, 0), (1, 0), (2, 0), (2, 1), (1, 1), (0, 1), (0, 2), (1, 2), (2, 2), (2, 3), (1, 3), (0, 3)]; p["estacoes"] = {k: list(g[i]) for i, k in enumerate(dict.fromkeys(est))}; s1["camera"]["zoom"] = [.7, .7]; s1["camera"]["foco"][0]["dur"] = 1.0
        u = list(cs)[-1]; t = [x for x in cs[u]["elementos"] if x["e"] == "tira"][-1]; cs[u]["camera"]["geral"] = {"em": u + "@fim-1.5", "tira": t["id"]}; cs[u]["elementos"] = [x for x in cs[u]["elementos"] if x["e"] != "caneta"]; t["em"] = u + "+0.3"
    if m == "pintura":
        q = pontos or {"A": [.5, .3, 2.5], "B": [.5, .6, 2.6], "C": [.25, .4, 2.2], "D": [.75, .35, 2.3], "E": [.5, .45, 1.6], "F": [.5, .5, .98]}; p["estacoes"] = {k: {"ponto": v[:2], "zoom": v[2]} for k, v in q.items()}; tela = p.pop("_tela", None) or a["obra"]; ks = list(q)[:-1]
        for i, (s, c) in enumerate(cs.items()): c["estacao"] = ks[(i + (i > 0)) % len(ks)] if i < len(cs) - 1 else list(q)[-1]; c["elementos"] = [x for x in c["elementos"] if x["e"] not in ("foto", "recorte")]
        s1["elementos"].insert(0, {"e": "tela", "obra": tela}); s1["camera"] = {"zoom": [1.16, 1.0], "giro": 1, "foco": [], "vai": [{"em": troca, "estacao": ks[1], "zoom": [1, 1.05]}]}
        for x in s1["elementos"]:
            if x["e"] == "tira": x.pop("sai", None)
        for x in segundas: x["estacao"] = ks[1]
        p["obras"] = {tela: p["obras"][tela]}; p["capa"] = {"top": tela}
    return p


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["escolher"] and len(a) == 2: print(json.dumps(escolher(a[1]), ensure_ascii=False, indent=1))
    elif a[:1] == ["catalogo"]: h = [m for _, m in historico("")]; print("\n".join(f"{k}: {v['nome']} ({h.count(k)}x). {v['ideia']}. Abertura: {v['abertura']}" for k, v in regra()["montagens"].items()))
    elif a[:1] == ["exemplo"] and len(a) == 4: Path(a[3]).write_text(json.dumps(exemplo(ler(R / f"contracts/arte_{a[1]}.json"), a[2]), ensure_ascii=False, indent=1), encoding="utf8")
    else: sys.exit(__doc__)
