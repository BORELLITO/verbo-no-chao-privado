"""Auditoria de 29/12/2026: a escuta nao reprova video bom por causa do relogio do Whisper, e JSON quebrado nao fecha producao."""
from tools import vnc_inicio, vnc_ouvir

FALA = [{"scene": "S01", "text": t, "start": i * .5} for i, t in enumerate(("Deus", "cuida", "de", "voce", "hoje", "sempre"))]
LEG = [(0.0, 1.4, ["Deus cuida de"]), (1.5, 3.0, ["voce hoje sempre"])]


def test_so_o_tempo_pede_segunda_escuta():
    atrasada = [{**w, "start": w["start"] + .5} for w in FALA]; er, _ = vnc_ouvir.avaliar(atrasada, LEG)
    assert vnc_ouvir.so_tempo(er) and not vnc_ouvir.avaliar(FALA, LEG)[0]


def test_fala_omitida_nao_ganha_segunda_chance():
    muda = [{**w, "start": None if 1 <= i <= 5 else 0.0} for i, w in enumerate(FALA)]
    assert not vnc_ouvir.so_tempo(vnc_ouvir.avaliar(muda, LEG)[0])


def test_json_com_marca_de_conflito_e_apontado(tmp_path):
    (tmp_path / "contracts").mkdir(); (tmp_path / "contracts/a.json").write_text('{"x": 1}'); (tmp_path / "contracts/b.json").write_text('<<<<<<< HEAD\n{"x": 1}')
    assert vnc_inicio.json_quebrados(tmp_path) == ["contracts/b.json"] and vnc_inicio.json_quebrados() == []
