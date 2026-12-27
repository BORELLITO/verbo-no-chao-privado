"""Agente de PRE-VOZ: um comando, tudo antes de gastar credito de voz; qualquer falha bloqueia (exit 1).
  python -m agents.vnc_prevoice <EP>                 gate completo (roteiro, legendas simuladas, teologia, revisao independente, musica, clipes)
  python -m agents.vnc_prevoice prompt <EP>          imprime o PROMPT FIXO do revisor independente (checklist obrigatorio)
  python -m agents.vnc_prevoice review-write <EP> --revisor T --veredito APROVADO|REPROVADO --ara-texto "..." --pontuacao sim|nao
                                --fonte URL [--fonte URL] --sensiveis S02,S05 [--nota T]
O review-write recusa gravar APROVADO se o ARA digitado difere do contrato, se a pontuacao nao foi conferida ou se faltam 2 frases sensiveis."""
import json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
RATE = 0.397          # s/palavra da voz real (medido)
SENS_PAL = ("promessa", "garant", "certeza", "sempre", "nunca", "culpa", "falhou", "falhar", "resultado", "decisao", "decisão", "deus", "oracao", "orar")


def _cfg(ep, root=ROOT):
    return json.loads((root / "episodes" / f"{ep}.json").read_text(encoding="utf8"))


def simular_legendas(cfg):
    """Mesma regra tipografica do build, com tempo simulado: devolve [(linhas, violacoes)]. O build aborta com >2 cues ruins."""
    from agents import e01_v2_caption_pipeline as P
    words, t = [], 0.3
    for i, s in enumerate(cfg["scenes"]):
        for w in s["text"].split():
            words.append({"word": w, "text": w, "start": round(t, 3), "end": round(t + 0.34, 3), "block": f"S{i+1:02d}", "scene": f"S{i+1:02d}"}); t += RATE
    cues = P.make_cues(words, round(t + 0.5, 2))
    return [(c["lines"], c["rule_violations"]) for c in cues if c.get("rule_violations")]


def sugerir_sensiveis(cfg, n=2):
    """As n cenas mais sensiveis (versiculo, palavras de promessa/culpa/resultado) para o revisor conferir literalmente."""
    from agents.vnc_script_review import norm
    ref = norm((cfg.get("anchor_verse") or {}).get("texto", ""))[:30]
    pont = []
    for i, s in enumerate(cfg["scenes"]):
        t = norm(s["text"]); sc = sum(1 for p in SENS_PAL if norm(p) in t) + (3 if ref and ref in t else 0)
        pont.append((sc, -i, f"S{i+1:02d}"))
    return [x[2] for x in sorted(pont, reverse=True)[:n]]


def music_check(ep, cfg, root=ROOT):
    from som import contrato as C
    if re.fullmatch(r"E\d+", ep) and (int(ep[1:]) >= C.DESDE or C.arq(ep, root).exists()): return C.validar(ep, cfg, root)   # do FORA 31 em diante: trilha composta para o video (dono, 27/12/2026 17:26)
    reg = json.loads((root / "contracts" / "vnc_clip_registry_v1.json").read_text(encoding="utf8"))
    mine = [m for m in reg.get("music_used", []) if m.get("episode") == ep]
    if not cfg.get("music_page"): return ["MUSICA: music_page ausente no episodio"]
    if not mine: return ["MUSICA: trilha nao registrada para o episodio (modo music da curadoria)"]
    ids = {str(m.get("mixkit_id") or m.get("id")) for m in mine}
    outros = [m for m in reg.get("music_used", []) if m.get("episode") != ep and str(m.get("mixkit_id") or m.get("id")) in ids]
    slug = lambda u: str(u or "").rstrip("/").split("/")[-1]
    troca = [] if not any(m.get("page") for m in mine) or slug(cfg["music_page"]) in {slug(m.get("page")) for m in mine} else ["MUSICA: a trilha do episodio nao e a registrada para ele: registrar de novo (modo music)"]
    return [f"MUSICA: trilha {sorted(ids)} ja usada em {o.get('episode')}" for o in outros] + troca + trilha_do_quadro(ep, cfg, root)


def trilha_do_quadro(ep, cfg, root=ROOT):
    """Dono, 25/12/2026: cada quadro tem o seu som. Do E50 em diante, e em todo episodio refeito com `music_inicio`, a trilha sai do sorteio (tools/vnc_trilha.py), medida no perfil do quadro."""
    if not re.fullmatch(r"E\d+", ep) or (int(ep[1:]) < 50 and cfg.get("music_inicio") is None) or not (root / "contracts/vnc_trilhas_v1.json").exists(): return []
    from agents import vnc_naming as N
    q = (N.entry(ep, root) or {}).get("quadro"); f = json.loads((root / "contracts/vnc_trilhas_v1.json").read_text(encoding="utf8"))["faixas"].get(cfg["music_page"].rstrip("/").split("/")[-1])
    if not f: return ["MUSICA: trilha fora do banco por quadro; usar python tools/vnc_trilha.py sortear " + ep]
    from tools.vnc_trilha import BURACO
    m = f.get("medida") or {}
    if int(ep[1:]) >= 73 and m.get("buraco_db", 0) < BURACO: return [f"MUSICA: a trilha some no meio ({m['buraco_db']} dB): sortear de novo"]   # vale tambem para faixa escolhida a mao; os ja aprovados ficam (27/12/2026)
    return [] if f["quadro"] == q and (f.get("medida") or {}).get("nota", 0) >= 70 else [f"MUSICA: trilha e do quadro {f['quadro']} (nota {(f.get('medida') or {}).get('nota')}), o episodio e {q}: sortear de novo"]


def capa_check(cfg, root=ROOT, ts=124, max_px=950):
    """Mesma regra da capa (vnc_cover): linha do titulo na fonte oficial nao passa de 950 px. Pega antes da voz, nao no CI."""
    try:
        from PIL import ImageFont, Image, ImageDraw
    except ImportError:
        return ["CAPA: Pillow ausente (pip install pillow)"]
    f = ImageFont.truetype(str(Path(root) / "assets/fonts/AtkinsonHyperlegibleNext-Bold.ttf"), ts)
    d = ImageDraw.Draw(Image.new("RGB", (8, 8)))
    if not cfg.get("cover"): return ["CAPA: 'cover' (top/bottom) nao definido no episodio"]
    plano = Path(root) / "contracts" / f"arte_{cfg.get('id')}.json"   # a mesa desenha cover_quadro (tiras que encolhem ate caber) e mede a capa na previa: title_lines nao aparece
    if plano.exists() and json.loads(plano.read_text(encoding="utf8")).get("motor") == "fora_mesa": return []
    return [f"CAPA: linha do titulo '{ln}' tem {int(d.textlength(ln, font=f))}px > {max_px}px (quebre em linhas curtas)"
            for ln in cfg.get("title_lines", []) if d.textlength(ln, font=f) > max_px]


def gate(ep, root=ROOT, review=None, verses=None):
    """Lista de falhas ('' = tudo fecha). Reusa o pre_voice do motor (roteiro, postagem, nomes, teologia, 12 clipes) e soma o que era manual."""
    from agents import vnc_pipeline_gate as G, vnc_script_review as R
    cfg, errs = _cfg(ep, root), []
    errs += G.pre_voice(ep, root, review=review, verses=verses)
    ok, why = R.revisao_independente(ep, cfg, root)
    if not ok: errs.append("REVISAO_INDEPENDENTE: " + why)
    bad = simular_legendas(cfg)
    if len(bad) > 2: errs.append(f"LEGENDAS: {len(bad)} cues com regra tipografica violada (build aborta com >2): " + " | ".join(" / ".join(b[0]) for b in bad[:4]))
    errs += music_check(ep, cfg, root)
    errs += capa_check(cfg, root)
    return errs, {"legendas_com_violacao": len(bad), "sha_roteiro": R.sha_roteiro(cfg)}


def prompt(ep, root=ROOT):
    from agents import vnc_script_review as R
    cfg = _cfg(ep, root); ref, ara = R._ara_contrato(cfg, root)
    cenas = "\n".join(f"S{i+1:02d}: {s['text']}" for i, s in enumerate(cfg["scenes"]))
    return f"""REVISOR INDEPENDENTE (voce NAO escreveu este roteiro). Episodio {ep} - {' '.join(cfg.get('title_lines') or [])}
CHECKLIST OBRIGATORIO (sem exceção; nao aprove sem cumprir TODOS):
1. Abra o texto da ARA de {ref} em FONTE ABERTA (ex.: bibliaonline.com.br/ara, bible.com, biblegateway). Se nao conseguir abrir, diga NAO CONFERIDO e REPROVE.
2. Copie o versiculo EXATAMENTE como na fonte, com a pontuacao. Contrato atual: "{ara}"
3. As 2 frases mais sensiveis (sugeridas: {', '.join(sugerir_sensiveis(cfg))}) devem ser conferidas contra o texto biblico e contra o contexto; marque-as.
4. Nao e promessa milagrosa; contexto biblico fiel; tom sobrio; nada que culpe quem sofre.
5. Se o roteiro mudar DEPOIS da sua aprovacao, ela cai (hash por cena): nova revisao, nunca 'so mudou a forma'.
ROTEIRO:
{cenas}
Responda: veredito (APROVADO/APROVADO_COM_AJUSTES/REPROVADO), ARA copiada, fontes (URLs), pontuacao conferida (sim/nao), frases sensiveis, ajustes."""


def review_write(ep, a, root=ROOT):
    from agents import vnc_script_review as R
    cfg = _cfg(ep, root)
    d = {"episode": ep, "protocolo": "v2", "roteiro_sha": R.sha_roteiro(cfg), "cenas_sha": R.cenas_sha(cfg), "veredito": a["veredito"],
         "revisor_independente": a["revisor"], "ara": {"ref": R._ara_contrato(cfg, root)[0], "texto": a["ara"], "pontuacao_conferida": a["pontuacao"] == "sim", "fontes": a["fontes"]},
         "frases_sensiveis": [{"cena": c, "texto": cfg["scenes"][int(c[1:]) - 1]["text"], "conferida": True} for c in a["sensiveis"]], "nota": a.get("nota", "")}
    er = R.protocolo_revisao(ep, cfg, d, root)
    if d["veredito"] == "APROVADO" and er: return er
    (root / "episodes" / f"{ep}_revisao_independente.json").write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf8")
    return []


def _args(argv):
    a = {"fontes": [], "nota": ""}; it = iter(argv)
    for k in it:
        v = next(it, "")
        if k == "--fonte": a["fontes"].append(v)
        elif k == "--sensiveis": a["sensiveis"] = [x for x in v.split(",") if x]
        else: a[k.lstrip("-").replace("-texto", "").replace("ara", "ara")] = v
    return a


if __name__ == "__main__":
    av = sys.argv[1:]
    if av and av[0] == "prompt": print(prompt(av[1])); sys.exit(0)
    if av and av[0] == "review-write":
        raw = _args(av[2:]); a = {"revisor": raw.get("revisor", ""), "veredito": raw.get("veredito", ""), "ara": raw.get("ara", ""), "pontuacao": raw.get("pontuacao", "nao"),
                                  "fontes": raw["fontes"], "sensiveis": raw.get("sensiveis", []), "nota": raw.get("nota", "")}
        er = review_write(av[1], a)
        for e in er: print("VNC_PREVOICE_REVIEW_RECUSADO", e)
        sys.exit(1 if er else 0)
    ep = av[0]; errs, info = gate(ep)
    for e in errs: print("VNC_PREVOICE_FALHA", e)
    print("VNC_PREVOICE", "BLOQUEADO" if errs else "OK", json.dumps(info))
    sys.exit(1 if errs else 0)
