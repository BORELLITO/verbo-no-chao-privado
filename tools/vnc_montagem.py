"""Montagem de cada episodio dos tres quadros: sempre sorteada, nunca igual a nenhuma das 3 ultimas (dono, 26/12/2026). O estilo visual nao muda.
  python tools/vnc_montagem.py escolher <EP>          sorteio repetivel (semente = episodio), com preferencia para as menos usadas
  python tools/vnc_montagem.py painel              folha unica: a roda e a montagem de cada video nao postado (grava docs/25_SORTEIO.md)
  python tools/vnc_montagem.py catalogo [FORA|DORES|HDB]               as montagens, a ideia de cada uma e quantas vezes ja foi usada
  python tools/vnc_montagem.py exemplo <EP> <montagem> <saida.json>   converte um plano da montagem original em outra (ponto de partida e prova; nao vira episodio sozinho)"""
import copy, hashlib, json, random, re, sys
from pathlib import Path
R = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(R))
RESERVAM = ("EM_CRIACAO", "PRONTO_PARA_ASSISTIR", "FEITO_ANTES_DA_LINHA")
ler = lambda p: json.loads(Path(p).read_text(encoding="utf8"))
CATALOGO = {"fora_mesa": ("contracts/vnc_montagens_v1.json", "mesa"), "dores_luz": ("contracts/vnc_montagens_dores_v1.json", "cenas"), "historias_pintura": ("contracts/vnc_montagens_historias_v1.json", "dentro")}
QUADRO = {"FORA": "fora_mesa", "DORES": "dores_luz", "HDB": "historias_pintura"}   # motor: (catalogo, montagem original, a dos videos antigos)
regra = lambda root=R, motor="fora_mesa": ler(root / CATALOGO[motor][0])
num = lambda e: int(re.search(r"\d+", str(e)).group())


def motor_de(ep, root=R):
    """Motor do episodio: registro da producao, plano ou cadastro. Na duvida, FORA."""
    for f in (f"data/linha/{ep}.json", f"contracts/arte_{ep}.json"):
        if (root / f).exists() and ler(root / f).get("motor") in CATALOGO: return ler(root / f)["motor"]
    f = root / "contracts/vnc_numeracao_v1.json"; q = next((x["quadro"] for x in ler(f)["episodios"] if x["id"] == ep), None) if f.exists() else None; return QUADRO.get(q, "fora_mesa")


def historico(ep, root=R, motor="fora_mesa"):
    """[(episodio, montagem)] do mais novo ao mais antigo: aprovados e em andamento (reserva), sem o proprio."""
    u = {}
    for f in (root / "contracts").glob("arte_E*.json"):
        d = ler(f); g = root / f"data/linha/{d.get('episode')}.json"; g = ler(g) if g.exists() else {}
        if d.get("motor") == motor and (g.get("dono_aprovou") or g.get("estado") in RESERVAM): u[d["episode"]] = d.get("montagem", CATALOGO[motor][1])
    for f in (root / "data/linha").glob("E*.json"):
        d = ler(f)
        if d.get("estado") in RESERVAM and d.get("motor", "fora_mesa") == motor and (d.get("montagem") or {}).get("nome"): u.setdefault(d["episodio"], d["montagem"]["nome"])
    u.pop(ep, None); return sorted(u.items(), key=lambda x: -num(x[0]))


def escolher(ep, root=R, hist=None, motor=None):
    motor = motor or motor_de(ep, root); d = regra(root, motor); hist = historico(ep, root, motor) if hist is None else hist; rec = [m for _, m in hist[:d["bloqueio"]]]; livres = [m for m, x in d["montagens"].items() if m not in rec and not x.get("aposentada")]
    uso = [m for _, m in hist[:d["janela"]]]; r = random.Random(int(hashlib.sha256(f"montagem|{'' if motor == 'fora_mesa' else motor + '|'}{ep}|{d['versao']}".encode()).hexdigest(), 16))
    m = r.choices(livres, [1 / (1 + uso.count(k)) ** 2 for k in livres])[0]; return {"nome": m, "ultimas": rec, **{k: d["montagens"][m][k] for k in ("ideia", "abertura")}, "versao": d["versao"]}


def conferir(p, anteriores, root=R):
    """Do episodio `desde` em diante a montagem e obrigatoria, existe no catalogo, e a sorteada e nao repete as ultimas."""
    mo = p.get("motor", "fora_mesa"); d = regra(root, mo); m = p.get("montagem"); ep = str(p.get("episode") or "")
    if m is not None and m not in d["montagens"]: return [f"montagem desconhecida: {m} (usar {', '.join(d['montagens'])})"]
    if m and d["montagens"][m].get("aposentada") and ep not in d.get("aguardam_troca", []): return [f"montagem {m} aposentada pelo dono: sortear outra (python tools/vnc_montagem.py escolher {ep})"]
    if not re.fullmatch(r"E\d+", ep) or num(ep) < d["desde"]: return []
    if m is None: return [f"montagem obrigatoria e sorteada: python tools/vnc_montagem.py escolher {ep}"]
    e = [f"montagem {m} igual a do episodio {o['episode']}: nao repetir nenhuma das {d['bloqueio']} ultimas" for o in anteriores[:d["bloqueio"]] if o.get("montagem", CATALOGO[mo][1]) == m]
    g = root / f"data/linha/{ep}.json"; s = (ler(g).get("montagem") or {}).get("nome") if g.exists() else None
    return e + ([f"montagem do plano ({m}) nao e a sorteada para este episodio ({s})"] if s and s != m else [])


def exemplo(p, m, pontos=None):
    """Plano da montagem original -> mesma historia em outra montagem. Serve de prova do motor e de ponto de partida."""
    if p.get("motor") == "dores_luz": return _exemplo_dores(copy.deepcopy(p), m)
    if p.get("motor") == "historias_pintura": return _exemplo_historias(copy.deepcopy(p), m)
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


def _exemplo_historias(p, m):
    if m == "dentro": return p
    c = p["cenas"]; p["montagem"] = m; [x.pop("saida", None) for x in c.values()]
    if m == "teatro": [c[k].update(cortina=True) for k in ("S05", "S08") if k in c]
    if m == "retabulo": [x.update(painel=k) for x, k in zip(c.values(), ("esq", "dir", "dir", "esq", "esq", "esq", "esq", "dir", "centro", "centro", "centro", "dir", "centro"))]
    if m == "mergulho": [x.update(olho=[.5, .4]) for x in list(c.values())[:-1]]
    if m == "mosaico": [x.pop("fogo", None) for x in c.values()]
    return p


def _exemplo_dores(p, m):
    c = p["cenas"]; ks = list(c); o1 = c["S01"]["obra"]
    if m == "cenas": return p
    p["montagem"] = m
    if m == "caminhada":
        for k, r in zip(ks[1:], ("direita", "direita", "esquerda", "sobe", "direita", "direita", "desce", "esquerda", "direita", "sobe", "direita", "direita")): c[k]["rumo"] = r
    if m == "vitral": p["vitral"] = {"forma": "ogiva", "colunas": 2, "linhas": 3}
    if m == "pintura":
        q = [([.36, .42], 2.0), ([.42, .58], 1.9), ([.74, .5], 1.6), ([.37, .42], 1.75), ([.3, .36], 1.7), ([.2, .45], 1.6), ([.6, .35], 1.3), ([.42, .58], 1.7), ([.36, .4], 1.8), ([.33, .36], 1.5), ([.5, .45], 1.05), ([.75, .4], 1.5), ([.36, .38], 1.2)]; v = next(k for k in ks if c[k].get("verso"))
        for k, (pt, z) in zip(ks, q): c[k] = {**{a: c[k][a] for a in ("em", "verso") if a in c[k]}, "tipo": "detalhe", "obra": o1, "grupo": "unica", "ponto": pt, "zoom": z, "tela": [430, 650], "abre": 0 if k <= v else .7}
        c[v]["vai"] = [{"em": c[v]["verso"], "ponto": [.5, .45], "zoom": 1.1, "abre": 1, "dur": 3}]; c[ks[-1]]["abre"] = 1; p["obras"] = {o1: p["obras"][o1]}; p["capa"] = {"top": o1}; p.pop("capa_motor", None)
    if m == "porta":
        x, y = p["luz"]; c["S01"] = {"tipo": "porta", "obra": o1, "ponto": [x / 1080, min(.4, y / 1920)], "larg": 1.6, "vao": [x / 1080 - .15, .12, x / 1080 + .15, .66]}; c[ks[2]]["fora"] = c[ks[-1]]["fora"] = True; p.pop("capa_motor", None); c["S01"]["ponto"][0] = x / 1080
        for k in (ks[1], ks[-1]): c[k].pop("entra", None)
    if m == "costas":
        o = p["episode"] + "-pessoa"; p["obras"][o] = {"url": "https://commons.wikimedia.org/", "lic": "Public domain"}; p["pessoa"] = {"obra": o, "contorno": [[.3, .2], [.6, .2], [.7, .9], [.2, .9]], "macio": True, "centro": [.45, .4], "tela": [760 if p["luz"][0] < 540 else 320, 900], "larg": 1.2}
    return p



def painel(root=R):
    """Tudo do sorteio numa folha: o que esta na roda, quantas vezes, e a montagem de cada video ainda nao postado. Gera docs/25_SORTEIO.md."""
    num_ = ler(root / "contracts/vnc_numeracao_v1.json")["episodios"]; me = ler(root / "data/melhoria_estoque.json"); te = me.get("em_teste") or {}; post = set(_postados(root))
    so = {e: x["montagem"] for q in ("HDB", "DORES") for e, x in me[q]["sorteados"].items()}; so.update({e: "profundidade" for e in ("E75",) if e in me.get("trocas_de_montagem", {})}); L = ["# 25. Sorteio das montagens (folha única)", "", "> Gerada por `python tools/vnc_montagem.py painel`. Não editar à mão.", "", "**Regras:** sempre sorteada; nunca igual às 3 últimas do quadro; as menos usadas têm mais chance; troca só com motivo escrito.", ""]
    for q, nome in (("HDB", "HISTÓRIAS DA BÍBLIA"), ("DORES", "DORES DA VIDA"), ("FORA", "FORA DO CONTEXTO")):
        mo = QUADRO[q]; cat = regra(root, mo)["montagens"]; l = []
        for x in sorted((x for x in num_ if x["quadro"] == q), key=lambda x: x["numero"]):
            f = root / f"contracts/arte_{x['id']}.json"
            if not f.exists() or x["id"] in post: continue
            p = ler(f)
            if p.get("motor") != mo: continue
            m = te["montagem"] if x["id"] in te.get("episodios", []) else so.get(x["id"]) or p.get("montagem") or CATALOGO[mo][1]; novo = len(p["cenas"]) >= 17 and p.get("montagem", CATALOGO[mo][1]) == m
            l.append((x["numero"], x["titulo"], m, "em teste, espera o dono" if x["id"] in te.get("episodios", []) else "pronto no acabamento novo" if novo or q == "FORA" or x["id"] in me.get("prontos", {}) or p.get("tela_cheia") else "na fila para refazer"))
        c = [m for *_, m, _ in l]; L += [f"## {nome}", "", "| Montagem | Situação | Vídeos não postados |", "|---|---|---|"] + [f"| {v['nome']} | {'fora de vez' if v.get('aposentada') else 'na roda'} | {c.count(k)} |" for k, v in cat.items()]
        if q == "HDB" and te: L.append(f"| {te['montagem'].capitalize()} | em teste | {c.count(te['montagem'])} |") if te["montagem"] not in cat else None
        L += ["", "| Nº | Vídeo | Montagem | Estado |", "|---|---|---|---|"] + [f"| {n} | {t} | {cat.get(m, {}).get('nome', m.capitalize())} | {s} |" for n, t, m, s in l] + [""]
    (root / "docs/25_SORTEIO.md").write_text("\n".join(L), encoding="utf8"); return "\n".join(L)


def _postados(root):
    """Ids ja postados: tudo ate o maior numero postado de cada quadro na grade."""
    m = {}
    for x in ler(root / "data/grade_atual.json")["itens"]:
        if x.get("postado"): m[x["quadro"]] = max(m.get(x["quadro"], 0), x["numero"])
    return [x["id"] for x in ler(root / "contracts/vnc_numeracao_v1.json")["episodios"] if x["numero"] <= m.get(x["quadro"], 0)]


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["escolher"] and len(a) == 2: print(json.dumps(escolher(a[1]), ensure_ascii=False, indent=1))
    elif a[:1] == ["catalogo"]: mo = QUADRO[a[1] if a[1:] else "FORA"]; h = [m for _, m in historico("", motor=mo)]; print("\n".join(f"{k}: {v['nome']} ({h.count(k)}x). {v['ideia']}. Abertura: {v['abertura']}" for k, v in regra(motor=mo)["montagens"].items() if not v.get("aposentada")))
    elif a[:1] == ["exemplo"] and len(a) == 4: Path(a[3]).write_text(json.dumps(exemplo(ler(R / f"contracts/arte_{a[1]}.json"), a[2]), ensure_ascii=False, indent=1), encoding="utf8")
    elif a == ["painel"]: print(painel())
    else: sys.exit(__doc__)
