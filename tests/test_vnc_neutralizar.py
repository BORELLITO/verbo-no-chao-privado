from tools import vnc_neutralizar as N

def test_armados_sao_detectados_e_neutros_nao():
    assert N.armado("media", {"mode": "upload_capa", "episodes": ["E13"], "nonce": "x"})
    assert N.armado("orando", {"mode": "ig", "id": "O2", "liberado_pelo_dono": True, "nonce": "x"})
    assert N.armado("runflow", {"episode": "E20", "stages": ["gates", "build"], "nonce": "x"})
    assert N.armado("voice", {"episode": "E20", "mode": "generate", "nonce": "x"})
    assert not N.armado("media", {"mode": "check", "episodes": [], "nonce": "y"})
    assert not N.armado("runflow", {"episode": "E20", "stages": ["gates"], "nonce": "y"})
