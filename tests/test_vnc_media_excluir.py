"""Exclusao na hospedagem (dono, 31/12/2026 09:17): so com a frase dele, id por id, e nunca o que esta em uso."""
import pytest
import sys, types
from unittest import mock
from agents import vnc_media as M

sys.modules.setdefault("requests", types.SimpleNamespace(post=None, get=None))   # a maquina de testes nao tem o pacote; so o envio real precisa dele
OK = {"exclusao_liberada_pelo_dono": True, "frase_do_dono": "dono, 31/12/2026: exclui os antigos"}


@pytest.mark.parametrize("cfg", [{"excluir": ["vnc/fora20-0123456789"]}, {**OK, "excluir": []}, {**OK, "excluir": ["outra/coisa"]}, {**OK, "excluir": ["vnc/"]}, {**OK, "frase_do_dono": "ok", "excluir": ["vnc/fora20-0123456789"]}])
def test_recusa(cfg):
    with mock.patch("requests.post") as p, pytest.raises(M.MediaError): M.excluir_hospedagem(cfg, "c", "k", "s")
    p.assert_not_called()


def test_nunca_o_que_esta_em_uso():
    u = sorted(M.em_uso())[0]
    with mock.patch("requests.post") as p, pytest.raises(M.MediaError): M.excluir_hospedagem({**OK, "excluir": [u]}, "c", "k", "s")
    p.assert_not_called()


def test_exclui_video_e_capa_no_tipo_certo():
    with mock.patch("requests.post") as p:
        p.return_value.status_code = 200; p.return_value.json.return_value = {"result": "ok"}
        r = M.excluir_hospedagem({**OK, "excluir": ["vnc/fora20-0123456789", "vnc/fora20-capa-0123456789"]}, "c", "k", "s")
    assert set(r.values()) == {"ok"} and ["/video/" in c[0][0] for c in p.call_args_list] == [True, False]
