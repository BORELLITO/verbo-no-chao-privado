"""LINHA INTEIRA: diz onde o episodio esta, quem age agora e qual e o comando. Serve para qualquer IA e para o dono.
  python tools/vnc_linha.py                 todos os episodios com motor, uma linha cada
  python tools/vnc_linha.py <EP>            etapa por etapa + UM proximo passo
  python tools/vnc_linha.py <EP> --pacote   tudo o que uma IA precisa para escrever o plano (cole num chat sem acesso ao GitHub)
Uso interno do workflow vnc-linha.yml: preparo | registrar | guardar.
Nada aqui gera voz, gasta, publica ou aprova. PRONTO_PARA_ASSISTIR nao e aprovacao: quem aprova e o dono."""
import datetime, hashlib, json, os, re, sys
from pathlib import Path
R = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(R))
ACTIONS = "https://github.com/BORELLITO/verbo-no-chao-privado/actions/workflows/vnc-linha.yml"
OK, FALTA, NV = "OK", "FALTA", "NAO VERIFICADO"


def ler(p): return json.loads(Path(p).read_text(encoding="utf8"))
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest() if Path(p).exists() else None
def ep_valido(e): return bool(re.fullmatch(r"E\d{2,3}", str(e or "")))


def nome(ep, root=R):
    n = ler(root / "contracts/vnc_numeracao_v1.json"); x = next((x for x in n["episodios"] if x["id"] == ep), None)
    if x: return f"{n['quadros'][x['quadro']]['curto'].upper()} {x['numero']} — {x['titulo']}"
    c = registro(ep, root).get("cadastro"); return f"{n['quadros'][c['quadro']]['curto'].upper()} {c['numero']} — {c['titulo']} (provisorio)" if c else None


def registro(ep, root=R):
    f = root / f"data/linha/{ep}.json"; return ler(f) if f.exists() else {}


SO_CAPA_EP, SO_CAPA_PLANO = {"title_lines", "cover", "cover_quadro", "cover_style"}, {"capa", "capa_motor"}
SEM_EFEITO = {"posting", "_instrucoes", "selection", "audio_link_file"}   # texto da postagem nao muda o video nem a capa
VIDEO, MAX_TENTATIVAS, VALIDADE_H = ("roteiro", "voz", "plano"), 3, 60    # 1a tentativa + 2 correcoes por defeito; artefato do GitHub dura 72 h


def impressao(ep, root=R):
    """O que define cada parte. roteiro+voz+plano = o video; capa = so a capa. Mudou a capa, o video continua valendo; mudou a postagem, nada cai."""
    e, p = (ler(f) if f.exists() else {} for f in (root / f"episodes/{ep}.json", root / f"contracts/arte_{ep}.json")); h = lambda d: hashlib.sha256(json.dumps(d, sort_keys=True, ensure_ascii=False).encode()).hexdigest() if d else None
    return {"roteiro": h({k: v for k, v in e.items() if k not in SO_CAPA_EP | SEM_EFEITO}), "voz": sha(root / f"assets/voice/{ep}.mp3"), "plano": h({**{k: v for k, v in p.items() if k not in SO_CAPA_PLANO}, **({"_som": ler(s)} if (s := root / f"contracts/som_{ep}.json").exists() else {})}),
            "capa": h({**{k: v for k, v in e.items() if k in SO_CAPA_EP}, **{f"plano.{k}": v for k, v in p.items() if k in SO_CAPA_PLANO}})}


def versoes(ep, root=R):
    """Versao de cada configuracao usada nesta execucao (rastreio; motor mais novo nao derruba video ja aprovado)."""
    p = root / f"contracts/arte_{ep}.json"; m = ler(p).get("motor") if p.exists() else None; v = lambda x: ler(root / f"motores/{x}/trava.json")["versao"] if (root / f"motores/{x}/trava.json").exists() else None
    return {"nucleo": v("nucleo"), m: v(m), "commit": os.environ.get("GITHUB_SHA", "")[:12]} if m else {}


def conteudo_previa(ep, root=R):
    """Tudo que a previa desenha: plano, falas, capa, logo, letras e codigo dos motores. A voz nao entra: a previa usa tempo estimado pelo texto."""
    from motores import travas as T
    e, p = (ler(f) if f.exists() else {} for f in (root / f"episodes/{ep}.json", root / f"contracts/arte_{ep}.json")); tp = root / f"contracts/tempos_{ep}.json"
    return hashlib.sha256(json.dumps([p, [[s.get("id"), s.get("text")] for s in e.get("scenes", [])], {k: v for k, v in e.items() if k in SO_CAPA_EP}, T.hash_de("nucleo"), T.hash_de(p["motor"]) if p.get("motor") else None, sha(tp) if tp.exists() else None, [sha(f) for f in (R / "assets/vnc_logo.png", R / "tools/vnc_motor_previa.py", *sorted(x for x in (R / "motores/nucleo").iterdir() if x.suffix in (".ttf", ".woff2")))]], sort_keys=True, ensure_ascii=False).encode()).hexdigest()


def previa_ok(ep, run, root=R, agora=None):
    """Chamado pelo GitHub depois de uma previa avulsa sem avisos: a linha nao repete a mesma previa."""
    f = root / f"data/linha/previas/{ep}.json"; f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(json.dumps({"episodio": ep, "conteudo": conteudo_previa(ep, root), "run": str(run), "quando": (agora or datetime.datetime.now(datetime.timezone.utc)).strftime("%Y-%m-%dT%H:%MZ")}, indent=1) + "\n", encoding="utf8"); return f


def previa_vale(ep, root=R):
    f = root / f"data/linha/previas/{ep}.json"; return f.exists() and ler(f).get("conteudo") == conteudo_previa(ep, root)


def trocado(g):
    """O video que vai ao Drive e o ultimo conferido. Montagem avulsa anotada pela metade mandaria o antigo (DORES 35, 29/12/2026)."""
    c = ((g.get("etapas") or {}).get("conferencia") or {}).get("run"); return bool(c) and str(c) != str(g.get("run_id"))


def modo(ep, root=R, agora=None, refazer=False):
    """Menor trabalho que fecha o episodio: (modo, run com o video, explicacao). nada | completo | sem_previa | so_capa | so_conferencia."""
    g, i = registro(ep, root), impressao(ep, root); a = g.get("impressao") or {}; et = g.get("etapas") or {}; est = g.get("estado"); mt = et.get("montagem") or {}
    ja = previa_vale(ep, root)
    if refazer: return ("sem_previa", None, "refazer pedido; a previa deste mesmo plano ja passou sem avisos") if ja else ("completo", None, "refazer pedido")
    if est == "CANCELADA": return "nada", None, "producao cancelada: use retomar para reabrir"
    if est == "FEITO_ANTES_DA_LINHA": return "nada", None, f"video feito antes da linha (run {g['run_id']}): para refazer, marque refazer"
    if est == "BLOQUEADO": return "nada", None, "bloqueado depois de " + str(g.get("tentativas")) + " tentativas com o mesmo defeito: " + "; ".join(g.get("motivos", [])) + ". Corrigir a causa e marcar refazer"
    vid, cap = all(a.get(k) == i[k] for k in VIDEO), a.get("capa") == i["capa"]
    if est == "PRONTO_PARA_ASSISTIR" and vid and cap: return "nada", g["run_id"], "este video ja esta pronto, com o mesmo texto, voz, plano e capa"
    h = ((agora or datetime.datetime.now(datetime.timezone.utc)) - datetime.datetime.strptime(mt["quando"], "%Y-%m-%dT%H:%MZ").replace(tzinfo=datetime.timezone.utc)).total_seconds() / 3600 if mt.get("ok") else 1e9
    if vid and h < VALIDADE_H: return ("so_conferencia", mt["run"], "a montagem ja estava pronta: falta conferir") if cap else ("so_capa", mt["run"], "so a capa mudou: o video montado continua valendo")
    if vid and cap and (et.get("previa") or {}).get("ok"): return "sem_previa", None, "a previa ja tinha passado com este mesmo conteudo"
    return ("sem_previa", None, "a previa deste mesmo plano ja passou sem avisos") if ja else ("completo", None, "conteudo novo ou alterado")


def etapas(ep, root=R):
    """[(etapa, situacao, detalhe, quem, comando)] na ordem da producao. So leitura e sem internet."""
    from agents import vnc_pipeline_gate as G, vnc_prevoice as P, vnc_script_review as S, vnc_theology_gate as TH
    r = []; add = lambda n, erros, quem, cmd: r.append((n, FALTA if erros else OK, "; ".join(erros[:3]) if erros else "", quem, cmd))
    f = root / f"episodes/{ep}.json"; nm = nome(ep, root); cfg = ler(f) if f.exists() else None
    add("1 cadastro e roteiro", ([] if nm and "(provisorio)" not in nm else ["sem numero oficial em contracts/vnc_numeracao_v1.json"]) + ([] if cfg else [f"falta episodes/{ep}.json"]) + ([] if not cfg or len(cfg["scenes"]) == 12 else ["o roteiro precisa de 12 cenas"]),
        "IA", f"1) por {ep} em contracts/vnc_numeracao_v1.json (quadro, numero, titulo final, referencia) e rodar python -m agents.vnc_naming doc --write; 2) copiar episodes/_MODELO_EPISODIO.json para episodes/{ep}.json e escrever as 12 cenas; regras em docs/05 e docs/09")
    if not (nm and cfg) or "(provisorio)" in nm: return r
    from agents import vnc_naming as N
    novo = N.historias(ep, root); antigo = nm.startswith("HIST") and not novo; lib = not nm.startswith("HIST") or N.entry(ep, root)["numero"] in ler(root / "contracts/vnc_voice_v1.json").get("historias_autorizadas", []); voz = root / f"assets/voice/{ep}.mp3"; pronta = voz.exists() and cfg.get("audio_sha256") == sha(voz)
    if pronta and antigo: r.append(("2 teologia e revisao", NV, "narracao anterior ao fluxo atual; os textos de HISTORIAS tem regra propria (docs/05)", "-", "-"))
    else:
        st, er, _ = TH.check_theology(ep, root) if TH.strict(ep) else ("APROVADO_TEOLOGICO", [], [])
        ok, why = S.revisao_independente(ep, cfg, root)
        add("2 teologia e revisao", (er if st != "APROVADO_TEOLOGICO" else []) + ([] if ok else [f"revisao independente: {why}"]), "IA (revisor diferente de quem escreveu)", f"python -m agents.vnc_prevoice prompt {ep}")
    add("3 som do episodio", [] if pronta and antigo else P.music_check(ep, cfg, root), "IA", f"python tools/vnc_som.py criar {ep}; escrever ideia, funcao e porque de cada cena (som/INSTRUCOES.md); assinar e validar")
    pl = root / f"contracts/arte_{ep}.json"; plano = ler(pl) if pl.exists() else {}
    add("4 plano de montagem", G.check_motor(plano, cfg, root) if plano.get("motor") else [f"falta {pl.name} no motor do quadro"], "IA", f"python tools/vnc_linha.py {ep} --pacote; depois python -m motores.travas plano contracts/{pl.name}")
    add("5 voz", [] if pronta else ["voz ausente" if not voz.exists() else "a voz nao confere com o sha do episodio"], "IA (autorizada pelo dono: UMA geracao, so com pre-voz OK)" if lib else "DONO autoriza a voz deste quadro; depois a IA dispara", f"python -m agents.vnc_prevoice {ep} ate OK; depois docs/09, passo da voz. Ao terminar, a montagem dispara sozinha")
    g = registro(ep, root); vale = bool(g.get("impressao")) and g["impressao"] == impressao(ep, root)
    if g.get("estado") == "CANCELADA": return r + [("6 producao", FALTA, "CANCELADA: " + "; ".join(g.get("motivos", [])), "DONO decide", f"python tools/vnc_producao.py retomar {ep}")]
    disparo = f'Actions > "VNC Linha inteira" > Run workflow > {ep} ({ACTIONS}) ou run/linha.json {{"episodio":"{ep}","nonce":"<novo>"}} e push'
    if vale and g.get("estado") == "PRONTO_PARA_ASSISTIR": r.append(("6 previa, montagem e conferencia", OK, f"run {g['run_id']} em {g['quando']}", "MAQUINA", disparo))
    elif g.get("estado") == "FEITO_ANTES_DA_LINHA": return r + [("6 a 8 video, aprovacao e Drive", NV, f"feito antes da linha (run {g['run_id']}). NAO refazer sem pedido do dono; situacao em docs/01", "-", "-")]
    elif not g or g.get("estado") == "EM_CRIACAO": r.append(("6 previa, montagem e conferencia", NV, "a linha ainda nao rodou neste episodio", "MAQUINA", disparo))
    else: r.append(("6 previa, montagem e conferencia", FALTA, f"mudou depois do ultimo video ({modo(ep, root)[2]})" if not vale else f"{g.get('estado')}: " + "; ".join(g.get("motivos", [])[:3]), "MAQUINA", disparo))
    r.append(("7 aprovacao", OK if vale and g.get("dono_aprovou") else FALTA, "", "DONO assiste e aprova", 'depois do ok dele: mesma tela, etapa "guardar" e a caixa "O dono assistiu e aprovou"'))
    r.append(("8 Drive ESTOQUE", NV if vale and g.get("drive") else FALTA, "envio pedido; conferir a pasta" if vale and g.get("drive") else "", "MAQUINA", "dispara junto com a etapa guardar"))
    return r


def proximo(es):
    """A primeira etapa que falta; a 6 sem registro tambem conta."""
    return next((e for e in es if e[1] == FALTA or (e[0].startswith("6 previa") and e[1] != OK)), None)


def painel(ep, root=R):
    g = registro(ep, root)
    if g.get("estado") == "CANCELADA": return f"== {nome(ep, root) or ep} (id interno {ep}) ==\nCANCELADA: {'; '.join(g.get('motivos', []))}\n\nPROXIMO PASSO: nenhum\nQUEM: DONO decide se reabre\nCOMO: python tools/vnc_producao.py retomar {ep}"
    es = etapas(ep, root); p = proximo(es); L = [f"== {nome(ep, root) or ep} (id interno {ep}) =="]
    L += [f"[{s:^14}] {n}" + (f" — {d}" if d else "") for n, s, d, _, _ in es]
    L += ["", f"PROXIMO PASSO: {p[0][2:]}", f"QUEM: {p[3]}", f"COMO: {p[4]}"] if p else ["", "Nada a fazer na linha. Postagem: docs/18 (so com liberacao do dono)."]
    return "\n".join(L)


def resumo(root=R):
    L = []
    for f in sorted((root / "contracts").glob("arte_E*.json")):
        ep = f.stem[5:]
        if ler(f).get("motor") and nome(ep, root): p = proximo(etapas(ep, root)); L.append(f"{ep}  {nome(ep, root)}  ->  {p[0][2:] if p else 'nada a fazer na linha (docs/01)'}")
    for f in sorted((root / "data/linha").glob("E*.json")):   # aberto e ainda sem plano: tambem aparece
        ep = f.stem
        if ler(f).get("estado") == "EM_CRIACAO" and not (root / f"contracts/arte_{ep}.json").exists(): p = proximo(etapas(ep, root)); L.append(f"{ep}  {nome(ep, root)}  ->  {p[0][2:]}  [EM CRIACAO]")
    return "\n".join(L)


def pacote(ep, root=R):
    """Contexto completo numa colagem so. Le os arquivos vigentes na hora: nao existe copia para envelhecer."""
    from motores import travas as T
    n = ler(root / "contracts/vnc_numeracao_v1.json"); x = next((x for x in n["episodios"] if x["id"] == ep), None)
    if not x or not (root / f"episodes/{ep}.json").exists(): raise SystemExit("o pacote do plano so existe depois do cadastro e do roteiro.\n" + painel(ep, root))
    q = n["quadros"][x["quadro"]]["curto"].upper()
    m = next(k for k, v in T.MOTORES.items() if v == q); cfg = ler(root / f"episodes/{ep}.json")
    ant = T.anteriores({"motor": m, "episode": ep}, root); bloco = lambda t, c: f"\n\n######## {t}\n{c}"; txt = lambda p: (root / p).read_text(encoding="utf8")
    s = f"""TAREFA: escrever contracts/arte_{ep}.json, o plano de montagem de {nome(ep, root)}, no motor `{m}`.
Responda SO com o JSON completo. Campos obrigatorios: episode "{ep}", motor "{m}", quadro "{q}", variacao, obras, cenas (S01 a S12) e os do motor.
Regras: tempo sempre por palavra falada ("S04:amor"), nunca em segundos. Obra so com link do Wikimedia Commons e licenca livre conferida; se nao conferiu, diga NAO VERIFICADO. Nao invente titulo, autor, licenca nem texto biblico. Nao mude o roteiro.
Depois: python -m motores.travas plano contracts/arte_{ep}.json ate PLANO_OK. As travas decidem, nao a sua opiniao."""
    s += bloco("ROTEIRO (texto exato da narracao)", "\n".join(f"{c['id']} [{c['block']}] {c['text']}" for c in cfg["scenes"]) + f"\nReferencia: {cfg['reference']}\nVersiculo: {json.dumps(cfg.get('anchor_verse'), ensure_ascii=False)}\nTitulo: {' '.join(cfg.get('title_lines', []))}")
    s += bloco("IDENTIDADE DOS QUADROS (nao desviar)", __import__("motores.identidade", fromlist=["x"]).ficha()) + bloco("REGRAS DE TODOS OS MOTORES (legenda, logo, areas, som)", txt("motores/README.md")) + bloco(f"COMO MONTAR: {m}", txt(f"motores/{m}/INSTRUCOES.md")) + bloco(f"MEMORIA: {m}", txt(f"motores/{m}/MEMORIA.md")) + bloco("MEMORIA: nucleo", txt("motores/nucleo/MEMORIA.md"))
    if m == "fora_mesa": s += bloco("COR DE FUNDO DESTE EPISODIO (ja sorteada; use exatamente esta em `paleta`)", json.dumps(registro(ep, root).get("cor") or __import__("tools.vnc_cores", fromlist=["x"]).escolher(ep, root=root), ensure_ascii=False))
    from tools import vnc_montagem as V   # os tres quadros tem montagem sorteada
    s += bloco("MONTAGEM DESTE EPISODIO (ja sorteada; use exatamente esta em `montagem` e siga a secao dela nas INSTRUCOES)", json.dumps(registro(ep, root).get("montagem") or V.escolher(ep, root, motor=m), ensure_ascii=False))
    s += bloco("JA USADO NESTE QUADRO (nao repetir)", json.dumps([{"episodio": a["episode"], "variacao": a.get("variacao"), "paleta": a.get("paleta"), "tipo_de_montagem": a.get("montagem", V.CATALOGO[m][1]), "luz": a.get("luz"), "montagem": T.assinatura(a), "obras": sorted(o["url"] for o in a.get("obras", {}).values())} for a in ant[:4]], ensure_ascii=False, indent=1))
    if ant: s += bloco(f"EXEMPLO DE FORMATO ({ant[0]['episode']}): copie a estrutura, nunca as ideias", json.dumps(ant[0], ensure_ascii=False))
    return s


# ---------- uso do workflow ----------
def saida(**kv):
    with open(os.environ.get("GITHUB_OUTPUT", os.devnull), "a", encoding="utf8") as f:
        for k, v in kv.items(): f.write(f"{k}={v}\n")


def escrever(t):
    print(t)
    with open(os.environ.get("GITHUB_STEP_SUMMARY", os.devnull), "a", encoding="utf8") as f: f.write(t + "\n")


def pedido(env, root=R):
    """Devolve (episodio, motivo_para_nao_rodar) conforme quem disparou: botao, run/linha.json ou fim da voz."""
    ev = env.get("EVENTO", "")
    if ev == "workflow_dispatch": e = env.get("EP_ENTRADA", "").strip().upper()
    elif ev == "push":
        d = ler(root / "run/linha.json") if (root / "run/linha.json").exists() else {}; e = d.get("episodio")
        if ep_valido(e) and d.get("nonce") and d["nonce"] == registro(e, root).get("pedido"): return e, "pedido repetido: este nonce ja foi atendido"
    elif ev == "workflow_run":
        ing = "ingest" in env.get("ORIGEM", ""); d = ler(root / ("run/ingest_voice.json" if ing else "run/voice.json")); e = d.get("episode")
        if not ing and d.get("mode") != "generate": return e, "a voz so foi conferida, nada novo para montar"
        g = registro(e, root)
        if g.get("estado") == "PRONTO_PARA_ASSISTIR" and g.get("impressao") == impressao(e, root): return e, "este video ja esta pronto"
    else: return None, f"evento desconhecido: {ev}"
    return (e, None) if ep_valido(e) else (None, f"episodio invalido: {e!r} (use o id interno, ex.: E37)")


def _quer(env, campo, root):
    """refazer / aceitar avisos: da caixa do botao ou do run/linha.json."""
    d = ler(root / "run/linha.json") if env.get("EVENTO") == "push" and (root / "run/linha.json").exists() else {}
    return env.get(campo.upper()) == "true" or d.get(campo) is True


def preparo(env=os.environ, root=R, agora=None):
    from agents import vnc_pipeline_gate as G
    ep, nao = pedido(env, root); auto = env.get("EVENTO") == "workflow_run"
    if not nao:
        md, run, porque = modo(ep, root, agora, _quer(env, "refazer", root))
        if md == "nada": nao, auto = porque, True   # nada a fazer nao e erro
        elif registro(ep, root).get("cor") and (root / f"contracts/arte_{ep}.json").exists() and ler(root / f"contracts/arte_{ep}.json").get("paleta") != registro(ep, root)["cor"]["paleta"]: nao, auto = f"a cor do plano nao e a escolhida para este episodio ({registro(ep, root)['cor']['paleta']}): a retomada preserva a direcao de cor", False
    if nao: saida(segue="nao", episodio=ep or "", modo="nada"); escrever(f"### Linha nao iniciou\n{nao}"); return 0 if auto or "repetido" in nao else 1
    es = etapas(ep, root); erros = [f"{n}: {d}" for n, s, d, _, _ in es if n[0] in "12345" and s == FALTA]
    from agents import vnc_naming as N
    if not erros and (N.historias(ep, root) or not nome(ep, root).startswith("HIST")): erros = G.pre(ep, root)   # portao completo (roteiro, teologia com texto biblico, voz, postagem)
    saida(segue="nao" if erros else "sim", episodio=ep, modo="nada" if erros else md, run_montagem=run or "", aceitar="sim" if _quer(env, "aceitar_avisos", root) else "nao")
    escrever(f"### Preparo: {md} ({porque})\n```\n" + painel(ep, root) + "\n```" + ("\n**Parou aqui:**\n" + "\n".join(f"- {e}" for e in erros) if erros else ""))
    return 1 if erros and not auto else 0


def registrar(env=os.environ, root=R, agora=None):
    """Memoria da linha: grava onde parou, por que, com qual versao e quantas vezes. Qualquer IA retoma daqui."""
    ep, md = env["EPISODIO"], env.get("MODO") or "completo"; res = {k: env.get(k, "") for k in ("PREVIA", "MONTAGEM", "CONFERENCIA", "CAPA")}; av = int(env.get("AVISOS") or 0); mot = []; ant = registro(ep, root); et = {k: dict(v) for k, v in (ant.get("etapas") or {}).items()}
    q = (agora or datetime.datetime.now(datetime.timezone.utc)).strftime("%Y-%m-%dT%H:%MZ"); run = env["GITHUB_RUN_ID"]; imp = impressao(ep, root)
    if md == "completo": et = {"previa": {"ok": res["PREVIA"] == "success" and av == 0, "run": run, "quando": q}}
    if md == "sem_previa" and previa_vale(ep, root): pv = ler(root / f"data/linha/previas/{ep}.json"); et["previa"] = {"ok": True, "run": pv["run"], "quando": pv["quando"]}   # a previa avulsa conta
    if md in ("completo", "sem_previa"): et["montagem"] = {"ok": res["MONTAGEM"] == "success", "run": run, "quando": q}
    if "cancelled" in res.values(): est = "INTERROMPIDA"; mot.append("a execucao foi interrompida: rodar de novo continua do ultimo ponto valido")
    elif md == "completo" and res["PREVIA"] != "success": est = "PAROU_NA_PREVIA"; mot.append("a previa falhou: ler o log")
    elif md == "completo" and res["MONTAGEM"] == "skipped": est = "PAROU_NOS_AVISOS"; mot.append(f"{av} aviso(s) na previa: corrigir o plano e rodar de novo")
    elif md in ("completo", "sem_previa") and res["MONTAGEM"] != "success": est = "PAROU_NA_MONTAGEM"; mot.append("a montagem, a capa ou o audio reprovou: ler o log")
    elif md == "so_capa" and res["CAPA"] != "success": est = "PAROU_NA_CAPA"; mot.append("a capa nova reprovou; o video montado continua valendo")
    elif res["CONFERENCIA"] != "success": est = "PAROU_NA_CONFERENCIA"; mot.append("o video reprovou na conferencia: ler conferencia.txt")
    else: est = "PRONTO_PARA_ASSISTIR"; et.setdefault("montagem", {})["run"] = run; et["conferencia"] = {"ok": True, "run": run, "quando": q}   # esta execucao republica o pacote completo
    # o mesmo defeito conta entre versoes: conteudo novo nao zera o contador; so um resultado bom zera
    tent = 0 if est in ("PRONTO_PARA_ASSISTIR", "INTERROMPIDA") else ant.get("tentativas", 0) + 1 if (ant.get("parou_em") or ant.get("estado")) == est else 1; parou = est
    if tent >= MAX_TENTATIVAS: mot.append(f"mesmo defeito em {tent} tentativas ({est})"); est = "BLOQUEADO"
    if est == "INTERROMPIDA": tent = ant.get("tentativas", 0); parou = ant.get("parou_em")
    f = root / f"data/linha/{ep}.json"; f.parent.mkdir(parents=True, exist_ok=True); hist = (ant.get("historico") or []) + ([{k: ant.get(k) for k in ("estado", "run_id", "quando", "motivos")}] if ant.get("run_id") else [])
    d = {**{k: ant[k] for k in ("cor", "montagem", "motor", "cadastro", "solicitacao") if k in ant}, "episodio": ep, "nome": nome(ep, root), "estado": est, "parou_em": None if est == "PRONTO_PARA_ASSISTIR" else parou, "motivos": mot, "tentativas": tent, "avisos_previa": av, "modo": md, "run_id": run, "pedido": env.get("NONCE") or None,
         "impressao": imp, "versoes": versoes(ep, root), "etapas": et, "quando": q, "dono_aprovou": False, "drive": None, "historico": hist[-10:]}
    f.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf8"); saida(estado=est); print("VNC_REGISTRO", json.dumps(d, ensure_ascii=False))
    escrever(f"### {d['nome']}: {est}\n" + "\n".join(f"- {m}" for m in mot) + ("\n1. Baixe **arte-build** no fim desta pagina (3 dias) e assista.\n2. Gostou? Run workflow > etapa **guardar** > marque que voce aprovou.\n\nConferencia por maquina nao e aprovacao. Nada foi publicado." if est == "PRONTO_PARA_ASSISTIR" else "")); return 0


def guardar(env=os.environ, root=R):
    """So depois do ok do dono: libera o envio ao Drive do MESMO video que ele assistiu."""
    ep, nao = pedido(env, root); g = registro(ep, root) if ep else {}
    erro = nao or ("falta marcar que o dono assistiu e aprovou" if env.get("DONO_APROVOU") != "true" else None) or (None if g.get("estado") == "PRONTO_PARA_ASSISTIR" else "nao ha video pronto da linha para este episodio") or ("o registro aponta para uma execucao diferente da conferida: corrigir run_id antes de guardar" if trocado(g) else None) or (None if g.get("impressao") == impressao(ep, root) else "texto, voz ou plano mudou depois do video assistido: rodar a linha de novo")
    if erro: escrever(f"### Nao guardou\n{erro}"); return 1
    g.update(dono_aprovou=True, drive="pedido"); (root / f"data/linha/{ep}.json").write_text(json.dumps(g, ensure_ascii=False, indent=1) + "\n", encoding="utf8")
    saida(run_id=g["run_id"], episodio=ep); escrever(f"### {g['nome']}: envio ao Drive pedido\nConferir a pasta ESTOQUE. Nada foi publicado."); return 0


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a: print(resumo())
    elif a[0] in ("preparo", "registrar", "guardar"): sys.exit(globals()[a[0]]())
    elif a[0] == "previa_ok" and len(a) == 3 and ep_valido(a[1]): print("VNC_PREVIA_REGISTRADA", previa_ok(a[1], a[2]).relative_to(R))
    elif ep_valido(a[0]): print(pacote(a[0]) if "--pacote" in a else painel(a[0]))
    else: sys.exit(__doc__)
