"""Inicio e fim de sessao em UM comando (economiza tokens; garante que estado, instrucoes e memoria nao fiquem velhos).
  python tools/vnc_inicio.py          painel: estado, gatilhos, pendencias, proximos numeros, musicas livres
  python tools/vnc_inicio.py --fim    confere o fechamento (exit 1 se algo ficou desatualizado)
  python tools/vnc_inicio.py --tempo 2026-12-07T15:00   rodadas e minutos de CI desde um instante UTC (mede se a meta foi cumprida)
REGRA: antes de qualquer coisa, ler memoria e instrucoes do projeto (ficam FORA do repo); depois rodar este painel.
No fim de toda producao: atualizar docs/01, memoria/instrucoes se houve regra nova, neutralizar, rodar --fim."""
import json, subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(ROOT))


def sh(*a):
    return subprocess.run(a, cwd=ROOT, capture_output=True, text=True, errors="ignore").stdout.strip()


def _json(p):
    return json.loads((ROOT / p).read_text(encoding="utf8"))


def eps():
    return _json("contracts/vnc_numeracao_v1.json")["episodios"]


def musicas_livres():
    usadas = {str(m.get("mixkit_id") or m.get("id")) for m in _json("contracts/vnc_clip_registry_v1.json").get("music_used", [])}
    return [f for f in _json("contracts/vnc_music_candidates.json")["faixas"] if f["mixkit_id"] not in usadas]


def armados():
    r = subprocess.run([sys.executable, "tools/vnc_neutralizar.py", "--check"], cwd=ROOT, capture_output=True, text=True)
    return r.returncode != 0, (r.stdout + r.stderr).strip().splitlines()[-1:] 


def motores():
    """Motores em dia: selo do codigo e planos vigentes sem erro (quadro certo, sem repeticao, sem montagem engessada)."""
    sys.path.insert(0, str(ROOT))
    from motores import travas as T
    from motores import identidade as I
    r = list(T.conferir()) + I.pendencias()
    if (ROOT / I.DOC).read_text(encoding="utf8") != I.ficha(): r.append("docs/22 fora de dia: python -m motores.identidade gerar")
    for f in sorted((ROOT / "contracts").glob("arte_E*.json")):
        p = json.loads(f.read_text(encoding="utf8"))
        if p.get("motor"): r += [f"{f.name}: {x}" for x in T.completo(p)]
    return r


def suite():
    """(run, resultado) da ultima suite completa que terminou no main; None sem internet ou sem gh."""
    r = sh("gh", "api", "repos/{owner}/{repo}/actions/workflows/vnc-tests.yml/runs?branch=main&status=completed&per_page=15", "--jq", '[.workflow_runs[]|select(.conclusion!="cancelled")][0]|"\\(.id) \\(.conclusion)"')
    return tuple(r.split()[:2]) if r and len(r.split()) == 2 and r.split()[0].isdigit() else None


def json_quebrados(raiz=ROOT):
    """29/12/2026: um rebase deixou marcas de conflito em dois planos e o main ficou alguns minutos sem montar nada."""
    r = []
    for f in [x for d in ("contracts", "episodes", "data", "run", "publicacao") for x in (raiz / d).rglob("*.json")]:
        try: json.loads(f.read_text(encoding="utf8"))
        except ValueError: r.append(str(f.relative_to(raiz)))
    return r


def fim():
    prob, e = [], eps()[-1]
    arm, linha = armados()
    if arm: prob.append("gatilhos armados: " + " ".join(linha))
    doc = (ROOT / "docs/01_ESTADO_ATUAL.md").read_text(encoding="utf8")
    if e["titulo"] not in doc: prob.append(f"docs/01 nao cita o ultimo episodio ({e['quadro']} {e['numero']} {e['titulo']})")
    prob += motores() + [f"arquivo JSON quebrado (marca de conflito?): {x}" for x in json_quebrados()]
    if len(doc.encode()) >= 12000: prob.append("docs/01 passou de 12 KB: arquivar o que ja passou em docs/arquivo/ (a suite reprova)")
    if (v := suite()) and v[1] == "failure": print("FIM_AVISO a ultima suite completa no GitHub REPROVOU (run", v[0] + "): ler o motivo; se ja corrigiu, esperar a proxima ficar verde")
    if sh("git", "status", "--porcelain"): prob.append("ha mudancas nao commitadas")
    if sh("git", "log", "@{u}..", "--oneline"): prob.append("ha commits nao enviados (push)")
    for p in prob: print("FIM_PENDENTE", p)
    if not prob: print("FIM_OK docs/01, gatilhos e git em dia. Falta so (se houve regra nova do dono) atualizar memoria e instrucoes do projeto.")
    return 1 if prob else 0


def tempo(desde=None, n=40):
    """Mede o custo de CI de uma producao: rodadas e minutos por workflow (gh). Uso: --tempo [AAAA-MM-DDTHH:MM em UTC]. Meta: <= 2 curadorias, ~30 min no total."""
    from collections import defaultdict
    out = sh("gh", "run", "list", "--limit", str(n), "--json", "name,createdAt,updatedAt,conclusion")
    rodadas = json.loads(out or "[]"); ag = defaultdict(lambda: [0, 0.0, 0]); from datetime import datetime as D; sel = 0
    f = lambda s: D.fromisoformat(s.replace("Z", "+00:00"))
    for r in rodadas:
        if desde and r["createdAt"] < desde or r["name"].startswith("VNC Testes"): continue
        mn = (f(r["updatedAt"]) - f(r["createdAt"])).total_seconds() / 60; a = ag[r["name"]]; a[0] += 1; a[1] += mn; a[2] += r["conclusion"] == "failure"
        if r["name"].startswith("VNC Curadoria") and mn >= 4: sel += 1
    tot = 0
    for k, (c, m, fl) in sorted(ag.items()): print(f"{c:2d}x {m:5.1f} min ({fl} falhas)  {k}"); tot += m
    print(f"TOTAL CI ~{tot:.0f} min (meta ~30). Selecoes de curadoria (rodadas >= 4 min): {sel} (meta <= 2)")
    return 0


def painel():
    print("== LEIA PRIMEIRO: memoria e instrucoes do projeto (fora do repo), depois este painel ==")
    print("ultimos commits:\n" + sh("git", "log", "--oneline", "-3"))
    arm, linha = armados(); print("gatilhos:", "ARMADOS " + " ".join(linha) if arm else "todos neutros")
    print("ultimo episodio:", eps()[-1])
    from tools import vnc_linha as L; ab = [f.stem for f in (ROOT / "data/linha").glob("E*.json") if json.loads(f.read_text(encoding="utf8")).get("estado") == "EM_CRIACAO"]
    print("em criacao:", "; ".join(L.nome(e) for e in ab) if ab else "nenhum", "| entrada unica: python tools/vnc_producao.py status")
    doc = (ROOT / "docs/01_ESTADO_ATUAL.md").read_text(encoding="utf8").splitlines()
    i = next((n for n, l in enumerate(doc) if "Decisões abertas" in l), len(doc)); pend = [l.strip() for l in doc[i + 1:i + 9] if l[:1].isdigit()]
    print("decisoes abertas do dono (docs/01):", *(pend or ["nenhuma"]), sep="\n  ")
    from som import contrato as SC, compositor as SK
    print("SOM (trilha composta por video, nunca repetida):", " | ".join(f"{q} = {SK.estilos()[q]['nome']}, ultimos {[c['sorteio']['conjunto'] for c in SC.anteriores('', q)[-3:]] or 'nenhum'}" for q in SC.PADRAO), "| python tools/vnc_som.py criar <EP> | raciocinio: som/INSTRUCOES.md")
    m = motores(); print("motores por quadro: FORA=fora_mesa DORES=dores_luz HISTORIAS=historias_pintura |", "PROBLEMA: " + "; ".join(m) if m else "selos e planos em dia")
    print("ESTILO (nao desviar): FORA = Mesa de investigacao | DORES = Uma luz | HISTORIAS = Dentro da pintura. Ficha e pranchas: docs/22_IDENTIDADE_DOS_QUADROS.md")
    print("receita: docs/09_RECEITA_UM_EPISODIO.md | extrair video/folha/capa: python tools/vnc_extrair_log.py <run_id>")
    return 0


if __name__ == "__main__":
    if "--tempo" in sys.argv:
        i = sys.argv.index("--tempo"); sys.exit(tempo(sys.argv[i + 1] if len(sys.argv) > i + 1 else None))
    sys.exit(fim() if "--fim" in sys.argv else painel())
