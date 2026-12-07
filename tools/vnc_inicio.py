"""Inicio e fim de sessao em UM comando (economiza tokens; garante que estado, instrucoes e memoria nao fiquem velhos).
  python tools/vnc_inicio.py          painel: estado, gatilhos, pendencias, proximos numeros, musicas livres
  python tools/vnc_inicio.py --fim    confere o fechamento (exit 1 se algo ficou desatualizado)
REGRA: antes de qualquer coisa, ler memoria e instrucoes do projeto (ficam FORA do repo); depois rodar este painel.
No fim de toda producao: atualizar docs/01, memoria/instrucoes se houve regra nova, neutralizar, rodar --fim."""
import json, subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent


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


def fim():
    prob, e = [], eps()[-1]
    arm, linha = armados()
    if arm: prob.append("gatilhos armados: " + " ".join(linha))
    doc = (ROOT / "docs/01_ESTADO_ATUAL.md").read_text(encoding="utf8")
    if e["titulo"] not in doc: prob.append(f"docs/01 nao cita o ultimo episodio ({e['quadro']} {e['numero']} {e['titulo']})")
    if sh("git", "status", "--porcelain"): prob.append("ha mudancas nao commitadas")
    if sh("git", "log", "@{u}..", "--oneline"): prob.append("ha commits nao enviados (push)")
    for p in prob: print("FIM_PENDENTE", p)
    if not prob: print("FIM_OK docs/01, gatilhos e git em dia. Falta so (se houve regra nova do dono) atualizar memoria e instrucoes do projeto.")
    return 1 if prob else 0


def painel():
    print("== LEIA PRIMEIRO: memoria e instrucoes do projeto (fora do repo), depois este painel ==")
    print("ultimos commits:\n" + sh("git", "log", "--oneline", "-3"))
    arm, linha = armados(); print("gatilhos:", "ARMADOS " + " ".join(linha) if arm else "todos neutros")
    print("ultimo episodio:", eps()[-1])
    doc = (ROOT / "docs/01_ESTADO_ATUAL.md").read_text(encoding="utf8").splitlines()
    pend = [l.strip() for l in doc if "PENDÊNCIA" in l or "NÃO VERIFICADO" in l and l.startswith("- ")]
    print("pendencias em docs/01:", *(pend[:6] or ["nenhuma marcada"]), sep="\n  ")
    print("musicas livres (nao usadas):", ", ".join(f"{m['mixkit_id']} {m['titulo']} ({m['dur']})" for m in musicas_livres()[:8]))
    print("receita: docs/09_RECEITA_UM_EPISODIO.md | extrair video/folha/capa: python tools/vnc_extrair_log.py <run_id>")
    return 0


if __name__ == "__main__":
    sys.exit(fim() if "--fim" in sys.argv else painel())
