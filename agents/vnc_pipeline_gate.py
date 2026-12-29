"""Agente-mestre de portoes do Runflow: confere CADA bloco e trava o fluxo se algo falhar (sem IA, sem gasto).
  pre  <EP>            roteiro -> voz -> postagem            (antes da montagem)
  post <EP> <report>   montagem -> legenda/alinhamento -> video -> musica (depois da montagem)
Regras de duracao/gancho (65-70 s) valem do E03 em diante; E01/E02 so avisam."""
import json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TAIL_S = 9.5
BAND = (62.0, 72.0)
PLAT_LIMITS = {"tiktok": 400, "youtube_titulo": 100, "youtube_descricao": 5000, "instagram": 2200}   # modelo E01 aprovado: TikTok ~340, titulo YouTube <=100
MAX_HASHTAGS = 5


def _cfg(ep, root=ROOT):
    return json.loads((root / "episodes" / f"{ep}.json").read_text(encoding="utf8"))


def strict(cfg):
    return (cfg.get("number") or 99) >= 3


def bloco_postagem(cfg):
    p = cfg.get("posting")
    if not p:
        return ["POSTAGEM: falta o bloco 'posting' em episodes/<EP>.json"] if strict(cfg) else []
    errs = []
    for k in ("hook", "resumo", "pergunta", "hashtags"):
        if not p.get(k):
            errs.append(f"POSTAGEM: falta '{k}'")
    if errs:
        return errs
    t = render_posting(cfg)
    for k, lim in PLAT_LIMITS.items():
        n = len(t[k])   # o convite fixo das outras redes (igual em todo video) fica fora da conta: o teto mede o texto do episodio
        if p.get("convite_redes") is True and k != "youtube_titulo": n -= len("\n\n" + convite_redes(k.split("_")[0]))
        if n > lim:
            errs.append(f"POSTAGEM: {k} com {n} > {lim} caracteres")
    if len(p["hashtags"]) > MAX_HASHTAGS:
        errs.append(f"POSTAGEM: {len(p['hashtags'])} hashtags > {MAX_HASHTAGS}")
    return errs


EMOJIS = ("👀", "📖", "🙏", "🕊️")   # decisao do dono (2026-11-23): 1 emoji por post, no fim do gancho; 👀 provocativo, 📖 contexto, 🙏 dor/esperanca, 🕊️ consolo
_PREFIXO_EP = None


def _rotulo_episodio(cfg):
    """'Fora do Contexto, episodio 3' a partir do registro de numeracao (fonte unica); '' se nao achar."""
    try:
        num = json.loads((ROOT / "contracts" / "vnc_numeracao_v1.json").read_text(encoding="utf8"))
        e = next(x for x in num["episodios"] if x["id"] == cfg.get("id"))
        return f"{num['quadros'][e['quadro']]['curto']}, episódio {e['numero']}"
    except Exception:
        return ""


def _emoji(p):
    e = p.get("emoji") or ""
    return f" {e}" if e else ""


# Convite para seguir as OUTRAS redes (pedido do dono em 2026-12-02). Vale so p/ episodios com posting.convite_redes=true (novos agendamentos);
# os ja agendados ficam como estao. Instagram/TikTok/YouTube = @verbonochao; Facebook = Pagina "VERBO NO CHÃO" (sem @ de usuario definido).
_CONTA = {"instagram": "Instagram (@verbonochao)", "tiktok": "TikTok (@verbonochao)", "youtube": "YouTube (@verbonochao)", "facebook": "Facebook (VERBO NO CHÃO)"}
_ORDEM = {"tiktok": ("instagram", "youtube", "facebook"), "youtube": ("tiktok", "instagram", "facebook"),
          "facebook": ("instagram", "tiktok", "youtube"), "instagram": ("tiktok", "youtube", "facebook")}


def convite_redes(rede):
    a, b, c = (_CONTA[x] for x in _ORDEM[rede])
    return f"Siga a gente também no {a}, no {b} e no {c}."


def render_posting(cfg):
    """Modelo de legendas aprovado pelo dono em 2026-11-23: TikTok/Instagram curtos (gancho+emoji, pergunta, hashtags);
    YouTube completo (titulo = GANCHO em maiusculas + emoji; nome do episodio so na descricao). Linhas em branco entre blocos, sem frases repetidas."""
    import re
    p, ref = cfg["posting"], cfg["reference"]
    gancho = p["hook"].upper() + _emoji(p)
    resumo = re.sub(r"^(?:Fora do Contexto|Dores da Vida), epis[óo]dio \d+:\s*", "", p["resumo"])
    pergunta = p["pergunta"] if "coment" in p["pergunta"].lower() else p["pergunta"] + " Conte nos comentários."
    tags = list(p["hashtags"])
    tags_tt = tags[:2] + tags[3:] if len(tags) == 5 else tags   # TikTok: sem a hashtag do livro biblico (3a), 4 no total
    rot = _rotulo_episodio(cfg)
    topo = f"{rot}.\n\n" if rot else ""
    # opcionais (so quando o bloco posting traz): ponte = 1 frase que liga o gancho ao versiculo; chamada = convite a enviar/ajuda
    ponte = f"{p['ponte'].strip()}\n\n" if p.get("ponte") else ""
    chamada = f"\n\n{p['chamada'].strip()}" if p.get("chamada") else ""
    # YouTube: se o resumo ja traz a chamada (ex.: linha do CVV), nao repete na descricao
    chamada_yt = "" if (p.get("chamada") and p["chamada"].strip() in resumo) else chamada
    cv = {r: (f"\n\n{convite_redes(r)}" if p.get("convite_redes") is True else "") for r in _ORDEM}
    out = {
        "tiktok": f"{gancho}\n\n{ponte}{pergunta}{chamada}{cv['tiktok']}\n\n{' '.join(tags_tt)}",
        "instagram": f"{gancho}\n\n{ponte}{pergunta}{chamada}{cv['instagram']}\n\n{' '.join(tags)}",
        "youtube_titulo": gancho,
        "youtube_descricao": f"{topo}{resumo}\n\n{ref}\n\n{pergunta}{chamada_yt}\n\nInscreva-se no canal para o próximo episódio.{cv['youtube']}\n\n{' '.join(tags)} #Shorts",
    }
    if p.get("convite_redes") is True:   # Facebook tem legenda propria (nao reaproveita a do Instagram, que convida o Facebook)
        out["facebook"] = f"{gancho}\n\n{ponte}{pergunta}{chamada}{cv['facebook']}\n\n{' '.join(tags)}"
    if p.get("credito"):   # som ou imagem com licenca que exige credito: igual nas 4 redes
        for k in [k for k in out if k != "youtube_titulo"]: out[k] += f"\n\n{p['credito'].strip()}"
    return out


def render_posting_file(ep, cfg):
    t = render_posting(cfg)
    from agents import vnc_naming as N
    return (f'VERBO NO CHÃO — {N.label(ep)} — {cfg["reference"]}\nLEGENDAS DE POSTAGEM POR PLATAFORMA (publicar é decisão do dono)\n\n'
            f'=== TIKTOK ({len(t["tiktok"])} caracteres) ===\n{t["tiktok"]}\n\n=== INSTAGRAM REELS ===\n{t["instagram"]}\n\n'
            f'=== YOUTUBE SHORTS ===\nTítulo ({len(t["youtube_titulo"])} caracteres):\n{t["youtube_titulo"]}\n\nDescrição:\n{t["youtube_descricao"]}\n')


def _naming(ep, root):
    """Numeracao oficial (quadro + numero do quadro + titulo) confere com o registro unico; trava antes de gastar voz ou montar."""
    from agents import vnc_naming as N
    if not N.REG.relative_to(N.ROOT).as_posix() or not (Path(root) / "contracts" / "vnc_numeracao_v1.json").exists():
        return [] if Path(root) != ROOT else ["NUMERACAO: contracts/vnc_numeracao_v1.json ausente"]   # raizes de teste sem registro nao travam; a raiz real exige
    return N.check_episode(ep, root)


def _teologia(ep, root, fn):
    """Parecer teologico do agente (dossie pesquisado, lacrado ao hash do roteiro). Obrigatorio em episodios estritos, ANTES de gastar voz e de montar."""
    from agents import vnc_theology_gate as TH
    if not TH.strict(ep): return []
    if fn is None:
        from agents import vnc_script_review as R
        fn = lambda v: (lambda r: R.fetch_verses(r) if r else None)(R.parse_ref(v))
    st, errs, _ = TH.check_theology(ep, root, verses=fn)
    return [] if st == "APROVADO_TEOLOGICO" else [f"TEOLOGIA({st}): {e}" for e in errs]


def check_arte(plan, cfg):
    """Plano de arte completo: mesmas 12 cenas, obras cadastradas com url e licenca livre, 1 obra = 1 vez."""
    errs, cenas = [], plan.get("cenas") or {}
    if sorted(cenas) != [s["id"] for s in cfg["scenes"]]: errs.append("plano sem as mesmas cenas do roteiro")
    usados = [p["obra"] for v in cenas.values() for p in v if p.get("obra")]
    rep = sorted({o for o in usados if usados.count(o) > 1})
    if rep: errs.append(f"obras repetidas: {rep}")
    for o in usados:
        m = (plan.get("obras") or {}).get(o) or {}
        if not m.get("url") or not m.get("lic"): errs.append(f"{o}: sem url/licenca")
    return errs


def check_motor(plan, cfg, root=ROOT):
    """Plano no formato dos motores por quadro (23/12/2026): travas completas do motor + as mesmas cenas do roteiro."""
    from motores import travas as T
    from motores.campos import ignorados
    errs = T.validar(plan) or ignorados(plan) + T.cadastro(plan, Path(root)) + T.comparar(plan, T.anteriores(plan, Path(root))) + T.obra_unica(plan, root)
    cs = list(plan.get("cenas") or {})
    for i, s in enumerate(cs):   # S01b: segunda imagem dentro da MESMA fala (motores DORES e HISTORIAS), logo depois da cena-mae e com o instante da troca
        if s.endswith("b") and (plan.get("motor") not in ("dores_luz", "historias_pintura") or not i or cs[i - 1] != s[:-1] or not str(plan["cenas"][s].get("em", "")).startswith(s[:-1] + ":")): errs = errs + [f"{s}: segunda imagem so nos motores DORES e HISTORIAS, logo depois de {s[:-1]} e com em \"{s[:-1]}:palavra\""]
    from motores import identidade as I
    if not errs: errs = I.conferir_plano(plan, cfg)   # estilo aprovado pelo dono e abertura do quadro
    if [s for s in cs if not s.endswith("b")] != [s["id"] for s in cfg["scenes"]]: errs = errs + ["plano sem as mesmas cenas do roteiro"]
    return errs


def quadro_com_motor(ep, root=ROOT):
    from motores import travas as T
    f = Path(root) / "contracts" / "vnc_numeracao_v1.json"
    if not f.exists(): return False
    n = json.loads(f.read_text(encoding="utf8")); x = next((x for x in n["episodios"] if x["id"] == ep), None)
    return bool(x) and n["quadros"][x["quadro"]]["curto"].upper() in T.MOTORES.values()


def voz_autorizada(ep, root=ROOT):
    """HISTORIAS DA BIBLIA: a voz e autorizada pelo dono numero a numero (contracts/vnc_voice_v1.json). DORES e FORA tem autorizacao permanente."""
    f, v = Path(root) / "contracts/vnc_numeracao_v1.json", Path(root) / "contracts/vnc_voice_v1.json"
    if not f.exists() or not v.exists(): return []
    x = next((x for x in json.loads(f.read_text(encoding="utf8"))["episodios"] if x["id"] == ep), None)
    if not x or x["quadro"] != "HDB" or x["numero"] in json.loads(v.read_text(encoding="utf8")).get("historias_autorizadas", []): return []
    return [f"VOZ: HISTORIAS {x['numero']} sem autorizacao do dono (pedir a ele e so entao incluir o numero em historias_autorizadas)"]


def pre_voice(ep, root=ROOT, review=None, verses=None):
    """Nada de gastar credito antes de provar que o resto da linha fecha: roteiro, postagem e 12 clipes ja selecionados/registrados."""
    from agents import vnc_gates as GT
    cfg, errs = _cfg(ep, root), []
    if review is None:
        from agents import vnc_script_review as R; review = R.review
    rep = review(ep)
    if rep["status"] == "REPROVADO": errs += [f"ROTEIRO: {i['code']} {i['msg']}" for i in rep["issues"]]
    errs += bloco_postagem(cfg)
    errs += _naming(ep, root)
    errs += voz_autorizada(ep, root)
    errs += _teologia(ep, root, verses)
    arte = root / "contracts" / f"arte_{ep}.json"
    if strict(cfg) and arte.exists():   # versao ARTE (gravuras/pinturas, 22/12): o plano de arte substitui a selecao de clipes
        plan = json.loads(arte.read_text(encoding="utf8"))
        errs += ["MOTOR: " + e for e in check_motor(plan, cfg, root)] if plan.get("motor") else ["ARTE: " + e for e in check_arte(plan, cfg)]
    elif strict(cfg):
        sp = root / (cfg.get("selection") or f"contracts/{ep.lower()}_scene_clip_selection.json")
        if not sp.exists() and quadro_com_motor(ep, root): errs.append(f"MOTOR: plano contracts/arte_{ep}.json ausente (escrever no motor do quadro ANTES da voz: assim a voz pronta ja dispara a montagem)")
        elif not sp.exists(): errs.append("CLIPES: selecao de 12 clipes ausente (rode a curadoria antes da voz)")
        else: errs += ["CLIPES: " + e for e in GT.check_selection(json.loads(sp.read_text(encoding="utf8")), ep, GT.load_registry(root / "contracts" / "vnc_clip_registry_v1.json"))]
    return errs


def pre(ep, root=ROOT, review=None, seconds=None, verses=None):
    import hashlib
    errs, cfg = [], _cfg(ep, root)
    errs += _naming(ep, root)
    errs += _teologia(ep, root, verses)
    # BLOCO 1 roteiro
    if review is None:
        from agents import vnc_script_review as R; review = R.review
    rep = review(ep)
    if rep["status"] == "REPROVADO":
        errs += [f"ROTEIRO: {i['code']} {i['msg']}" for i in rep["issues"]]
    # BLOCO 2 voz
    v = root / "assets" / "voice" / f"{ep}.mp3"
    if not v.exists():
        errs.append("VOZ: assets/voice/<EP>.mp3 ausente (rode run/voice.json mode=generate)")
    else:
        sha = hashlib.sha256(v.read_bytes()).hexdigest()
        if cfg.get("audio_sha256") != sha:
            errs.append("VOZ: sha256 do arquivo difere do episodes/<EP>.json")
        if strict(cfg):
            if seconds is None:
                from agents.vnc_voice import mp3_seconds as seconds
            total = seconds(v) + TAIL_S
            if not BAND[0] <= total <= BAND[1]:
                errs.append(f"VOZ: video final previsto {total:.1f}s fora de {BAND[0]:.0f}-{BAND[1]:.0f}s" + (f"; encurtar as pausas sem gerar outra voz: python tools/vnc_pausas.py {ep}" if total > BAND[1] else ""))
    # BLOCO 3 postagem
    errs += bloco_postagem(cfg)
    return errs


def _ending_errors(ep, report, cfg):
    """Final de cinema: E01/E02 = A (legado). E03+ = variante da rotacao do contrato, camadas com licenca conferida no build e QA de contraste aprovado."""
    from agents import vnc_endings as EN
    e = report.get("ending") or {}
    if e.get("forced") and strict(cfg): return ["FINAL: variante forcada (ensaio) nao vale em episodio novo"]
    if not strict(cfg):
        return [] if (e.get("variant", "A") == "A" or e.get("forced")) else [f"FINAL: episodio legado deve manter o final A (veio {e.get('variant')})"]
    errs, want = [], EN.choose(ep)
    if e.get("error"): return [f"FINAL: falha na montagem do final {want}: {e['error'][:120]}"]
    if e.get("variant") != want: errs.append(f"FINAL: variante {e.get('variant')} != {want} (rotacao do contrato)")
    if e.get("contract_sha256") != EN.contract_sha(): errs.append("FINAL: contrato de finais diferente do aprovado")
    need = set(str(i) for i in EN.layer_ids(want).values()); have = {str(x.get("id")) for x in e.get("layers", []) if "Free License" in str(x.get("license", ""))}
    if need != have: errs.append(f"FINAL: licenca das camadas de luz nao conferida {sorted(need - have)}")
    q = e.get("qa") or {}
    if not q or q.get("ultimo_quadro_max") is None or any(k.startswith("contraste_") and v < (4.5 if k == "contraste_cta1" else 3.0) for k, v in q.items() if isinstance(v, (int, float))):
        errs.append("FINAL: QA de contraste/preto ausente ou reprovado")
    return errs


def post(ep, report, root=ROOT):
    errs, cfg = [], _cfg(ep, root)
    if report.get("errors"): errs.append(f"MONTAGEM: cenas com erro {report['errors']}")
    if report.get("style_lock_errors"): errs.append(f"ESTILO: {report['style_lock_errors']}")
    f = report.get("final") or {}
    if (f.get("w"), f.get("h")) != (1080, 1920): errs.append(f"VIDEO: formato {f.get('w')}x{f.get('h')} != 1080x1920")
    if strict(cfg) and not BAND[0] <= f.get("seconds", 0) <= BAND[1]: errs.append(f"VIDEO: duracao {f.get('seconds')}s fora de {BAND[0]:.0f}-{BAND[1]:.0f}s")
    a = report.get("align") or {}; cc = a.get("cross_check") or {}
    if not cc: errs.append("LEGENDA: sem conferencia cruzada Whisper small x base")
    else:
        if cc.get("median_abs_start_diff", 9) > 0.08: errs.append(f"LEGENDA: divergencia mediana {cc['median_abs_start_diff']}s > 0.08")
        if cc.get("n_gt_300ms", 99) > 0.05 * max(cc.get("total", 1), 1): errs.append(f"LEGENDA: {cc['n_gt_300ms']} palavras com divergencia > 300ms")
    if a.get("interpolated", 0) > 0.05 * max(a.get("words", 1), 1): errs.append(f"LEGENDA: {a['interpolated']} palavras interpoladas demais")
    errs += _ending_errors(ep, report, cfg)
    m = report.get("music") or {}
    if f and m.get("seconds") and m["seconds"] < f.get("seconds", 0): errs.append("MUSICA: trilha mais curta que o video")
    return errs


def main(argv):
    cmd, ep = argv[0], argv[1]
    try:
        from agents import vnc_naming as N; print("VNC_EPISODIO", N.label(ep), f"(id interno {ep})")
    except KeyError as ex: print("VNC_EPISODIO", ep, "(sem registro de numeracao)")
    errs = pre(ep) if cmd == "pre" else pre_voice(ep) if cmd == "pre-voice" else post(ep, json.loads(Path(argv[2]).read_text(encoding="utf8")))
    for e in errs: print("VNC_PIPELINE_FAIL", e)
    if cmd == "post" and not errs and _cfg(ep).get("posting"):
        print("VNC_POSTING_BEGIN"); print(render_posting_file(ep, _cfg(ep))); print("VNC_POSTING_END")
    print("VNC_PIPELINE_OK" if not errs else f"VNC_PIPELINE_BLOCKED {len(errs)}")
    return 1 if errs else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
