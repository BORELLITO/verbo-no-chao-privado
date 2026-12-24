"""Direcao de cor automatica (so FORA DO CONTEXTO; DORES e preto e branco com um ponto dourado e HISTORIAS usa a cor da propria pintura, por decisao do dono).
  python tools/vnc_cores.py escolher <EP> [atmosfera ...]   sorteia entre as cores que servem, com preferencia para as menos usadas
  python tools/vnc_cores.py catalogo                        tabela com HEX, contraste e historico
Passos: atmosfera da historia -> cores compativeis -> tira as 2 ultimas do quadro -> peso pelo uso recente -> sorteio com semente do episodio (repetivel) -> contraste.
Historico = episodios aprovados pelo dono + episodios em andamento (reserva, para duas producoes nao sairem iguais). Teste e video reprovado nao contam."""
import hashlib, json, math, random, re, sys
from pathlib import Path
R = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(R))
RESERVAM = ("EM_CRIACAO", "PRONTO_PARA_ASSISTIR", "FEITO_ANTES_DA_LINHA")


class SemCor(RuntimeError): pass


def ler(p): return json.loads(Path(p).read_text(encoding="utf8"))
def direcao(root=R): return ler(root / "contracts/vnc_cores_v1.json")
def paletas(root=R): return {k: tuple(v["mesa"]) for k, v in ler(root / "motores/fora_mesa/paletas.json").items()}
def hexa(c): return "#%02X%02X%02X" % tuple(c)
def rgb(h): return tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))
def _lin(c): c /= 255; return c / 12.92 if c <= .04045 else ((c + .055) / 1.055) ** 2.4
def lum(c): r, g, b = map(_lin, c); return .2126 * r + .7152 * g + .0722 * b
def contraste(a, b): a, b = sorted((lum(a), lum(b)), reverse=True); return (a + .05) / (b + .05)


def lab(c):
    r, g, b = map(_lin, c); f = lambda t: t ** (1 / 3) if t > .008856 else 7.787 * t + 16 / 116
    x, y, z = f((.4124 * r + .3576 * g + .1805 * b) / .95047), f(.2126 * r + .7152 * g + .0722 * b), f((.0193 * r + .1192 * g + .9505 * b) / 1.08883)
    return 116 * y - 16, 500 * (x - y), 200 * (y - z)


def distancia(a, b): return math.dist(lab(a), lab(b))


def conferir(root=R):
    """Catalogo inteiro: 10 ou mais cores, todas distintas de verdade, com contraste e com direcao escrita."""
    d, p = direcao(root), paletas(root); f, m = d["fixas"], d["minimos"]; e = []
    if len(p) < 10: e.append(f"so {len(p)} cores")
    if set(p) != set(d["cores"]): e.append(f"cor sem direcao ou direcao sem cor: {sorted(set(p) ^ set(d['cores']))}")
    esc = {k: v["escuro"] for k, v in ler(root / "motores/fora_mesa/paletas.json").items()}; ks = sorted(p)
    for i, a in enumerate(ks):
        for b in ks[i + 1:]:
            if distancia(p[a], p[b]) < m["distancia_entre_paletas"]: e.append(f"{a} e {b} parecidas demais ({distancia(p[a], p[b]):.0f})")
        if contraste(p[a], rgb(f["caneta"])) < m["caneta"]: e.append(f"{a}: caneta some no fundo")
        if contraste(p[a], (236, 232, 250) if esc[a] else (30, 20, 40)) < m["logo"]: e.append(f"{a}: logo some no fundo")
    for a, b in (("texto_tira", "tira"), ("texto_tira", "tira_destaque")):
        if contraste(rgb(f[a]), rgb(f[b])) < m["texto"]: e.append(f"texto ilegivel: {a} sobre {b}")
    return e


def historico(ep, root=R):
    """[(episodio, cor)] do mais novo ao mais antigo, sem o proprio episodio."""
    n = lambda e: int(re.search(r"\d+", e).group()); u = {}
    for f in (root / "contracts").glob("arte_E*.json"):
        d = ler(f); g = root / f"data/linha/{d.get('episode')}.json"; g = ler(g) if g.exists() else {}
        if d.get("motor") == "fora_mesa" and d.get("paleta") and (g.get("dono_aprovou") or g.get("estado") in RESERVAM): u[d["episode"]] = d["paleta"]
    for f in (root / "data/linha").glob("E*.json"):
        d = ler(f)
        if d.get("estado") in RESERVAM and (d.get("cor") or {}).get("paleta"): u.setdefault(d["episodio"], d["cor"]["paleta"])
    u.pop(ep, None); return sorted(u.items(), key=lambda x: -n(x[0]))


def escolher(ep, atmosferas=(), root=R, hist=None):
    d, p = direcao(root), paletas(root); hist = historico(ep, root) if hist is None else hist
    ruim = set(atmosferas) - set(d["atmosferas"])
    if ruim: raise SemCor(f"atmosfera desconhecida: {sorted(ruim)}; use {', '.join(d['atmosferas'])}")
    serve = [k for k in sorted(p) if not atmosferas or set(atmosferas) & set(d["cores"][k]["atmosferas"])]
    if not serve: raise SemCor("nenhuma cor serve a esta atmosfera: revisar a direcao de cor (contracts/vnc_cores_v1.json)")
    rec = [c for _, c in hist[:d["bloqueio"]]]; livres = [k for k in serve if k not in rec]; just = None
    if not livres:   # a historia manda na estetica, mas o dono pediu para nao repetir: abre para as vizinhas antes de repetir
        livres = [k for k in sorted(p) if k not in rec]; just = "as cores da atmosfera foram usadas nos 2 ultimos: abriu para o catalogo inteiro"
    if not livres: livres, just = serve, "repeticao justificada: nao ha outra cor"
    uso = [c for _, c in hist[:d["janela"]]]; peso = [1 / (1 + uso.count(k)) ** 2 * (1 + len(set(atmosferas) & set(d["cores"][k]["atmosferas"]))) for k in livres]
    r = random.Random(int(hashlib.sha256(f"{ep}|{d['versao']}".encode()).hexdigest(), 16)); c = r.choices(livres, peso)[0]
    return {"paleta": c, "hex": hexa(p[c]), "atmosferas": list(atmosferas), "candidatas": livres, "ultimas": rec, "justificativa": just or d["cores"][c]["porque"], "versao": d["versao"]}


def catalogo(root=R):
    d, p = direcao(root), paletas(root); h = [c for _, c in historico("", root)]; L = ["| Cor | Fundo | Atmosferas | Caneta | Usada | Por quê |", "|---|---|---|---|---|---|"]
    return "\n".join(L + [f"| {v['nome']} (`{k}`) | `{hexa(p[k])}` | {', '.join(v['atmosferas'])} | {contraste(p[k], rgb(d['fixas']['caneta'])):.1f} | {h.count(k)}x | {v['porque']} |" for k, v in d["cores"].items()])


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["escolher"] and len(a) > 1: print(json.dumps(escolher(a[1], a[2:]), ensure_ascii=False, indent=1))
    elif a[:1] == ["catalogo"]: print(catalogo()); x = conferir(); print("\n".join(x) or "CORES_OK"); sys.exit(bool(x))
    else: sys.exit(__doc__)
