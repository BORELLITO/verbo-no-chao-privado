"""Identidade dos quadros (dono, 25/12/2026): ninguem se perde nem muda o estilo sem o ok dele. Fonte: contracts/vnc_identidade_v1.json; ficha para ler: docs/22_IDENTIDADE_DOS_QUADROS.md.
  python -m motores.identidade ficha                                mostra os tres estilos
  python -m motores.identidade check                                exit 1 se algum motor difere do aprovado sem teste aberto
  python -m motores.identidade testar <FORA|DORES|HDB> <EP> "o que muda"      abre UM teste de estilo, so nesse episodio
  python -m motores.identidade aprovar <FORA|DORES|HDB> <EP> "frase do dono, com data e hora"   so depois do ok dele
  python -m motores.identidade encerrar                             fecha o teste sem aprovar (o codigo tem de voltar ao aprovado)"""
import json, re, sys
from pathlib import Path
from motores import travas as T
R = Path(__file__).resolve().parents[1]; ARQ, DOC = "contracts/vnc_identidade_v1.json", "docs/22_IDENTIDADE_DOS_QUADROS.md"
ler = lambda root=R: json.loads((root / ARQ).read_text(encoding="utf8"))


def diferentes(d=None):
    """Motores (e nucleo) cujo codigo nao e o que o dono aprovou."""
    d = d or ler(); r = {q["motor"]: q["sha256"] for q in d["quadros"].values()}; r["nucleo"] = d["nucleo"]["sha256"]
    return [m for m, s in r.items() if T.hash_de(m) != s]


def pendencias(d=None):
    d = d or ler(); t = d.get("em_teste") or {}
    return [f"{m}: estilo diferente do aprovado pelo dono e sem teste aberto" for m in diferentes(d) if m not in t.get("motores", [])]


def conferir_plano(p, cfg, d=None):
    """Antes de montar: motor aprovado (ou teste aberto SO neste episodio) e abertura no padrao do quadro (E50 em diante e refeitos)."""
    d = d or ler(); ep = p.get("episode") or cfg.get("id") or ""; q = next((k for k, v in d["quadros"].items() if v["motor"] == p.get("motor")), None); t = d.get("em_teste") or {}; e = []
    if not q: return ["motor fora da identidade oficial"]
    for m in diferentes(d):
        if m in (p["motor"], "nucleo") and not (t.get("episodio") == ep and m in t.get("motores", [])): e.append(f"estilo de {m} mudou e o dono nao aprovou: voltar o codigo, ou abrir teste neste episodio (python -m motores.identidade testar {q} {ep} \"o que muda\")")
    novo = bool(re.fullmatch(r"E\d+", ep)) and (int(ep[1:]) >= 50 or cfg.get("music_inicio") is not None)
    return e + (abertura(p) if novo else [])


def abertura(p):
    """Ritmo aprovado: movimento no quadro 0 e troca de imagem dentro da primeira fala. Nao olha a ideia, que muda sempre."""
    c = (p.get("cenas") or {}).get("S01") or {}; m = p.get("motor"); e = []
    if m == "fora_mesa":
        f = [x for x in c.get("elementos", []) if x["e"] in ("foto", "recorte")]; cam = c.get("camera") or {}; z = cam.get("zoom", [1, 1])
        troca = bool(cam.get("vai")) if p.get("montagem") == "pintura" else len({x["obra"] for x in f}) >= 2   # numa obra so, a troca e a viagem para outro detalhe
        if not troca: e.append("abertura: falta a segunda imagem dentro da primeira fala (troca perto de 2 s)")
        if not cam.get("foco") and not any(x.get("pedacos") for x in f) and abs(z[0] - z[1]) < .08: e.append("abertura: a camera comeca parada (usar foco de 1.1 para 1.0)")
        if not any(x["e"] == "tira" and re.fullmatch(r"S01-[\d.]+", str(x.get("em", ""))) for x in c.get("elementos", [])): e.append("abertura: o titulo tem de estar pronto no quadro 0 (tira com em \"S01-0.5\")")
    if m == "dores_luz":
        mt, b = p.get("montagem", "cenas"), p.get("cenas", {}).get("S01b") or {}
        if not b: e.append("abertura: falta S01b, a segunda imagem dentro da primeira fala")
        if mt not in ("porta", "pintura") and not c.get("aceso"): e.append("abertura: S01 nasce escura (usar aceso: true)")
        if mt == "porta" and b.get("entra", "fusao") != "fusao": e.append("abertura: na porta a S01b aparece quando a folha abre (tirar entra)")
        if mt == "pintura" and c.get("ponto") == b.get("ponto"): e.append("abertura: a S01b tem de ir para outro detalhe da obra")
        if any((p["cenas"].get(s) or {}).get("entra") == "escuro" for s in ("S02", "S03")): e.append("abertura: tela preta nos primeiros segundos (S02 ou S03 com entra escuro)")
    if m == "historias_pintura":
        b = p.get("cenas", {}).get("S01b")
        if not b: e.append("abertura: falta S01b, a segunda imagem dentro da primeira fala")
        elif b.get("obra") == c.get("obra"): e.append("abertura: S01b tem de ser outra pintura")
        if not c.get("aceso") or not c.get("titulo"): e.append("abertura: nome e figura prontos no quadro 0 (S01 com titulo e aceso: true)")
        mt = p.get("montagem", "dentro")
        if mt == "retabulo" and b and b.get("painel") == c.get("painel"): e.append("abertura: no retabulo a S01b fica em outro painel")
        if mt == "teatro" and b and b.get("cortina") is False: e.append("abertura: no teatro a cortina fecha e reabre na S01b")
        if mt == "dentro" and c.get("saida") != "atravessar": e.append("abertura: a camera atravessa a figura da S01 e cai na S01b (saida: atravessar)")
    return e


def ficha(d=None):
    d = d or ler(); L = ["# 22. Identidade dos quadros (ficha única)", "", "> Gerada de `contracts/vnc_identidade_v1.json` por `python -m motores.identidade`. Não editar à mão.", "", f"**Ordem do dono:** {d['ordem_do_dono']}", "", f"**Regra:** {d['regra']}", "",
         "**Antes de escrever qualquer plano:** abrir a prancha do quadro, ler esta ficha e as INSTRUCOES do motor. **Antes de entregar:** pôr os quadros do vídeo ao lado da prancha. Se parecer outro quadro, está errado.", ""]
    for q in d["quadros"].values():
        L += [f"## {q['nome']}: \"{q['estilo']}\"", f"![modelo]({q['prancha'].replace('docs/', '')})", "", f"- **Motor:** `{q['motor']}` v{q['versao']}. Aprovado: {q['aprovado']}. Episódio-modelo: `contracts/arte_{q['modelo']}.json`.", "- **Sempre igual:** " + "; ".join(q["fixo"]) + ".", "- **Muda a cada episódio:** " + "; ".join(q["varia"]) + ".", "- **Nunca:** " + "; ".join(q["nunca"]) + ".",
              "- **Abertura:** " + ("padrão aprovado, com trava (INSTRUCOES do motor)." if q["abertura"] == "aprovada" else "a nova ainda NÃO foi testada neste quadro; fazer um episódio e mostrar ao dono."), ""]
    L += ["## Igual nos três", "Legenda 76 px com base em y 1344, logo novo (selo gravado, 189 px) no topo e medalhão dourado no cartão final, público idoso (letra grande, rosto legível), sem pés, sem nudez, obra de domínio público usada uma vez, final padrão, som do quadro (FORA Investigação, DORES Colo, HISTÓRIAS Cinema bíblico; `som/INSTRUCOES.md`), trilha composta por vídeo e nunca repetida.", "", '## Tela cheia (dono, 30/12/2026 21:33 e 31/12/2026 05:28)', 'Faz parte da identidade dos três quadros: a pintura ocupa o vídeo inteiro, do topo ao pé, nas seis montagens de cada quadro (no FORA, a mesa é forrada com `estampa`). Modelos aprovados: DORES 20 a 23, FORA 17 a 19, HISTÓRIAS 5 a 7.', "", "## Se precisar mudar um estilo", "1. `python -m motores.identidade testar <QUADRO> <EP> \"o que muda\"` (um por vez). 2. Montar e mostrar o antes e agora. 3. Só com o ok do dono: `aprovar` com a frase dele. Sem ok: `encerrar` e voltar o código.", ""]
    t = d.get("em_teste"); L += [f"**Teste aberto agora:** {t['quadro']} em {t['episodio']}: {t['motivo']}" if t else "**Teste aberto agora:** nenhum.", ""]
    return "\n".join(L)


def salvar(d, root=R): (root / ARQ).write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf8"); (root / DOC).write_text(ficha(d), encoding="utf8")


def testar(q, ep, motivo):
    d = ler(); assert not d.get("em_teste"), f"ja existe teste aberto: {d['em_teste']}"; assert q in d["quadros"] and re.fullmatch(r"E\d+", ep) and len(motivo) > 8
    d["em_teste"] = {"quadro": q, "episodio": ep, "motivo": motivo, "motores": [d["quadros"][q]["motor"]]}; salvar(d); return d["em_teste"]


def aprovar(q, ep, frase):
    d = ler(); assert re.search(r"\d\d/\d\d/\d{4}.*\"", frase), "a frase do dono precisa da data e das palavras dele entre aspas"; m = d["quadros"][q]["motor"]; assert not [x for x in T.conferir() if x.startswith(m)], "selar o motor antes"
    d["quadros"][q].update(sha256=T.hash_de(m), versao=T.selos()[m]["versao"], aprovado=frase, modelo=ep); d["em_teste"] = None if (d.get("em_teste") or {}).get("quadro") == q else d.get("em_teste"); salvar(d); return d["quadros"][q]


def encerrar():
    d = ler(); d["em_teste"] = None; assert not pendencias(d), "o codigo ainda difere do aprovado: voltar antes de encerrar"; salvar(d)


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["check"]: x = pendencias(); print("\n".join(x) or "IDENTIDADE_OK " + ", ".join(f"{q['nome']}={q['estilo']} v{q['versao']}" for q in ler()["quadros"].values())); sys.exit(bool(x))
    elif a[:1] == ["ficha"]: print(ficha())
    elif a[:1] == ["gerar"]: salvar(ler())
    elif a[:1] == ["testar"] and len(a) == 4: print(testar(*a[1:]))
    elif a[:1] == ["aprovar"] and len(a) == 4: print(aprovar(*a[1:]))
    elif a[:1] == ["encerrar"]: encerrar()
    else: sys.exit(__doc__)
