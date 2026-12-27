"""Contrato de som de cada episodio: contracts/som_<EP>.json. A IA le a historia e diz a FUNCAO musical de cada cena e o porque; o resto e sorteado e nunca se repete."""
import hashlib, json, random, re
from pathlib import Path
from som.compositor import R, DESENHOS, ARPEJOS, estilos, assinatura
ler = lambda p: json.loads(Path(p).read_text(encoding="utf8"))
DESDE = 73   # do FORA 31 em diante; os aprovados antes ficam com a trilha que tem (dono, 25/12 e 27/12/2026)
PADRAO = {"FORA": ["impacto", "pulso", "versiculo", "pulso", "aperto", "quieto", "descida", "calor", "abre", "firme", "recolhe", "volta"], "DORES": ["quieto", "recolhe", "versiculo", "calor", "recolhe", "pulso", "calor", "abre", "firme", "oracao", "recolhe", "caminho"], "HDB": ["impacto", "pulso", "calor", "aperto", "quieto", "pulso", "aperto", "descida", "volta", "abre", "vitoria", "caminho"]}
PROIBIDAS = {"DORES": ("impacto", "aperto", "vitoria", "volta")}   # colo: sem percussao e sem suspense
arq = lambda ep, root=R: Path(root) / f"contracts/som_{ep}.json"


def quadro_de(ep, root=R):
    from agents import vnc_naming as N
    return (N.entry(ep, root) or {}).get("quadro")


def anteriores(ep, quadro, root=R):
    l = [ler(f) for f in Path(root).glob("contracts/som_E*.json") if f.stem != f"som_{ep}"]; return sorted((c for c in l if c["quadro"] == quadro), key=lambda c: int(c["episodio"][1:]))


def sortear(ep, quadro, cenas, root=R, nonce="", conjunto=None):
    q = estilos()[quadro]; F = estilos()["funcoes"]; ant = anteriores(ep, quadro, root); todos = [c for k in ("FORA", "DORES", "HDB") for c in anteriores(ep, k, root)]; r = random.Random(f"som|{ep}|{nonce}"); S = [c["sorteio"] for c in ant]
    uso = {k: sum(x["conjunto"] == k for x in S) for k in q["conjuntos"]}; fora = {x["conjunto"] for x in S[-2:]}
    if conjunto and conjunto in fora: raise SystemExit(f"conjunto {conjunto} usado nos 2 ultimos do quadro: escolher outro ou deixar sortear")
    cj = conjunto or r.choice([k for k in q["conjuntos"] if k not in fora and uso[k] == min(uso[z] for z in q["conjuntos"] if z not in fora)]); tom = r.choice([t for t in q["tons"] if t not in {x["tom"] for x in S[-3:]}])
    base = ARPEJOS if quadro == "DORES" else DESENHOS; usados = {(x["conjunto"], x["tom"], json.dumps(x["desenho"])) for x in S}; des = r.choice([d for d in base if json.dumps(d) not in {json.dumps(x["desenho"]) for x in S[-3:]} and (cj, tom, json.dumps(d)) not in usados])
    motivos = {json.dumps([c["sorteio"]["motivo"], c["sorteio"]["ritmo"]]) for c in todos}
    while True:
        m = [r.choice((0, 2, 4))]
        while len(m) < r.choice((4, 5, 6)): m.append(max(-1, min(8, m[-1] + r.choice((-2, -1, -1, 1, 1, 2, 3)))))
        ri = [r.choice((1, 1, 1.5, 2, 2, .5)) for _ in range(r.choice((3, 4, 5)))]
        if json.dumps([m, ri]) not in motivos and len(set(m)) > 2 and all(x != y for x, y in zip(m, m[1:])): break
    h, u = {}, None
    for c in sorted(cenas): op = [x for x in F[cenas[c]["funcao"]]["h"] if x != u] or F[cenas[c]["funcao"]]["h"]; h[c] = u = r.choice(op)
    a, b = q["passo_s"]; s = {"semente": int(hashlib.sha256(f"{ep}|{nonce}".encode()).hexdigest()[:8], 16), "conjunto": cj, "tom": tom, "passo_s": round(r.uniform(a, b), 3), "desenho": des, "motivo": m, "ritmo": ri, "harmonia": h, "tambor": sorted(r.sample(range(1, 8), 3)) + [0]}
    B = ler(Path(root) / "contracts/vnc_efeitos_v1.json"); ef = {}; ult = [c.get("efeitos", {}) for c in ant[-2:]]
    for k, n in B["sorteados"].items():
        ids = [int(i) for i in B["efeitos"][k]]
        for _ in range(60):
            l = r.sample(ids, n)
            if all(set(l) != set(x.get(k, [])) for x in ult): break
        ef[k] = l
    return s, ef


def criar(ep, root=R, nonce="", conjunto=None, funcoes=None, porques=None, ideia="", final=None):
    q = quadro_de(ep, root); assert q in PADRAO, f"{ep}: quadro sem estilo musical ({q})"; velho = ler(arq(ep, root)) if arq(ep, root).exists() else {}
    if velho.get("trilha_aprovada"): raise SystemExit(f"{ep}: trilha ja aprovada pelo dono; nao refazer")
    cs = {f"S{i + 1:02d}": {"funcao": (funcoes or PADRAO[q])[i], "porque": (porques or [""] * 12)[i]} for i in range(12)}; s, ef = sortear(ep, q, cs, root, nonce, conjunto)
    c = {"episodio": ep, "quadro": q, "ideia": ideia, "cenas": cs, "final": final or "maior", "sorteio": s, "efeitos": ef, "extras": [], "ambientes": []}; c["assinatura"] = assinatura(c)
    arq(ep, root).write_text(json.dumps(c, ensure_ascii=False, indent=1) + "\n", encoding="utf8"); return c


def validar(ep, cfg=None, root=R):
    """Trava do som: estilo do quadro, raciocinio escrito, versiculo respeitado e nada repetido."""
    f = arq(ep, root)
    if not f.exists(): return [f"SOM: falta contracts/som_{ep}.json (python tools/vnc_som.py criar {ep}, depois dizer a funcao e o porque de cada cena)"]
    c = ler(f); E = estilos(); e = []; q = quadro_de(ep, root) or c.get("quadro")
    if c.get("quadro") != q or q not in PADRAO: return [f"SOM: contrato do quadro {c.get('quadro')}, o episodio e {q}"]
    s = c["sorteio"]; Q = E[q]; cs = c.get("cenas", {}); fs = [cs.get(f"S{i:02d}", {}).get("funcao") for i in range(1, 13)]
    if None in fs or any(x not in E["funcoes"] for x in fs): e.append("cenas sem funcao musical valida")
    else:
        if any(len(cs[k].get("porque", "")) < 12 for k in cs): e.append("falta o porque da musica em alguma cena")
        if len(set(fs)) < (4 if q == "DORES" else 5): e.append("musica sem contraste: poucas funcoes diferentes")
        if any(fs[i] == fs[i + 1] == fs[i + 2] for i in range(10)): e.append("mesma funcao em tres cenas seguidas")
        if set(fs) & set(PROIBIDAS.get(q, ())): e.append(f"funcao fora do estilo do quadro: {sorted(set(fs) & set(PROIBIDAS[q]))}")
        if set(s["harmonia"]) < set(cs): e.append("harmonia incompleta: sortear de novo")
        if cfg and q != "HDB" and (cfg.get("anchor_verse") or {}).get("texto"):
            n = lambda z: re.sub(r"\W+", " ", z.lower()).strip(); alvo = n(cfg["anchor_verse"]["texto"])[:40]
            for x in cfg["scenes"]:
                if alvo in n(x["text"]) and cs[x["id"]]["funcao"] != "versiculo": e.append(f"{x['id']} le o versiculo: a funcao tem de ser versiculo (o pulso para)")
    if len(c.get("ideia", "")) < 40: e.append("falta a ideia: o que a musica conta neste video e por que")
    if s["conjunto"] not in Q["conjuntos"] or s["tom"] not in Q["tons"]: e.append("conjunto ou tom fora do estilo do quadro")
    if not c.get("trilha_aprovada") and assinatura(c) != c.get("assinatura"): e.append("contrato mudou depois do sorteio: rodar python tools/vnc_som.py assinar " + ep)
    n = int(ep[1:]); ant = [x for x in anteriores(ep, q, root) if int(x["episodio"][1:]) < n]; outros = [x for k in PADRAO for x in anteriores(ep, k, root)]
    if s["conjunto"] in {x["sorteio"]["conjunto"] for x in ant[-2:]}: e.append(f"conjunto {s['conjunto']} repetido nos 2 ultimos do quadro")
    if s["tom"] in {x["sorteio"]["tom"] for x in ant[-1:]}: e.append(f"mesmo tom do video anterior ({s['tom']})")
    for x in outros:
        z = x["sorteio"]
        if [z["motivo"], z["ritmo"]] == [s["motivo"], s["ritmo"]]: e.append(f"melodia repetida de {x['episodio']}")
        if (x["quadro"], z["conjunto"], z["tom"], z["desenho"]) == (q, s["conjunto"], s["tom"], s["desenho"]): e.append(f"trilha igual a de {x['episodio']}")
    B = ler(Path(root) / "contracts/vnc_efeitos_v1.json")
    for k, l in c.get("efeitos", {}).items():
        if k in B["efeitos"] and any(str(i) not in B["efeitos"][k] for i in l): e.append(f"efeito {k} fora do banco")
        if k in ("folha", "tira", "caneta") and ant and set(l) == set(ant[-1].get("efeitos", {}).get(k, [])): e.append(f"mesmos efeitos de {k} do video anterior")
    for x in c.get("extras", []) + c.get("ambientes", []):
        if not any(str(x["id"]) in g for t in ("efeitos", "ambientes") for g in B[t].values()): e.append(f"som {x['id']} fora do banco")
    t = c.get("trilha_aprovada")
    if t and (not (Path(root) / t["arquivo"]).exists() or hashlib.sha256((Path(root) / t["arquivo"]).read_bytes()).hexdigest() != t["sha256"]): e.append("a trilha aprovada nao e a mesma do contrato")
    return ["SOM: " + x for x in e]


def musica_pronta(c, root=R):
    if not c.get("trilha_aprovada"): return None
    import soundfile as sf
    from scipy.signal import resample_poly
    y, sr = sf.read(str(Path(root) / c["trilha_aprovada"]["arquivo"]), always_2d=True, dtype="float32"); return y if sr == 48000 else resample_poly(y, 160, 147, axis=0)
