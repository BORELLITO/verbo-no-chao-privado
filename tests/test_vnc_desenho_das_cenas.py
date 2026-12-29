"""Dono, 29/12/2026 19:16: a tira do FORA nao pode ser uma segunda legenda."""
import copy
import json
from pathlib import Path

from motores import travas

R = Path(__file__).resolve().parents[1]


def _plano(ep): return json.loads((R / f"contracts/arte_{ep}.json").read_text(encoding="utf8"))


def test_novos_seguem_o_desenho():
    for ep in ("E85", "E86", "E87"): assert travas.desenho_das_cenas(_plano(ep)) == [], ep


def test_duas_tiras_coladas_na_legenda_em_toda_cena_reprova():
    p = copy.deepcopy(_plano("E87"))
    for k, c in p["cenas"].items():
        if k in ("S01", "S03"): continue
        c["elementos"] = [x for x in c["elementos"] if x["e"] != "tira"] + [{"e": "tira", "id": f"{k}{y}", "texto": "A FILA", "y": y, "em": k} for y in (890, 1000)]
    e = " ".join(travas.desenho_das_cenas(p))
    assert "empilhadas" in e and "sem tira" in e


def test_repetir_a_fala_inteira_em_tira_reprova():
    p = copy.deepcopy(_plano("E87")); fala = {c["id"]: c["text"] for c in json.loads((R / "episodes/E87.json").read_text(encoding="utf8"))["scenes"]}
    for k, c in p["cenas"].items():
        if k not in ("S01", "S03", "S04", "S05"): c["elementos"].append({"e": "tira", "id": f"{k}z", "texto": fala[k].upper(), "y": 400, "em": k})
    assert any("palavras da fala" in x for x in travas.desenho_das_cenas(p))


def test_os_ja_aprovados_nao_mudam():
    for ep in ("E66", "E73", "E84"): assert travas.desenho_das_cenas(_plano(ep)) == []
