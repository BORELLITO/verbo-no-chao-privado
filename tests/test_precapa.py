import sys, json
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import vnc_precapa as P


def _fake(cover, quadro=False):
    sel = {"clips": [{"id": i, "source": "mixkit"} for i in ("1", "2", "3")]}
    cache = {"metrics": {"1": {"m": {"brightness": 60, "sharp": 25, "motion": 3}}, "2": {"m": {"brightness": 140, "sharp": 22, "motion": 3}},
                         "3": {"m": {"brightness": 100, "sharp": 6, "motion": 3}}}}
    cfg = {"cover": cover}; cfg.update({"cover_style": "quadro"} if quadro else {})
    return Path("x"), cfg, sel, cache, set()


def test_reprova_fora_da_selecao_e_pouco_nitido(monkeypatch):
    monkeypatch.setattr(P, "_load", lambda ep: _fake({"top": ["9", 3], "bottom": ["3", 4]}))
    e, _ = P.conferir("E")
    assert any("nao esta na selecao" in x for x in e) and any("pouco nitido" in x for x in e)


def test_reprova_contraste_invertido(monkeypatch):
    monkeypatch.setattr(P, "_load", lambda ep: _fake({"top": ["2", 3], "bottom": ["1", 4]}))
    assert any("mais escuro" in x for x in P.conferir("E")[0])


def test_aprova_par_bom_e_fora_so_topo(monkeypatch):
    monkeypatch.setattr(P, "_load", lambda ep: _fake({"top": ["1", 3], "bottom": ["2", 4]}))
    assert P.conferir("E")[0] == []
    monkeypatch.setattr(P, "_load", lambda ep: _fake({"top": ["1", 3]}, quadro=True))
    assert P.conferir("E")[0] == []
