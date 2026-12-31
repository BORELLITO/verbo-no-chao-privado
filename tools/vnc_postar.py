"""Postagem na hora, nas 4 redes, uma vez por episodio. Este arquivo NAO fala com nenhuma rede: decide, confere, prepara e registra.
  status                       proximo da grade, travas abertas ou fechadas e o que falta
  ensaio [EP] [--em ISO] [--saida PASTA]   modo de teste: confere tudo e gera o pacote das 4 redes fora do repo; nunca arma nada
  armar EP                     so com a liberacao do dono: grava run/instagram.json e run/facebook.json (o push publica)
  registrar EP REDE ESTADO [LINK]   ESTADO = publicado | falhou | nao_verificado; publicado exige link
Travas: liberacao com a frase do dono, Meta liberada, ordem da grade, janela de horario, video aprovado, midia e capa, legenda, sem repetir rede."""
import argparse, datetime as dt, json, sys, uuid
from pathlib import Path
R = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(R))
from agents.vnc_pipeline_gate import render_posting
REDES = ("youtube", "tiktok", "instagram", "facebook"); META = ("instagram", "facebook")
ESTADOS = ("publicado", "falhou", "nao_verificado"); BRT = dt.timezone(dt.timedelta(hours=-3))
ANTES, DEPOIS = dt.timedelta(minutes=40), dt.timedelta(minutes=90); LIMITE = {"tiktok": 2200, "instagram": 2200, "facebook": 2200, "youtube": 5000}

SEM_CONVITE = {"E32"}   # FORA 15: saiu em 25/12 16:20, antes de o dono confirmar o convite (17:05)


class Trava(RuntimeError): pass


def ler(p, vazio=None): return json.loads(p.read_text(encoding="utf8")) if p.exists() else vazio
def gravar(p, d): p.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf8")
def grade(root=R): return ler(root / "data/grade_atual.json")
def feitos(root=R): return ler(root / "data/postagens.json", {})
def completo(ep, post): return all(post.get(ep, {}).get(r, {}).get("estado") == "publicado" for r in REDES)
def proximo(g, post): return next((x for x in g["itens"] if not completo(x["id"], post)), None)


def liberacao(g):
    """Falhas de autorizacao. Aprovar video ou grade nao abre nenhuma destas."""
    l = g.get("liberacao") or {}; e = []
    if g.get("postagem_liberada_pelo_dono") is not True or not str(l.get("frase") or "").strip() or not l.get("quando"): e.append("POSTAGEM SUSPENSA: falta a liberacao do dono (frase, data e hora)")
    if g.get("meta_liberada_pelo_dono") is not True: e.append("META PARADA: Instagram e Facebook sem liberacao do dono; as 4 redes saem iguais ou nenhuma sai")
    return e


def fora_da_liberacao(x, g):
    """Estar na grade nao libera postar: depois de `liberada_ate`, so com liberacao nova do dono (31/12/2026)."""
    ate = g.get("liberada_ate")
    return f"POSTAGEM NAO LIBERADA: a liberacao do dono vai ate {ate}; este video e de {x['quando'][:10]}" if ate and x["quando"][:10] > ate else None


def textos(ep, root=R):
    t = render_posting(ler(root / f"episodes/{ep}.json"))
    return {"youtube": {"titulo": t["youtube_titulo"], "descricao": t["youtube_descricao"]}, "tiktok": {"descricao": t["tiktok"]},
            "instagram": {"descricao": t["instagram"]}, "facebook": {"descricao": t.get("facebook") or t["instagram"]}}


def conteudo(ep, root=R):
    """Falhas do que vai ao ar: aprovacao, video, capa e legendas."""
    e, m = [], ler(root / "publicacao/midia_v1.json")
    if not ler(root / f"data/linha/{ep}.json", {}).get("dono_aprovou"): e.append("video sem aprovacao do dono")
    if not m["public_ids"].get(ep): e.append("video fora da hospedagem")
    if not m["capas"].get(ep) or not (root / f"publicacao/capas_arte/{ep}.jpg").exists(): e.append("capa fora da hospedagem ou do repo")
    else:
        import hashlib
        from agents.vnc_naming import entry
        x = entry(ep, root); dono = f"vnc/{x['quadro']}{x['numero']}-".lower()
        if not (str(m["public_ids"].get(ep) or dono).startswith(dono) and m["capas"][ep].startswith(dono + "capa-")): e.append("video ou capa da hospedagem e de outro episodio")
        if not m["capas"][ep].endswith("-" + hashlib.sha256((root / f"publicacao/capas_arte/{ep}.jpg").read_bytes()).hexdigest()[:10]): e.append("a capa do repo nao e a da hospedagem: rodar upload_capa antes")
    from agents.vnc_script_review import revisao_independente
    ok, por = revisao_independente(ep, ler(root / f"episodes/{ep}.json"), root)
    if not ok: e.append(f"sem revisao biblica independente valida: {por}")
    from tools.vnc_linha import impressao
    velha, nova = ler(root / f"data/linha/{ep}.json", {}).get("impressao"), impressao(ep, root)
    if velha and (mud := [k for k in ("roteiro", "voz", "plano") if velha.get(k) != nova[k]]): e.append(f"{', '.join(mud)} mudou depois do video aprovado: conferir antes de postar")
    if ep not in SEM_CONVITE and (ler(root / f"episodes/{ep}.json").get("posting") or {}).get("convite_redes") is not True: e.append("legenda sem o convite para seguir as outras redes (posting.convite_redes: true)")
    t = textos(ep, root)
    if len(t["youtube"]["titulo"]) > 100: e.append("titulo do YouTube passa de 100 caracteres")
    for r in REDES:
        n = len(t[r]["descricao"])
        if not n or n > LIMITE[r]: e.append(f"legenda {r}: {n} caracteres")
        if "[" in t[r]["descricao"] or "PREENCHER" in t[r]["descricao"]: e.append(f"legenda {r} com campo por preencher")
    return e


def vez(ep, agora, root=R):
    """Falhas de ordem, horario e repeticao."""
    g, post, e = grade(root), feitos(root), []; x = next((i for i in g["itens"] if i["id"] == ep), None)
    if not x: return ["fora da grade"]
    if (f := fora_da_liberacao(x, g)): e.append(f)
    mesmo = [f"{i['quadro']} {i['numero']}" for i in g["itens"] if i["id"] != ep and i["quando"][:10] == x["quando"][:10]]
    if mesmo: e.append(f"grade com dois videos no mesmo dia (tambem {', '.join(mesmo)}): e 1 por dia")
    if completo(ep, post): return ["ja publicado nas 4 redes: nao repetir"]
    p = proximo(g, post)
    if p["id"] != ep: e.append(f"fora de ordem: antes vem {p['quadro']} {p['numero']}")
    q = dt.datetime.fromisoformat(x["quando"])
    if agora < q - ANTES: e.append(f"cedo demais: a hora e {q:%d/%m %H:%M}")
    if agora > q + DEPOIS: e.append(f"passou da hora ({q:%d/%m %H:%M}): remarcar e mostrar ao dono, nunca postar em lote")
    if any(v.get("estado") == "nao_verificado" for v in post.get(ep, {}).values()): e.append("rede NAO VERIFICADA: olhar o perfil antes de tentar de novo")
    return e


def pacote(ep, root=R):
    m = ler(root / "publicacao/midia_v1.json"); x = next(i for i in grade(root)["itens"] if i["id"] == ep); t = textos(ep, root); post = feitos(root).get(ep, {})
    base = "https://res.cloudinary.com/pyeqnvoh"
    return {"id": ep, "nome": f"{x['quadro']} {x['numero']} — {x['titulo']}", "quando": x["quando"], "video": f"{base}/video/upload/{m['public_ids'][ep]}.mp4", "capa": f"{base}/image/upload/{m['capas'][ep]}.jpg",
            "rotulo_ia": True, "para_criancas": False, "visibilidade": "publico", "redes": {r: {**t[r], "falta": post.get(r, {}).get("estado") != "publicado"} for r in REDES}}


def gatilhos(ep, root=R):
    x = next(i for i in grade(root)["itens"] if i["id"] == ep); n = uuid.uuid4().hex[:10]
    z = dt.datetime.fromisoformat(x["quando"]).astimezone(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"); post = feitos(root).get(ep, {}); falta = lambda r: post.get(r, {}).get("estado") != "publicado"
    g = {"instagram": {"mode": "publish", "episodio": ep, "publicar_em": z, "liberado_pelo_dono": True, "nonce": n}, "facebook": {"mode": "publicar", "episodio": ep, "publicar_em": z, "liberado_pelo_dono": True, "nonce": n}}
    return {r: v for r, v in g.items() if falta(r)}


def ensaio(ep, agora, saida=None, root=R):
    """Falhas de conteudo e de vez reprovam; a trava de liberacao fechada e o esperado e so aparece no relatorio."""
    e = conteudo(ep, root) + vez(ep, agora, root); p = pacote(ep, root) if not any("hospedagem" in x for x in e) else None
    if saida and p:
        s = Path(saida).resolve()
        if s == root or root in s.parents: raise Trava("--saida precisa ficar fora do repositorio")
        s.mkdir(parents=True, exist_ok=True); gravar(s / f"{ep}.json", p); gravar(s / f"{ep}_gatilhos_NAO_ENVIADOS.json", {r: {**v, "liberado_pelo_dono": False, "dry_run": True} for r, v in gatilhos(ep, root).items()})
    return e, liberacao(grade(root)), p


def armar(ep, agora, root=R):
    e = liberacao(grade(root)) + conteudo(ep, root) + vez(ep, agora, root)
    if e: raise Trava("BLOQUEADO: " + " | ".join(e))
    if str(grade(root).get("via") or "").startswith("navegador"): raise Trava("BLOQUEADO: as 4 redes saem pelo navegador do dono; nao armar a API")
    g = gatilhos(ep, root)
    for r, v in g.items(): gravar(root / f"run/{r}.json", v)
    return sorted(g)


def registrar(ep, rede, estado, link=None, root=R, agora=None):
    if rede not in REDES or estado not in ESTADOS: raise Trava(f"rede {REDES}, estado {ESTADOS}")
    if liberacao(grade(root)): raise Trava("BLOQUEADO: sem liberacao nao existe postagem para registrar")
    if not any(x["id"] == ep for x in grade(root)["itens"]): raise Trava("fora da grade: so entra com liberacao nova do dono, e antes na grade")
    if (f := fora_da_liberacao(next(x for x in grade(root)["itens"] if x["id"] == ep), grade(root))): raise Trava(f"BLOQUEADO: {f}")
    if estado == "publicado" and not str(link or "").startswith("https://"): raise Trava("publicado exige o link conferido")
    d = feitos(root); d.setdefault(ep, {})
    if d[ep].get(rede, {}).get("estado") == "publicado" and d[ep][rede].get("link") != link: raise Trava("ja publicado com outro link: possivel duplicidade, conferir o perfil")
    d[ep][rede] = {"estado": estado, "link": link, "quando": (agora or dt.datetime.now(BRT)).isoformat(timespec="minutes")}; gravar(root / "data/postagens.json", d)
    if completo(ep, d):
        g = grade(root)
        for x in g["itens"]: x.update(postado=True) if x["id"] == ep else None
        gravar(root / "data/grade_atual.json", g)
    return d[ep]


def main(argv=None):
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); s = a.add_subparsers(dest="c", required=True); s.add_parser("status")
    x = s.add_parser("ensaio"); x.add_argument("ep", nargs="?"); x.add_argument("--em"); x.add_argument("--saida"); x = s.add_parser("armar"); x.add_argument("ep")
    x = s.add_parser("registrar"); [x.add_argument(k) for k in ("ep", "rede", "estado")]; x.add_argument("link", nargs="?"); a = a.parse_args(argv); agora = dt.datetime.now(BRT)
    try:
        if a.c == "status":
            g, post = grade(), feitos(); p = proximo(g, post); print("PROXIMO:", f"{p['quando'][:16]} {p['quadro']} {p['numero']} — {p['titulo']} ({p['id']})" if p else "grade concluida")
            for l in liberacao(g) or ["travas do dono abertas"]: print("TRAVA:", l)
            if p: print("CONTEUDO:", conteudo(p["id"]) or "OK"); print("REDES:", {r: post.get(p["id"], {}).get(r, {}).get("estado", "-") for r in REDES})
        elif a.c == "ensaio":
            p = proximo(grade(), feitos()); ep = a.ep or p["id"]; e, tr, k = ensaio(ep, (lambda q: q if q.tzinfo else q.replace(tzinfo=BRT))(dt.datetime.fromisoformat(a.em)) if a.em else agora, a.saida)
            print("ENSAIO", k["nome"] if k else ep); print("TRAVAS DO DONO:", tr or "abertas"); print("ENSAIO_REPROVADO " + " | ".join(e) if e else "ENSAIO_OK nada foi enviado a nenhuma rede"); return int(bool(e))
        elif a.c == "armar": print("ARMADO (falta o push):", armar(a.ep, agora))
        else: print(json.dumps(registrar(a.ep, a.rede, a.estado, a.link), ensure_ascii=False))
    except Trava as x: print(x); return 1
    return 0


if __name__ == "__main__": sys.exit(main())
