import pytest
from unittest import mock
from agents import vnc_drive_arrumar as A
V = "VERBO NO CHÃO/ESTOQUE/Q/EP/VERSÃO ANTIGA - NÃO POSTAR/a.mp4"


@pytest.mark.parametrize("p", ["VERBO NO CHÃO/ESTOQUE/Q/EP/a.mp4", "OUTRA/VERSÃO ANTIGA - NÃO POSTAR/a.mp4", "VERBO NO CHÃO/ESTOQUE/Q/EP/VERSÃO ANTIGA - NÃO POSTAR/", "VERBO NO CHÃO/VERSÃO ANTIGA - NÃO POSTAR/../a.mp4"])
def test_recusa_fora_da_subpasta(p):
    with mock.patch.object(A.D, "rc") as rc, pytest.raises(ValueError): A.excluir([V, p], {})
    rc.assert_not_called()


def test_lixeira():
    with mock.patch.object(A.D, "rc") as rc, mock.patch.object(A, "_tem", side_effect=[True, False]): r = A.excluir([V], {})
    assert r[0]["resultado"] == "na_lixeira" and "--drive-use-trash=true" in rc.call_args[0][0]


def test_sem_liberacao_nao_exclui():
    with mock.patch.object(A, "excluir") as e, mock.patch.object(A, "mover", return_value=[]): assert A.main({"liberado_pelo_dono": True, "excluir": [V]}, {}) == 1
    e.assert_not_called()
