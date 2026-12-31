"""ENTRADA UNICA da producao (pessoa, IA ou GitHub usam a mesma). "Produza o proximo video" = iniciar + seguir o que `status` mandar.
  python tools/vnc_producao.py iniciar [--quadro FORA|DORES|HDB] [--tema "..."] [--referencia "Livro 1:2"] [--atmosfera drama] [--pedido ID]
  python tools/vnc_producao.py grade              a grade da semana: dia, hora, video e situacao de cada um
  python tools/vnc_producao.py status [EP]        tudo, ou um: etapa, quem age, comando
  python tools/vnc_producao.py retomar EP         reabre se cancelada e diz o menor trabalho que falta
  python tools/vnc_producao.py cancelar EP "motivo"   nada mais dispara neste episodio; nada e apagado
  python tools/vnc_producao.py refazer EP [previa|capa|montagem]   arma run/linha.json para esta etapa
  python tools/vnc_producao.py validar [EP]       confere tudo que da para conferir sem internet
  python tools/vnc_producao.py resultado EP       onde estao video, capa, legenda e ficha
Nao gera voz, nao gasta, nao publica, nao aprova e nao apaga. Um episodio por vez: enquanto houver um em criacao, `iniciar` devolve esse mesmo."""
import argparse, datetime, json, re, sys, unicodedata, uuid
from pathlib import Path
R = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(R))
from tools import vnc_cores as C, vnc_linha as L, vnc_montagem as V  # noqa: E402
ABERTA = ("EM_CRIACAO",)
MOTOR = {"FORA": "fora_mesa", "DORES": "dores_luz", "HDB": "historias_pintura"}


def _n(s): return re.sub(r"[^a-z0-9]", "", unicodedata.normalize("NFD", s or "").encode("ascii", "ignore").decode().lower())
def _ref(s): m = re.match(r"\s*(.+?)\s*(\d+)(?::(\d+))?", s or ""); return (_n(m.group(1)), m.group(2), m.group(3)) if m and s.strip() else None
def _num(root): return L.ler(root / "contracts/vnc_numeracao_v1.json")
def _regs(root): return [L.ler(f) for f in sorted((root / "data/linha").glob("E*.json"), key=lambda f: int(f.stem[1:]))]
def _grava(ep, d, root): f = root / f"data/linha/{ep}.json"; f.parent.mkdir(parents=True, exist_ok=True); f.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf8")
def _agora(): return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%MZ")


def ja_usada(p, root):
    """A pauta ja virou episodio? Compara referencia (livro, capitulo, primeiro versiculo) e titulo."""
    feitos = [(x["titulo"], x["referencia"], x["id"]) for x in _num(root)["episodios"]] + [(g["cadastro"]["titulo"], g["cadastro"].get("referencia", ""), g["episodio"]) for g in _regs(root) if g.get("cadastro") and g.get("estado") != "CANCELADA"]
    for t, r, e in feitos:
        if _n(t) == _n(p["tema"]) or (_ref(p.get("referencia")) and _ref(p["referencia"]) == _ref(r)): return e
    return None


def proxima_pauta(quadro, root=R):
    return next((p for p in L.ler(root / "data/pautas.json")["pautas"] if p["quadro"] == quadro and not p.get("rejeitada") and not ja_usada(p, root)), None)


def proximo_quadro(root):   # DORES e FORA se alternam; HISTORIAS so quando pedido (voz depende do dono)
    u = [x["quadro"] for x in _num(root)["episodios"] if x["quadro"] in ("DORES", "FORA")] + [g["cadastro"]["quadro"] for g in _regs(root) if g.get("cadastro") and g.get("estado") != "CANCELADA" and g["cadastro"]["quadro"] != "HDB"]
    return "FORA" if u and u[-1] == "DORES" else "DORES"


def iniciar(root=R, quadro=None, tema=None, referencia=None, atmosfera=(), pedido=None):
    """Devolve (episodio, registro, mensagem). Mesmo pedido = mesma producao; pedido novo = episodio novo."""
    regs = _regs(root)
    if pedido:
        g = next((g for g in regs if (g.get("solicitacao") or {}).get("id") == pedido), None)
        if g: return g["episodio"], g, "pedido repetido: devolvendo a mesma producao, nada foi criado"
    ab = next((g for g in regs if g.get("estado") in ABERTA), None)
    if ab: return ab["episodio"], ab, "ja ha um episodio em criacao (regra: um por vez). Terminar ou cancelar este antes"
    quadro = quadro or proximo_quadro(root); assert quadro in MOTOR, f"quadro desconhecido: {quadro}"
    if tema: p = next((x for x in L.ler(root / "data/pautas.json")["pautas"] if x["quadro"] == quadro and _n(x["tema"]) == _n(tema)), None) or {"tema": tema.upper(), "referencia": referencia or "", "atmosferas": [], "nota": "tema pedido pelo dono"}
    else:
        p = proxima_pauta(quadro, root)
        if not p: raise SystemExit(f"banco de pautas de {quadro} acabou: acrescentar em data/pautas.json")
    u = ja_usada(p, root)
    if u: raise SystemExit(f"tema ja usado em {L.nome(u, root)}: escolher outro ou dizer que e um novo enfoque")
    n = _num(root); ids = [int(x["id"][1:]) for x in n["episodios"]] + [int(g["episodio"][1:]) for g in regs]; ep = f"E{max(ids) + 1:02d}"
    num = max([x["numero"] for x in n["episodios"] if x["quadro"] == quadro] + [g["cadastro"]["numero"] for g in regs if g.get("cadastro") and g["cadastro"]["quadro"] == quadro and g.get("estado") != "CANCELADA"] + [0]) + 1
    while str(num) in L.ler(root / "data/pautas.json").get("numeros_reservados", {}).get(quadro, {}): num += 1   # numero com roteiro pronto fora do cadastro
    at = list(atmosfera) or p.get("atmosferas", []); cor = C.escolher(ep, at, root) if quadro == "FORA" else None; mont = V.escolher(ep, root, motor=MOTOR[quadro]) if MOTOR[quadro] in V.CATALOGO else None
    g = {"episodio": ep, "estado": "EM_CRIACAO", "solicitacao": {"id": pedido or uuid.uuid4().hex[:12], "quando": _agora(), "tema_informado": bool(tema)}, "motor": MOTOR[quadro],
         "cadastro": {"quadro": quadro, "numero": num, "titulo": p["tema"], "referencia": p.get("referencia") or referencia or "", "nota": p.get("nota", ""), "atmosferas": at, "familiaridade": p.get("familiaridade", "HIPÓTESE")}, "cor": cor, "montagem": mont, "tentativas": 0, "dono_aprovou": False, "historico": []}
    if cor is None: g.pop("cor")
    if mont is None: g.pop("montagem")
    _grava(ep, g, root); return ep, g, "producao criada"


def cancelar(ep, motivo, root=R):
    g = L.registro(ep, root)
    if not g: raise SystemExit("episodio sem producao aberta")
    if g.get("dono_aprovou"): raise SystemExit("video ja aprovado pelo dono: nao se cancela, decide-se a postagem")
    g["antes_de_cancelar"] = {k: g.get(k) for k in ("estado", "motivos", "parou_em")}; g.update(estado="CANCELADA", motivos=[motivo], quando=_agora()); _grava(ep, g, root); return g


def retomar(ep, root=R):
    g = L.registro(ep, root)
    if g.get("estado") == "CANCELADA":
        ab = next((x["episodio"] for x in _regs(root) if x.get("estado") in ABERTA), None)
        if ab and (g.get("antes_de_cancelar") or {}).get("estado") in ABERTA: raise SystemExit(f"ja ha um episodio em criacao ({ab}): um por vez. Terminar ou cancelar antes de reabrir")
        v = g.pop("antes_de_cancelar", None) or {}; g["estado"] = v.get("estado") or "EM_CRIACAO"; g["motivos"] = v.get("motivos") or []
        if v.get("parou_em"): g["parou_em"] = v["parou_em"]
        _grava(ep, g, root)
    return L.modo(ep, root) if g.get("impressao") else ("criar", None, "seguir o proximo passo do painel")


def refazer(ep, etapa="montagem", root=R):
    """previa = so os quadros parados (run/arte.json); capa = so a capa, se o video montado ainda existe; montagem = o video inteiro, desde a previa."""
    md, run, por = L.modo(ep, root); (root / "run").mkdir(exist_ok=True)
    if etapa == "previa": d = {"episode": ep, "only": "previa", "nonce": uuid.uuid4().hex[:10]}; (root / "run/arte.json").write_text(json.dumps(d) + "\n", encoding="utf8"); return d
    if etapa == "capa" and L.registro(ep, root).get("estado") == "FEITO_ANTES_DA_LINHA": raise SystemExit("video feito antes da linha: nao ha montagem guardada para reaproveitar. Usar refazer EP montagem")
    if etapa == "capa" and md != "so_capa": raise SystemExit(f"nada mudou na capa desde o ultimo video, ou o video montado expirou ({por}). Mudar capa_motor/titulo e chamar de novo")
    d = {"episodio": ep, "nonce": uuid.uuid4().hex[:10]}
    if etapa != "capa": d["refazer"] = True
    (root / "run/linha.json").write_text(json.dumps(d) + "\n", encoding="utf8"); return d


def validar(ep=None, root=R):
    from motores import travas as T
    e = [f"cores: {x}" for x in C.conferir(root)] + list(T.conferir())
    for f in sorted((root / "contracts").glob(f"arte_{ep or 'E*'}.json")):
        p = L.ler(f)
        if p.get("motor"): e += [f"{p['episode']}: {x}" for x in T.completo(p)]
    for g in _regs(root):
        if ep in (None, g["episodio"]) and g.get("estado") == "PRONTO_PARA_ASSISTIR" and g.get("impressao") != L.impressao(g["episodio"], root): e.append(f"{g['episodio']}: o conteudo mudou depois do video ({L.modo(g['episodio'], root)[2]})")
    return e


def resultado(ep, root=R):
    g = L.registro(ep, root); L_ = [f"{g.get('nome') or L.nome(ep, root)}: {g.get('estado', 'sem registro')}"]
    if g.get("run_id"): L_ += [f"Execucao: https://github.com/BORELLITO/verbo-no-chao-privado/actions/runs/{g['run_id']}", "Artefato arte-build (3 dias): master.mp4, capa.jpg, captions.srt, palavras.json, report.json", "Artefato conferencia: quadros.jpg, conferencia.txt, ficha.md, ficha.json"]
    if g.get("dono_aprovou"): L_.append("Aprovado pelo dono; versao guardada: Drive, VERBO NO CHAO/ESTOQUE")
    return "\n".join(L_)


def status(ep=None, root=R):
    if ep: return L.painel(ep, root)
    r = [f"{g['episodio']}  {L.nome(g['episodio'], root)}  [{'APROVADO' if g.get('dono_aprovou') else g['estado']}]" + (f"  {'; '.join(g['motivos'])}" if g.get("motivos") else "") for g in _regs(root)]
    q = proximo_quadro(root); p = proxima_pauta(q, root); return "\n".join(r + ["", f"Proxima pauta livre: {q} — {p['tema']} ({p['referencia'] or 'referencia a definir'})" if p else "Banco de pautas vazio"])


def grade(root=R):
    """[(quando, nome, situacao)] da grade vigente. PRONTO = aprovado pelo dono e guardado; o resto precisa ser produzido."""
    n = _num(root)["quadros"]; r = []
    for x in L.ler(root / "data/grade_atual.json")["itens"]:
        g = L.registro(x["id"], root) if x.get("id") else {}
        r.append((datetime.datetime.fromisoformat(x["quando"]), f"{n[x['quadro']]['curto'].upper()} {x['numero']} — {x['titulo']}", "POSTADO" if x.get("postado") else "PRONTO" if g.get("dono_aprovou") else "ESPERANDO O DONO ASSISTIR" if g.get("estado") == "PRONTO_PARA_ASSISTIR" else "EM PRODUCAO" if g else "A PRODUZIR"))
    return r


def painel_grade(root=R):
    d = L.ler(root / "data/grade_atual.json"); r = grade(root); c = lambda s: sum(x[2] == s for x in r)
    return "\n".join([f"{q:%d/%m %H:%M}  {n}  [{s}]" for q, n, s in r] + ["", f"{len(r)} videos | postados {c('POSTADO')} | prontos {c('PRONTO')} | a produzir {c('A PRODUZIR')}", "POSTAGEM: " + ("LIBERADA pelo dono" + (f" ate {d['liberada_ate']}; depois disso falta a liberacao dele" if d.get("liberada_ate") else "") if d.get("postagem_liberada_pelo_dono") else "SUSPENSA (so o dono libera)")])


def main(a=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); s = p.add_subparsers(dest="c", required=True)
    i = s.add_parser("iniciar"); [i.add_argument(f"--{k}") for k in ("quadro", "tema", "referencia", "pedido")]; i.add_argument("--atmosfera", action="append", default=[])
    for k in ("retomar", "resultado"): s.add_parser(k).add_argument("ep")
    for k in ("status", "validar"): s.add_parser(k).add_argument("ep", nargs="?")
    s.add_parser("grade"); c = s.add_parser("cancelar"); c.add_argument("ep"); c.add_argument("motivo"); f = s.add_parser("refazer"); f.add_argument("ep"); f.add_argument("etapa", nargs="?", default="montagem", choices=["previa", "capa", "montagem"])
    a = p.parse_args(a)
    if getattr(a, "ep", None) and not L.ep_valido(a.ep): sys.exit("episodio invalido (use o id interno, ex.: E37)")
    if a.c == "iniciar": ep, g, m = iniciar(quadro=a.quadro, tema=a.tema, referencia=a.referencia, atmosfera=a.atmosfera, pedido=a.pedido); print(m); print(json.dumps({k: g.get(k) for k in ("episodio", "estado", "solicitacao", "motor", "cadastro", "cor", "montagem") if g.get(k)}, ensure_ascii=False, indent=1)); print(status(ep))
    elif a.c == "status": print(status(a.ep))
    elif a.c == "grade": print(painel_grade())
    elif a.c == "retomar": md, run, por = retomar(a.ep); print(f"MODO: {md}" + (f" (video do run {run})" if run else "") + f"\nPOR QUE: {por}\n"); print(status(a.ep))
    elif a.c == "cancelar": cancelar(a.ep, a.motivo); print("cancelada; nada foi apagado. Se houver execucao rodando, pare em Actions > Cancel workflow"); print(status(a.ep))
    elif a.c == "refazer": print("armado:", refazer(a.ep, a.etapa))
    elif a.c == "validar": e = validar(a.ep); print("\n".join(e) or "VALIDACAO_OK"); return 1 if e else 0
    elif a.c == "resultado": print(resultado(a.ep))
    if a.c in ("iniciar", "cancelar", "refazer") or a.c == "retomar": print("\nFALTA GRAVAR: git add data/linha run, commit e push no main (sem isso outra sessao nao ve).")
    return 0


if __name__ == "__main__": sys.exit(main())
