from agents.vnc_pipeline_gate import check_arte

CFG = {"scenes": [{"id": "S01"}, {"id": "S02"}]}
OBRA = {"url": "https://x", "lic": "CC0"}


def test_plano_completo_passa():
    assert check_arte({"obras": {"a": OBRA, "b": OBRA}, "cenas": {"S01": [{"obra": "a"}], "S02": [{"obra": "b"}]}}, CFG) == []


def test_obra_repetida_e_sem_licenca_reprovam():
    errs = check_arte({"obras": {"a": {"url": "https://x"}}, "cenas": {"S01": [{"obra": "a"}], "S02": [{"obra": "a"}]}}, CFG)
    assert any("repetidas" in e for e in errs) and any("licenca" in e for e in errs)
