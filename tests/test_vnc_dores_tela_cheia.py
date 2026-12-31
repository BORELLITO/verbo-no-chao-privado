"""Dono, 30/12/2026 21:26: em DORES, montagem Cena a cena, a pintura vai ate o fim da tela; as outras montagens so com teste e ok dele."""
from pathlib import Path
R = Path(__file__).resolve().parents[1]


def test_dores_pinta_ate_o_fim_so_na_cena_a_cena():
    js, css = ((R / "motores/dores_luz" / f).read_text(encoding="utf8") for f in ("motor.js", "motor.css"))
    assert "CHEIA=(p.montagem||'cenas')=='cenas'&&!p.capa_texto" in js, "a pintura ate o fim vale so na Cena a cena"
    assert "(1920-Y-" in js and ",1,1.5)" in js and "cresce(c,c.arqs.p,Y)" in js, "cresce em volta da luz ate a base passar de 1920, no maximo 1,5 vez"
    assert ".som.alto" in css
