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
    return f"{n['quadros'][x['quadro']]['curto'].upper()} {x['numero']} — {x['titulo']}" if x else None


def registro(ep, root=R):
    f = root / f"data/linha/{ep}.json"; return ler(f) if f.exists() else {}


def impressao(ep, root=R):
    """O que define o video: texto, voz e plano. Mudou um deles, o video pronto deixa de valer."""
    return {"roteiro": sha(root / f"episodes/{ep}.json"), "voz": sha(root / f"assets/voice/{ep}.mp3"), "plano": sha(root / f"contracts/arte_{ep}.json")}


def etapas(ep, root=R):
    """[(etapa, situacao, detalhe, quem, comando)] na ordem da producao. So leitura e sem internet."""
    from agents import vnc_pipeline_gate as G, vnc_prevoice as P, vnc_script_review as S, vnc_theology_gate as TH
    r = []; add = lambda n, erros, quem, cmd: r.append((n, FALTA if erros else OK, "; ".join(erros[:3]) if erros else "", quem, cmd))
    f = root / f"episodes/{ep}.json"; nm = nome(ep, root); cfg = ler(f) if f.exists() else None
    add("1 cadastro e roteiro", ([] if nm else ["sem numero oficial em contracts/vnc_numeracao_v1.json"]) + ([] if cfg else [f"falta episodes/{ep}.json"]) + ([] if not cfg or len(cfg["scenes"]) == 12 else ["o roteiro precisa de 12 cenas"]),
        "IA", "copiar episodes/_MODELO_EPISODIO.json; regras em docs/05 e docs/09")
    if not (nm and cfg): return r
    voz = root / f"assets/voice/{ep}.mp3"; pronta = voz.exists() and cfg.get("audio_sha256") == sha(voz)
    if pronta and nm.startswith("HIST"): r.append(("2 teologia e revisao", NV, "narracao anterior ao fluxo atual; os textos de HISTORIAS tem regra propria (docs/05)", "-", "-"))
    else:
        st, er, _ = TH.check_theology(ep, root) if TH.strict(ep) else ("APROVADO_TEOLOGICO", [], [])
        ok, why = S.revisao_independente(ep, cfg, root)
        add("2 teologia e revisao", (er if st != "APROVADO_TEOLOGICO" else []) + ([] if ok else [f"revisao independente: {why}"]), "IA (revisor diferente de quem escreveu)", f"python -m agents.vnc_prevoice prompt {ep}")
    add("3 musica", [] if pronta and nm.startswith("HIST") else P.music_check(ep, cfg, root), "MAQUINA", f'run/curate.json {{"episode":"{ep}","mode":"music","nonce":"<novo>"}} e push')
    pl = root / f"contracts/arte_{ep}.json"; plano = ler(pl) if pl.exists() else {}
    add("4 plano de montagem", G.check_motor(plano, cfg, root) if plano.get("motor") else [f"falta {pl.name} no motor do quadro"], "IA", f"python tools/vnc_linha.py {ep} --pacote; depois python -m motores.travas plano contracts/{pl.name}")
    add("5 voz", [] if pronta else ["voz ausente" if not voz.exists() else "a voz nao confere com o sha do episodio"], "DONO autoriza, IA dispara (gasta credito)", f"python -m agents.vnc_prevoice {ep} ate OK; depois docs/09, passo da voz. Ao terminar, a montagem dispara sozinha")
    g = registro(ep, root); vale = bool(g) and g.get("impressao") == impressao(ep, root)
    disparo = f'Actions > "VNC Linha inteira" > Run workflow > {ep} ({ACTIONS}) ou run/linha.json {{"episodio":"{ep}","nonce":"<novo>"}} e push'
    if vale and g.get("estado") == "PRONTO_PARA_ASSISTIR": r.append(("6 previa, montagem e conferencia", OK, f"run {g['run_id']} em {g['quando']}", "MAQUINA", disparo))
    elif g.get("estado") == "FEITO_ANTES_DA_LINHA": return r + [("6 a 8 video, aprovacao e Drive", NV, f"feito antes da linha (run {g['run_id']}). NAO refazer sem pedido do dono; situacao em docs/01", "-", "-")]
    elif not g: r.append(("6 previa, montagem e conferencia", NV, "a linha ainda nao rodou neste episodio (conferir docs/01 antes)", "MAQUINA", disparo))
    else: r.append(("6 previa, montagem e conferencia", FALTA, "texto, voz ou plano mudou depois do ultimo video" if not vale else f"{g.get('estado')}: " + "; ".join(g.get("motivos", [])[:3]), "MAQUINA", disparo))
    r.append(("7 aprovacao", OK if vale and g.get("dono_aprovou") else FALTA, "", "DONO assiste e aprova", 'depois do ok dele: mesma tela, etapa "guardar" e a caixa "O dono assistiu e aprovou"'))
    r.append(("8 Drive ESTOQUE", NV if vale and g.get("drive") else FALTA, "envio pedido; conferir a pasta" if vale and g.get("drive") else "", "MAQUINA", "dispara junto com a etapa guardar"))
    return r


def proximo(es):
    """A primeira etapa que falta; a 6 sem registro tambem conta."""
    return next((e for e in es if e[1] == FALTA or (e[0].startswith("6 previa") and e[1] != OK)), None)


def painel(ep, root=R):
    es = etapas(ep, root); p = proximo(es); L = [f"== {nome(ep, root) or ep} (id interno {ep}) =="]
    L += [f"[{s:^14}] {n}" + (f" — {d}" if d else "") for n, s, d, _, _ in es]
    L += ["", f"PROXIMO PASSO: {p[0][2:]}", f"QUEM: {p[3]}", f"COMO: {p[4]}"] if p else ["", "Nada a fazer na linha. Postagem: docs/18 (so com liberacao do dono)."]
    return "\n".join(L)


def resumo(root=R):
    L = []
    for f in sorted((root / "contracts").glob("arte_E*.json")):
        ep = f.stem[5:]
        if ler(f).get("motor") and nome(ep, root): p = proximo(etapas(ep, root)); L.append(f"{ep}  {nome(ep, root)}  ->  {p[0][2:] if p else 'nada a fazer na linha (docs/01)'}")
    return "\n".join(L)


def pacote(ep, root=R):
    """Contexto completo numa colagem so. Le os arquivos vigentes na hora: nao existe copia para envelhecer."""
    from motores import travas as T
    n = ler(root / "contracts/vnc_numeracao_v1.json"); x = next(x for x in n["episodios"] if x["id"] == ep); q = n["quadros"][x["quadro"]]["curto"].upper()
    m = next(k for k, v in T.MOTORES.items() if v == q); cfg = ler(root / f"episodes/{ep}.json")
    ant = T.anteriores({"motor": m, "episode": ep}, root); bloco = lambda t, c: f"\n\n######## {t}\n{c}"; txt = lambda p: (root / p).read_text(encoding="utf8")
    s = f"""TAREFA: escrever contracts/arte_{ep}.json, o plano de montagem de {nome(ep, root)}, no motor `{m}`.
Responda SO com o JSON completo. Campos obrigatorios: episode "{ep}", motor "{m}", quadro "{q}", variacao, obras, cenas (S01 a S12) e os do motor.
Regras: tempo sempre por palavra falada ("S04:amor"), nunca em segundos. Obra so com link do Wikimedia Commons e licenca livre conferida; se nao conferiu, diga NAO VERIFICADO. Nao invente titulo, autor, licenca nem texto biblico. Nao mude o roteiro.
Depois: python -m motores.travas plano contracts/arte_{ep}.json ate PLANO_OK. As travas decidem, nao a sua opiniao."""
    s += bloco("ROTEIRO (texto exato da narracao)", "\n".join(f"{c['id']} [{c['block']}] {c['text']}" for c in cfg["scenes"]) + f"\nReferencia: {cfg['reference']}\nVersiculo: {json.dumps(cfg.get('anchor_verse'), ensure_ascii=False)}\nTitulo: {' '.join(cfg.get('title_lines', []))}")
    s += bloco("REGRAS DE TODOS OS MOTORES (legenda, logo, areas, som)", txt("motores/README.md")) + bloco(f"COMO MONTAR: {m}", txt(f"motores/{m}/INSTRUCOES.md")) + bloco(f"MEMORIA: {m}", txt(f"motores/{m}/MEMORIA.md")) + bloco("MEMORIA: nucleo", txt("motores/nucleo/MEMORIA.md"))
    if m == "fora_mesa": s += bloco("PALETAS", txt("motores/fora_mesa/paletas.json"))
    s += bloco("JA USADO NESTE QUADRO (nao repetir)", json.dumps([{"episodio": a["episode"], "variacao": a.get("variacao"), "paleta": a.get("paleta"), "luz": a.get("luz"), "montagem": T.assinatura(a), "obras": sorted(o["url"] for o in a.get("obras", {}).values())} for a in ant[:4]], ensure_ascii=False, indent=1))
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
    elif ev == "push": e = ler(root / "run/linha.json").get("episodio") if (root / "run/linha.json").exists() else None
    elif ev == "workflow_run":
        ing = "ingest" in env.get("ORIGEM", ""); d = ler(root / ("run/ingest_voice.json" if ing else "run/voice.json")); e = d.get("episode")
        if not ing and d.get("mode") != "generate": return e, "a voz so foi conferida, nada novo para montar"
        g = registro(e, root)
        if g.get("estado") == "PRONTO_PARA_ASSISTIR" and g.get("impressao") == impressao(e, root): return e, "este video ja esta pronto"
    else: return None, f"evento desconhecido: {ev}"
    return (e, None) if ep_valido(e) else (None, f"episodio invalido: {e!r} (use o id interno, ex.: E37)")


def preparo(env=os.environ, root=R):
    from agents import vnc_pipeline_gate as G
    ep, nao = pedido(env, root); auto = env.get("EVENTO") == "workflow_run"
    if nao: saida(segue="nao", episodio=ep or ""); escrever(f"### Linha nao iniciou\n{nao}"); return 0 if auto else 1
    es = etapas(ep, root); erros = [f"{n}: {d}" for n, s, d, _, _ in es if n[0] in "12345" and s == FALTA]
    if not erros and not nome(ep, root).startswith("HIST"): erros = G.pre(ep, root)   # portao completo (roteiro, teologia com texto biblico, voz, postagem)
    saida(segue="nao" if erros else "sim", episodio=ep)
    escrever("### Preparo\n```\n" + painel(ep, root) + "\n```" + ("\n**Parou aqui:**\n" + "\n".join(f"- {e}" for e in erros) if erros else ""))
    return 1 if erros and not auto else 0


def registrar(env=os.environ, root=R, agora=None):
    """Memoria da linha: grava onde parou e por que. Qualquer IA retoma daqui."""
    ep = env["EPISODIO"]; res = {k: env.get(k, "") for k in ("PREVIA", "MONTAGEM", "CONFERENCIA")}; av = int(env.get("AVISOS") or 0); mot = []
    if res["PREVIA"] != "success": est = "PAROU_NA_PREVIA"; mot.append("a previa falhou: ler o log")
    elif res["MONTAGEM"] == "skipped": est = "PAROU_NOS_AVISOS"; mot.append(f"{av} aviso(s) na previa: corrigir o plano e rodar de novo")
    elif res["MONTAGEM"] != "success": est = "PAROU_NA_MONTAGEM"; mot.append("a montagem, a capa ou o audio reprovou: ler o log")
    elif res["CONFERENCIA"] != "success": est = "PAROU_NA_CONFERENCIA"; mot.append("o video reprovou na conferencia tecnica")
    else: est = "PRONTO_PARA_ASSISTIR"
    f = root / f"data/linha/{ep}.json"; f.parent.mkdir(parents=True, exist_ok=True)
    d = {"episodio": ep, "nome": nome(ep, root), "estado": est, "motivos": mot, "avisos_previa": av, "run_id": env["GITHUB_RUN_ID"], "impressao": impressao(ep, root),
         "quando": (agora or datetime.datetime.now(datetime.timezone.utc)).strftime("%Y-%m-%dT%H:%MZ"), "dono_aprovou": False, "drive": None}
    f.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf8")
    escrever(f"### {d['nome']}: {est}\n" + "\n".join(f"- {m}" for m in mot) + ("\n1. Baixe **arte-build** no fim desta pagina (3 dias) e assista.\n2. Gostou? Run workflow > etapa **guardar** > marque que voce aprovou.\n\nConferencia por maquina nao e aprovacao. Nada foi publicado." if est == "PRONTO_PARA_ASSISTIR" else "")); return 0


def guardar(env=os.environ, root=R):
    """So depois do ok do dono: libera o envio ao Drive do MESMO video que ele assistiu."""
    ep, nao = pedido(env, root); g = registro(ep, root) if ep else {}
    erro = nao or ("falta marcar que o dono assistiu e aprovou" if env.get("DONO_APROVOU") != "true" else None) or (None if g.get("estado") == "PRONTO_PARA_ASSISTIR" else "nao ha video pronto da linha para este episodio") or (None if g.get("impressao") == impressao(ep, root) else "texto, voz ou plano mudou depois do video assistido: rodar a linha de novo")
    if erro: escrever(f"### Nao guardou\n{erro}"); return 1
    g.update(dono_aprovou=True, drive="pedido"); (root / f"data/linha/{ep}.json").write_text(json.dumps(g, ensure_ascii=False, indent=1) + "\n", encoding="utf8")
    saida(run_id=g["run_id"], episodio=ep); escrever(f"### {g['nome']}: envio ao Drive pedido\nConferir a pasta ESTOQUE. Nada foi publicado."); return 0


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a: print(resumo())
    elif a[0] in ("preparo", "registrar", "guardar"): sys.exit(globals()[a[0]]())
    elif ep_valido(a[0]): print(pacote(a[0]) if "--pacote" in a else painel(a[0]))
    else: sys.exit(__doc__)
