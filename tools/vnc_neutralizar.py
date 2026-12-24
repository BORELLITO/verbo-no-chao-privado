"""Deixa TODOS os gatilhos run/*.json em modo neutro (nada publica, gasta, monta ou envia). Rodar ao concluir QUALQUER producao.
  python tools/vnc_neutralizar.py          aplica e imprime o que mudou
  python tools/vnc_neutralizar.py --check  so verifica (exit 1 se algum gatilho estiver armado)"""
import json, sys, time
from pathlib import Path
RUN = Path(__file__).resolve().parent.parent / "run"
NONCE = "neutro-" + time.strftime("%Y%m%d%H%M")


def neutro(nome, d):
    """Devolve o gatilho neutro do arquivo (ou o proprio d se ja neutro)."""
    if nome == "curate": return {"episode": d.get("episode", "E20"), "mode": "probe", "dry_run": True, "nonce": NONCE}
    if nome == "voice": return {"episode": d.get("episode", "E20"), "mode": "check", "nonce": NONCE}
    if nome == "runflow": return {**{k: v for k, v in d.items() if k != "liberado_pelo_dono"}, "stages": ["gates"], "nonce": NONCE}
    if nome == "orando": return {"mode": "check", "id": d.get("id", "O2"), "nonce": NONCE}
    if nome == "media": return {"mode": "check", "episodes": [], "nonce": NONCE}
    if nome in ("instagram", "facebook"): return {"mode": "probe", "nonce": NONCE}
    if nome == "drive": return {"mode": "listar", "nonce": NONCE}
    return d


def armado(nome, d):
    n = neutro(nome, d)
    return {k: v for k, v in n.items() if k != "nonce"} != {k: v for k, v in d.items() if k != "nonce"} or bool(d.get("liberado_pelo_dono"))


if __name__ == "__main__":
    check = "--check" in sys.argv; ruim = []
    for nome in ("curate", "voice", "runflow", "orando", "media", "instagram", "facebook", "drive"):
        p = RUN / f"{nome}.json"
        if not p.exists(): continue
        d = json.loads(p.read_text(encoding="utf8"))
        if armado(nome, d):
            ruim.append(nome)
            if not check: p.write_text(json.dumps(neutro(nome, d), ensure_ascii=False) + "\n", encoding="utf8")
    if check and (RUN / "arte.json").exists(): ruim.append("arte (montagem em andamento: o workflow apaga o gatilho no fim)")
    if check and (RUN / "linha.json").exists(): ruim.append("linha (em andamento: o workflow apaga o gatilho no fim)")
    print("ARMADOS:" if check else "NEUTRALIZADOS:", ruim or "nenhum")
    sys.exit(1 if (check and ruim) else 0)
