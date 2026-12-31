"""Travas dos motores. (1) validar(plano): plano errado nao renderiza. (2) selo por motor: mudar o codigo de um motor exige selar de novo, com motivo.
  python -m motores.travas check                      confere os selos (exit 1 se algo mudou sem selar)
  python -m motores.travas selar <motor|nucleo> "motivo"   sobe a versao e registra na MEMORIA do motor
  python -m motores.travas plano <plano.json>        valida um plano, o quadro do cadastro e a repeticao contra os episodios anteriores
  python -m motores.travas exigir <EP>               usado pelo workflow: sem motor do quadro nao monta (o visual antigo fica bloqueado)"""
import datetime, difflib, hashlib, json, re, sys
from pathlib import Path
R = Path(__file__).resolve().parent
MOTORES = {"fora_mesa": "FORA DO CONTEXTO", "dores_luz": "DORES DA VIDA", "historias_pintura": "HISTÓRIAS DA BÍBLIA"}
ARQ = {"nucleo": ("nucleo.js", "nucleo.css", "arte.py", "som.py", "render.py", "sons/galo.wav")}
LIVRE = r"(?i)^(public domain|pd\b|pd-|cc0)"      # licenca anotada no plano; a montagem ainda confere no Commons
LEGENDA_TOPO = 1128      # legenda oficial (dono 24/12/2026): 76 px, 2 linhas, de y 1130 a 1344, igual a dos Shorts antigos
ZONA_BAIXA, LOGO_BAIXO = 1540, 315      # 380 px de baixo sao das redes; logo ocupa y 105 a 315


def hash_de(m):
    h = hashlib.sha256()
    for f in ARQ.get(m, ("motor.js", "motor.css", "preparo.py", "capa.py", "paletas.json")):
        if (R / m / f).exists(): h.update((R / m / f).read_bytes().replace(b"\r\n", b"\n"))
    return h.hexdigest()


def selos(): return {m: json.loads((R / m / "trava.json").read_text(encoding="utf8")) for m in ("nucleo", *MOTORES)}
def conferir(): return [f"{m}: codigo mudou sem selar (python -m motores.travas selar {m} \"motivo\")" for m, s in selos().items() if s["sha256"] != hash_de(m)]


def selar(m, motivo):
    assert len(motivo.strip()) > 8, "explique o motivo"; p = R / m / "trava.json"; s = json.loads(p.read_text(encoding="utf8")) if p.exists() else {"versao": 0}
    s.update(versao=s["versao"] + 1, sha256=hash_de(m), motivo=motivo, data=datetime.date.today().isoformat()); p.write_text(json.dumps(s, ensure_ascii=False, indent=1) + "\n", encoding="utf8")
    mem = R / m / "MEMORIA.md"; mem.write_text((mem.read_text(encoding="utf8") if mem.exists() else f"# Memória: {m}\n\n## Versões\n").rstrip("\n") + f"\n- v{s['versao']} ({s['data']}): {motivo}\n", encoding="utf8"); return s


def paletas(): return json.loads((R / "fora_mesa/paletas.json").read_text(encoding="utf8"))
def fundo_escuro(p):
    """Fundo escuro pede a versao clara da logo. DORES e HISTORIAS sempre; no FORA depende da paleta do episodio."""
    return p.get("motor") in ("dores_luz", "historias_pintura") or (p.get("motor") == "fora_mesa" and paletas()[p.get("paleta", "papel")]["escuro"])


def _n(s): return re.sub(r"[^A-ZÀ-Ú0-9]", "", s.upper())


def validar(p):
    e = []; m = p.get("motor"); q = p.get("quadro")
    if m not in MOTORES: return [f"motor desconhecido: {m}"]
    if q != MOTORES[m]: e.append(f"motor {m} so serve ao quadro {MOTORES[m]} (plano diz {q})")
    for k in ("objeto_simbolo", "abertura", "transicao", "virada"):
        if not str((p.get("variacao") or {}).get(k, "")).strip(): e.append(f"variacao.{k} vazio (cada episodio precisa ser diferente)")
    ob = p.get("obras", {})
    for k, v in ob.items():
        if not v.get("url") or not v.get("lic"): e.append(f"obra sem url/licenca: {k}")
        elif not re.match(LIVRE, str(v["lic"])): e.append(f"obra {k} com licenca '{v['lic']}': so dominio publico ou CC0")
        if "Special:FilePath/" not in str(v.get("url")) and int(re.sub(r"\D", "", str(p.get("episode") or "0")) or 0) >= 73 and not v.get("licenca_vista"): e.append(f"obra {k}: fora do link do Commons a montagem nao confere a licenca; abrir a pagina do museu e anotar licenca_vista (endereco e data)")
    if len(p.get("cenas", {})) >= 6 and (p.get("capa") or {}).get("top") not in ob: e.append("capa.top obrigatoria (uma obra do plano): sem ela o video monta e a capa quebra no fim")
    us = {}
    for s, c in p.get("cenas", {}).items():
        for o in [c.get("obra")] + [x.get("obra") for x in c.get("elementos", [])]:
            if o:
                if o not in ob: e.append(f"{s}: obra sem cadastro: {o}")
                us.setdefault(o, set()).add(c.get("estacao") or c.get("grupo") or s)
    if (p.get("pessoa") or {}).get("obra"):
        o = p["pessoa"]["obra"]; us.setdefault(o, set()).add("pessoa")
        if o not in ob: e.append(f"pessoa: obra sem cadastro: {o}")
    e += [f"obra repetida em lugares diferentes: {o}" for o, v in us.items() if len(v) > 1]
    if m == "fora_mesa": e += _fora(p)
    if m == "dores_luz":
        if not p.get("luz") or len(p["luz"]) != 2: e.append("luz [x,y] obrigatoria: o ponto dourado tem posicao fixa")
        for k, c in p["cenas"].items():
            if c.get("tipo") == "janela" and c.get("perto"): e.append(f"{k}: 'janela' nao desenha a figura de 'perto' (a pessoa some): tirar o perto ou usar 'paisagem'")
        if not any(c.get("verso") for c in p["cenas"].values()): e.append("falta cena com verso: o amanhecer acontece no versiculo")
        e += _dores(p)
    if m == "historias_pintura":
        t = [c.get("tipo") for c in p["cenas"].values()]
        if t[:1] != ["revelar"]: e.append("a primeira cena deve ser 'revelar' (rosto visivel desde o primeiro quadro)")
        if not p.get("passagem"): e.append("passagem biblica obrigatoria")
        e += _historias(p)
    return e + _engessado(p) + tela_cheia(p)


def tela_cheia(p):
    """Dono, 30/12 21:33 e 31/12/2026 05:28: a pintura ocupa o video todo. Em DORES e HISTORIAS o proprio motor garante; no FORA depende do plano (`estampa` em cada estacao). Vale para plano marcado com `tela_cheia: 1` (todo plano novo ou refeito); os antigos ja aprovados ficam como estao."""
    if not p.get("tela_cheia"): return []
    e = []; cs = p.get("cenas", {})
    if p.get("motor") == "fora_mesa":
        vis = {}
        for s, c in cs.items():
            k = c.get("estacao") or s
            if k not in vis: vis[k] = s
            if any(x.get("e") == "estampa" for x in c.get("elementos", [])): vis[k] = None
        if p.get("montagem") == "pintura" and None in vis.values(): vis = {}   # uma pintura so: as estacoes dividem o mesmo lugar, uma `estampa` forra todas
        e += [f"{s}: a mesa esta sem pintura de fundo (falta `estampa` nesta estacao)" for s in vis.values() if s]
    return e


def assinatura(p):
    """Como o episodio se move, cena a cena. E o que se compara para saber se a montagem ficou repetida."""
    m = p["motor"]; r = []; mt = p.get("montagem"); pre = f"{mt}:" if m != "fora_mesa" and mt not in (None, "cenas", "dentro") else ""   # montagem diferente nao conta como repeticao da original
    for c in p["cenas"].values():
        if m == "fora_mesa": z = (c.get("camera") or {}).get("zoom", [1, 1.05]); r.append(f"{'+' if z[1] >= z[0] else '-'}" + ",".join(sorted(x.get("forma") or x["e"] for x in c.get("elementos", [])))); continue
        if m == "dores_luz": a, b, d = c.get("z0", 1), c.get("z1", 1.08), abs(c.get("dx", 0)) + abs(c.get("dy", 0)) + abs(c.get("x1", c.get("x", 0)) - c.get("x", 0)); t = c.get("entra", "fusao"); q = d >= 60
        else: k = c.get("pontos") or [[.5, .5, 1]]; a, b = k[0][2], k[-1][2]; t = c.get("saida", "fusao"); q = abs(k[0][0] - k[-1][0]) + abs(k[0][1] - k[-1][1]) >= .12
        if m == "dores_luz" and p.get("montagem") == "pintura": a = c.get("zoom", 1); b = c.get("z1", a * 1.06)
        r.append(f"{pre}{c.get('tipo')}/{'lado' if q else 'aproxima' if b >= a else 'afasta'}/{t}")
    return r


def _engessado(p):
    """Trava contra montagem engessada DENTRO do episodio (so vale para episodio inteiro, 6 cenas ou mais)."""
    e = []; s = assinatura(p); m = p["motor"]
    if len(s) < 6: return e
    if m == "fora_mesa":
        if len({x.get("forma") for c in p["cenas"].values() for x in c.get("elementos", []) if x["e"] == "caneta"}) < 2: e.append("engessado: caneta com um gesto so (usar circulo, risco, sublinhado, x, seta)")
        return e
    mt = {None: "cenas", "dentro": "cenas"}.get(p.get("montagem"), p.get("montagem")) if m != "fora_mesa" else "cenas"
    if mt == "pintura":
        if len({(tuple(c.get("ponto") or ()), c.get("zoom")) for c in p["cenas"].values()}) < 6: e.append("engessado: menos de 6 enquadramentos diferentes na mesma pintura")
        return e
    mov = ["/".join(x.split("/")[:2]) for x in s]; so = [x.split("/")[1] for x in s]; tr = {x.split("/")[2] for x in (s[1:] if m == "dores_luz" else s[:-1])}
    for i in range(len(mov) - 3):
        if len(set(mov[i:i + 4])) == 1: e.append(f"engessado: 4 cenas seguidas com o mesmo tipo e movimento ({mov[i]}) a partir da {i + 1}a"); break
    if len(set(so)) < 2 or max(so.count(x) for x in set(so)) > .7 * len(so): e.append("engessado: a camera faz quase sempre o mesmo movimento (variar aproximar, afastar e lado)")
    if m == "dores_luz" and mt != "costas":   # zoom em pintura chapada foi o que deixou o DORES 20 cru
        pl = [k for k, c in p["cenas"].items() if c.get("tipo") == "paisagem" and not c.get("perto")]
        if len(pl) > 2: e.append(f"cru: {len(pl)} pinturas chapadas ({', '.join(pl)}): separar a figura da frente com perto (no maximo 2 sem)")
    if mt == "caminhada" and len({c.get("rumo", "direita") for c in list(p["cenas"].values())[1:]}) < 2: e.append("engessado: a caminhada vai sempre para o mesmo lado (usar rumo: direita, esquerda, sobe, desce)")
    if len(tr) < 2 and mt == "cenas": e.append("engessado: uma transicao so no episodio inteiro")
    if m == "historias_pintura" and [c.get("saida") for c in p["cenas"].values()].count("atravessar") > 3: e.append("atravessar mais de 3 vezes: perde o efeito")
    return e


def anteriores(p, raiz=R.parent):
    """Planos de motor do mesmo quadro feitos ANTES deste, do mais novo ao mais antigo. Nunca compara com os posteriores: um episodio novo nao pode reprovar um ja aprovado."""
    num = lambda e: int(re.search(r"\d+", str(e or "E9999")).group())
    o = [json.loads(f.read_text(encoding="utf8")) for f in sorted((raiz / "contracts").glob("arte_E*.json"), key=lambda f: -int(re.search(r"E(\d+)", f.name).group(1)))]
    return [x for x in o if x.get("motor") == p.get("motor") and num(x["episode"]) < num(p.get("episode"))]


def comparar(p, outros):
    """Trava contra episodio igual ao anterior do mesmo quadro: ideias declaradas, posicao da luz e assinatura da montagem."""
    e = []; v = p.get("variacao") or {}
    for o in outros:
        for k, t in (o.get("variacao") or {}).items():
            if v.get(k) and difflib.SequenceMatcher(None, _n(v[k]), _n(t)).ratio() > .85: e.append(f"variacao.{k} repete a do episodio {o['episode']}")
        if difflib.SequenceMatcher(None, assinatura(p), assinatura(o)).ratio() > .75: e.append(f"montagem quase igual a do episodio {o['episode']} (mesma sequencia de cenas e movimentos)")
    if p.get("motor") in MOTORES:
        from tools.vnc_montagem import conferir as montagem   # dono 26/12/2026: montagem sempre sorteada e alternada
        e += montagem(p, outros)
    if p.get("motor") == "fora_mesa":   # dono 24/12/2026: cor de fundo alterna, video e capa, para nao parecer molde
        for o in outros[:2]:
            if p.get("paleta", "papel") == o.get("paleta", "papel"): e.append(f"paleta {p.get('paleta', 'papel')} igual a do episodio {o['episode']}: alternar a cor de fundo")
    if outros and p.get("luz") and max(abs(a - b) for a, b in zip(p["luz"], outros[0]["luz"])) < 90: e.append(f"luz no mesmo lugar do episodio {outros[0]['episode']}: mudar a posicao")
    return e


def cadastro(p, raiz=R.parent):
    """O motor tem de ser o do quadro registrado em contracts/vnc_numeracao_v1.json."""
    n = json.loads((raiz / "contracts/vnc_numeracao_v1.json").read_text(encoding="utf8")); x = next((x for x in n["episodios"] if x["id"] == p.get("episode")), None)
    if not x: return [f"{p.get('episode')} sem cadastro na numeracao oficial"]
    q = n["quadros"][x["quadro"]]["curto"].upper(); return [] if q == p.get("quadro") else [f"cadastro diz {q}, plano diz {p.get('quadro')}"]


def obra_unica(p, raiz=R.parent):
    """1 obra = 1 vez: nem duas vezes no plano, nem em outro episodio de nenhum quadro. Vale na escrita do plano, ANTES da voz e na montagem (27/12/2026)."""
    from tools.vnc_obras_repetidas import conferir as obras
    us = {}; [us.setdefault(v.get("url"), []).append(k) for k, v in (p.get("obras") or {}).items()]
    return [f"mesma pintura cadastrada duas vezes no plano: {', '.join(k)}" for k in us.values() if len(k) > 1] + [
        f"obra repetida: {i} ja apareceu como {j} ({m}); trocar, ou registrar em contracts/vnc_obras_aceitas_v1.json se forem pinturas diferentes" for j, i, m in obras(p, Path(raiz))]


MESMA_IMAGEM = {("dores_luz", "pintura"), ("dores_luz", "costas"), ("fora_mesa", "pintura")}   # montagens que mostram uma imagem o tempo todo, por natureza


def imagem_repetida(p):
    """Dono, 28/12/2026 15:36: a imagem nao se repete dentro do video sem motivo no contexto. Do 84 (id interno) em diante, repeticao so com `repete`: {obra: motivo}."""
    if int(re.sub(r"\D", "", str(p.get("episode") or "0")) or 0) < 84: return []
    n, pes = {}, (p.get("pessoa") or {}).get("obra"); mot = p.get("repete") or {}
    for s, c in p.get("cenas", {}).items():
        for o in ({c.get("obra")} | {x.get("obra") for x in c.get("elementos", [])}) - {None}: n.setdefault(o, []).append(s)
    rep = {o: v for o, v in n.items() if len(v) > 1}   # a mesma pintura com dois nomes ja para em obra_unica
    if (p.get("motor"), p.get("montagem")) in MESMA_IMAGEM: rep.setdefault(pes or next((o for o in n if o), "?"), ["o video todo"])
    return [f"imagem repetida no video sem motivo: {o} ({', '.join(v)}); trocar a cena, ou escrever `repete`: {{\"{o}\": \"por que a fala pede\"}}" for o, v in rep.items() if len(str(mot.get(o) or "").split()) < 5]


def desenho_das_cenas(p, raiz=R.parent):
    """Dono, 29/12/2026 19:16: "tem legenda e legenda se repetindo na mesma foto". Do 85 (id interno) em diante, o FORA segue as medidas dos 14 refeitos em 29/12 (17 a 30)."""
    n = int(re.sub(r"\D", "", str(p.get("episode") or "0")) or 0)
    if p.get("motor") != "fora_mesa" or n < 85 or len(p.get("cenas", {})) < 6: return []
    f = raiz / f"episodes/{p['episode']}.json"; fala = {c["id"]: _n(" ".join(["", c["text"], ""]).replace(" ", "0")).split("0") for c in json.loads(f.read_text(encoding="utf8"))["scenes"]} if f.exists() else {}
    verso = {k for k, c in p["cenas"].items() if any(x["e"] in ("pagina", "quebra") for x in c["elementos"])}; pilha, sem, rep, tot = [], 0, 0, 0
    for i, (k, c) in enumerate(p["cenas"].items()):
        if k in verso: continue
        tt = [x for x in c["elementos"] if x["e"] == "tira"]; sem += not tt; w = [x for x in fala.get(k, []) if x]; tot += len(w)
        rep += sum(x in w for t in tt for x in map(_n, t["texto"].split()))
        por = {}
        for t in tt: por.setdefault(t.get("estacao") or c.get("estacao"), []).append(t)
        if i and any(sum(t["y"] >= 840 for t in v) > 1 for v in por.values()): pilha.append(k)
    e = []
    if len(pilha) > 3: e.append(f"tira como segunda legenda: duas tiras empilhadas junto da legenda em {len(pilha)} cenas ({', '.join(pilha)}); no maximo 3")
    if sem < 1: e.append(f"desenho das cenas: nenhuma cena sem tira; pelo menos 1 deixa so a imagem falar")
    if tot and rep / tot > .33: e.append(f"tira como segunda legenda: {100 * rep / tot:.0f}% das palavras da fala repetidas em tira (maximo 33%)")
    return e


def completo(p):
    from motores.campos import ignorados
    return validar(p) or ignorados(p) + cadastro(p) + comparar(p, anteriores(p)) + obra_unica(p) + imagem_repetida(p) + desenho_das_cenas(p)


def _montagem(p, mt, est, todos, vai, ger):
    """Regras de cada montagem do FORA (dono, 26/12/2026): peca de uma nao entra na outra e cada uma tem de mostrar a ideia dela."""
    e = []; so = {"quebra": "quebracabeca", "tela": "pintura"}; usa = {c.get("estacao") for c in p["cenas"].values()} | {v.get("estacao") for v in vai}
    for x in todos:
        if x["e"] in so and so[x["e"]] != mt: e.append(f"{x['e']} so existe na montagem {so[x['e']]} (plano diz {mt})")
        if x.get("detalhe") and mt != "pintura": e.append("caneta com detalhe so existe na montagem pintura")
        if x.get("pedacos") and mt != "quebracabeca": e.append("foto em pedacos so existe na montagem quebracabeca")
        if x.get("estacao") and x["estacao"] not in usa: e.append(f"peca em estacao que a camera nunca visita: {x['estacao']}")
    if mt == "mesa":
        if vai or ger or any(x.get("estacao") for x in todos): e.append("camera.vai, camera.geral e estacao por peca nao existem na montagem mesa")
        return e
    for v in vai:
        if v.get("estacao") not in est: e.append(f"camera.vai para estacao inexistente: {v.get('estacao')}")
    if set(est) - usa: e.append(f"estacao sem uso: {', '.join(sorted(set(est) - usa))}")
    if ger and mt != "mural": e.append("camera.geral so existe na montagem mural")
    if mt == "mural":
        if any(not isinstance(v, list) or v[0] > 2 or v[1] > 3 for v in est.values()): return e + ["mural: estacoes em grade de ate 3 colunas por 4 linhas (senao as fotos somem na vista geral)"]
        if len(ger) != 1: e.append("mural: falta a vista geral no fim (camera.geral com em e tira)")
    elif mt == "pintura":
        if sum(x["e"] == "tela" for x in todos) != 1 or any(x["e"] in ("foto", "recorte") for x in todos): e.append("pintura: exatamente uma tela, sem foto nem recorte")
        if any(len(v.get("ponto") or ()) != 2 or not .8 <= v.get("zoom", 0) <= 3 for v in est.values() if isinstance(v, dict)) or any(isinstance(v, list) for v in est.values()): return e + ["pintura: cada estacao precisa de ponto [x,y] e zoom de 0.8 a 3"]
        ult = list(p["cenas"].values())[-1]; f = est.get(ult.get("estacao"), {})
        if f.get("zoom", 9) > 1.1: e.append("pintura: a ultima cena tem de mostrar a obra inteira (zoom ate 1.1)")
    else:
        if any(not isinstance(v, dict) for v in est.values()): return e + [f"{mt}: estacoes sem posicao, no formato {{}}"]
        if mt == "quebracabeca" and not any(x["e"] == "quebra" for x in todos): e.append("quebracabeca: o versiculo tem de vir em pedacos (elemento quebra)")
        if mt == "julgamento":
            co = [k for k, v in est.items() if v.get("corte") is not None]
            if not 1 <= len(co) <= 4: e.append("julgamento: de 1 a 4 telas divididas (estacao com corte)")
            if {v.get("lado") for v in est.values()} < {"dito", "texto"}: e.append("julgamento: usar os dois lados, dito e texto")
            for s, c in p["cenas"].items():
                for x in c.get("elementos", []):
                    k = est.get(x.get("estacao") or c.get("estacao"), {}).get("corte")
                    if k is not None and x.get("y") is not None and x["y"] < k + 40: e.append(f"{s}: peca em y={x['y']} acima do rasgo da folha (minimo {k + 40})")
    return e


def _historias(p):
    """Regras de cada montagem das HISTORIAS (dono, 26/12/2026)."""
    e = []; mt = p.get("montagem", "dentro"); l = list(p["cenas"].items()); so = {"painel": "retabulo", "olho": "mergulho", "cortina": "teatro", "cenario": "teatro", "onda": "mosaico"}
    e += [f"{s}: {k} so existe na montagem {m} (plano diz {mt})" for s, c in l for k, m in so.items() if k in c and m != mt]
    if mt == "dentro": return e
    e += [f"{s}: saida {c['saida']} so existe na montagem original (a passagem e da propria montagem)" for s, c in l if c.get("saida", "fusao") != "fusao"]
    if mt == "teatro":
        e += [f"{s}: cenario desconhecido: {c['cenario']}" for s, c in l if c.get("cenario", "sobe") not in ("sobe", "esquerda", "direita")]
        n = sum(bool(c.get("cortina", s == "S01b")) for s, c in l)
        if len(l) >= 6 and not 2 <= n <= 5: e.append(f"teatro: a cortina fecha de 2 a 5 vezes, so nas viradas (plano fecha {n})")
    if mt == "retabulo":
        q = [c.get("painel") for _, c in l]
        if any(x not in ("esq", "dir", "centro") for x in q): return e + ["retabulo: toda cena precisa de painel (esq, dir ou centro)"]
        if len(l) >= 6:
            if min(q.count(x) for x in ("esq", "dir", "centro")) < 2: e.append("retabulo: no minimo 2 cenas em cada painel (os dois lados da historia e o centro)")
            if q.index("centro") < 4 if "centro" in q else False: e.append("retabulo: a porta do meio abriu cedo demais; ela guarda a virada (centro so depois da S03)")
            if q[-1] != "centro": e.append("retabulo: a ultima cena e no centro (a camera recua e mostra os tres)")
    if mt == "mergulho":
        e += [f"{s}: falta olho [x,y], o ponto da pintura em que a camera entra" for s, c in l[:-1] if len(c.get("olho") or ()) != 2 or not all(0 <= x <= 1 for x in c["olho"])]
    if mt == "mosaico": e += [f"{s}: fogo nao combina com o mosaico (a luz some enquanto as pedras viram)" for s, c in l if c.get("fogo")]
    return e


def _dores(p):
    """Regras de cada montagem do DORES (dono, 26/12/2026): cada uma tem de mostrar a ideia dela e nenhuma mistura peca da outra."""
    e = []; mt = p.get("montagem", "cenas"); l = list(p["cenas"].items()); v = next((i for i, (_, c) in enumerate(l) if c.get("verso")), 0)
    so = {"rumo": "caminhada", "fora": "porta", "vao": "porta", "aberta": "vitral", "sem_pessoa": "costas", "abre": "pintura", "vai": "pintura", "brilho": "pintura"}; tp = {"detalhe": "pintura", "porta": "porta"}
    for s, c in l:
        e += [f"{s}: {k} so existe na montagem {m} (plano diz {mt})" for k, m in so.items() if k in c and m != mt]
        if tp.get(c.get("tipo"), mt) != mt: e.append(f"{s}: tipo {c['tipo']} so existe na montagem {tp[c['tipo']]} (plano diz {mt})")
    e += [f"{k} so existe na montagem {m}" for k, m in (("pessoa", "costas"), ("vitral", "vitral")) if p.get(k) and mt != m]
    if mt == "caminhada": e += [f"{s}: rumo desconhecido: {c['rumo']}" for s, c in l if c.get("rumo", "direita") not in ("direita", "esquerda", "sobe", "desce")]
    if mt == "pintura":
        if any(c.get("tipo") != "detalhe" or not c.get("grupo") for _, c in l) or len({c.get("obra") for _, c in l}) != 1: return e + ["pintura: todas as cenas sao do tipo detalhe, da mesma obra e com o mesmo grupo"]
        q = [(s, x) for s, c in l for x in [c, *(c.get("vai") or [])]]; r = [s for s, x in q if len(x.get("ponto") or ()) != 2 or not 1 <= x.get("zoom", 0) <= 3]
        if r: return e + [f"{r[0]}: detalhe precisa de ponto [x,y] e zoom de 1 a 3"]
        if any(x.get("abre", 0) > .35 for _, c in l[:v] for x in [c, *(c.get("vai") or [])]): e.append("pintura: antes do versiculo o escuro nao abre (abre ate .35)")
        if max(x.get("abre", 0) for s, x in q if s == l[v][0]) < .9: e.append("pintura: no versiculo o escuro tem de abrir (abre 1)")
        if min(x["zoom"] for _, x in q[-3:]) > 1.35: e.append("pintura: o final tem de mostrar a obra aberta (zoom ate 1.35)")
    if mt == "porta":
        if l[0][1].get("tipo") != "porta" or len(l[0][1].get("vao") or ()) != 4 or any(x.get("tipo") == "porta" for _, x in l[1:]): return e + ["porta: so a S01 e do tipo porta, com vao [x0,y0,x1,y1] na pintura"]
        if len(l) >= 6 and sum(not x.get("fora") for _, x in l[2:]) < 4: e.append("porta: a camera precisa atravessar e ficar do lado de dentro (no minimo 4 cenas sem fora)")
        if len(l) >= 6 and not l[-1][1].get("fora"): e.append("porta: a ultima cena volta para fora da porta (fora: true)")
        if any(x.get("fora") and x.get("verso") for _, x in l): e.append("porta: o versiculo acontece do lado de dentro")
    if mt == "vitral":
        x = {"forma": "ogiva", "colunas": 2, "linhas": 3, **(p.get("vitral") or {})}
        if x["forma"] not in ("ogiva", "redonda", "reta") or x["colunas"] not in (2, 4) or x["linhas"] not in (2, 3): e.append("vitral: forma ogiva, redonda ou reta; colunas 2 ou 4; linhas 2 ou 3")
        if len(l) >= 6 and (l[-1][1].get("aberta") or l[-1][1].get("verso")): e.append("vitral: a ultima cena volta a ser vista pela janela (sem aberta)")
        if sum(bool(c.get("aberta") or c.get("verso")) for _, c in l) > len(l) * .6: e.append("vitral: janela aberta em quase todo o video: a montagem some")
    if mt == "costas":
        q = p.get("pessoa") or {}
        if any(not q.get(k) for k in ("obra", "contorno", "centro", "tela")): return e + ["costas: pessoa precisa de obra, contorno, centro e tela"]
        if l[0][1].get("sem_pessoa") or l[-1][1].get("sem_pessoa"): e.append("costas: a pessoa abre e fecha o video (S01 e ultima cena com ela)")
        if sum(bool(c.get("sem_pessoa")) for _, c in l) > len(l) * .5: e.append("costas: a pessoa some em mais da metade do video")
    return e


def _fora(p):
    e = []; vivos = []; verso = _n(p.get("versiculo", ""))
    if not verso: e.append("versiculo obrigatorio")
    if p.get("paleta") not in paletas(): e.append(f"paleta obrigatoria: uma de {', '.join(paletas())}")
    cs = list(p["cenas"].values())
    mt = p.get("montagem", "mesa"); est = p.get("estacoes", {}); todos = [x for c in cs for x in c.get("elementos", [])]; vai = [v for c in cs for v in (c.get("camera") or {}).get("vai", [])]; ger = [c["camera"]["geral"] for c in cs if (c.get("camera") or {}).get("geral")]
    e += _montagem(p, mt, est, todos, vai, ger)
    if (len({tuple(v) for v in est.values()}) if mt in ("mesa", "mural") and not any(isinstance(v, dict) for v in est.values()) else len(est)) < 5: e.append("menos de 5 estacoes na mesa: fica parado")
    if not any(x["e"] in ("pagina", "quebra") for x in todos): e.append("falta a pagina com o texto biblico")
    for s, c in p["cenas"].items():
        if c.get("estacao") not in p.get("estacoes", {}): e.append(f"{s}: estacao inexistente")
        for x in c.get("elementos", []):
            if x["e"] in ("recorte", "foto", "tira", "pagina", "etiqueta", "quebra") and x.get("y", 0) < LOGO_BAIXO: e.append(f"{s}: {x['e']} em y={x.get('y')} invade a logo (minimo {LOGO_BAIXO})")
            if x["e"] == "foto" and x.get("y", 0) < 390: e.append(f"{s}: foto em y={x.get('y')}: a fita encosta na logo (minimo 390)")
            if x["e"] == "tira":
                if x["y"] > 1290 or x["y"] + round(x.get("fs", 86) * 1.3) > LEGENDA_TOPO: e.append(f"{s}: tira {x['texto']!r} invade a legenda (terminar ate y {LEGENDA_TOPO})")
                if x["texto"] != x["texto"].upper(): e.append(f"{s}: tira em maiusculas")
                vivos.append(x)
    fim = p.get("frase_final")   # o que fica escrito na virada tem de estar no versiculo
    if fim is None: e.append("frase_final obrigatoria (texto que sobra na virada)")
    elif verso and _n(fim) not in verso: e.append(f"frase_final difere do versiculo: {fim!r}")
    return e


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["check"]: x = conferir(); print("\n".join(x) or "MOTORES_SELO_OK " + ", ".join(f"{m} v{s['versao']}" for m, s in selos().items())); sys.exit(bool(x))
    elif a[:1] == ["selar"] and len(a) == 3: print(selar(a[1], a[2]))
    elif a[:1] == ["plano"]: x = completo(json.loads(Path(a[1]).read_text(encoding="utf8"))); print("\n".join(x) or "PLANO_OK"); sys.exit(bool(x))
    elif a[:1] == ["exigir"]:
        f = R.parent / f"contracts/arte_{a[1]}.json"
        if not f.exists(): print(f"VNC_MOTOR_TRAVA falta o plano {f.name}"); sys.exit(1)
        p = json.loads(f.read_text(encoding="utf8"))
        x = completo(p) if p.get("motor") else ["plano sem motor: e o visual antigo (pintura em tela cheia), bloqueado desde 23/12/2026. Escrever o plano no motor do quadro (motores/README.md)"]
        if not x:
            from motores import identidade; c = R.parent / f"episodes/{a[1]}.json"; x = identidade.conferir_plano(p, json.loads(c.read_text(encoding="utf8")) if c.exists() else {})
        print("\n".join("VNC_MOTOR_TRAVA " + i for i in x) or f"MOTOR_OK {p['motor']}"); sys.exit(bool(x))
    else: sys.exit(__doc__)
