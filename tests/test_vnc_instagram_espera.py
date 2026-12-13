import unittest
from datetime import datetime, timezone, timedelta
from unittest.mock import patch
from agents import vnc_instagram as I

AGORA = datetime(2026, 11, 25, 14, 0, tzinfo=timezone.utc)


class Espera(unittest.TestCase):
    def test_sem_horario_publica_agora(self):
        self.assertEqual(I.espera_s({}, AGORA), 0)

    def test_espera_ate_antes_do_alvo(self):
        cfg = {"publicar_em": "2026-11-25T15:00:00Z"}
        self.assertEqual(I.espera_s(cfg, AGORA), 3600 - I.ANTECEDENCIA_S)

    def test_alvo_muito_proximo_ou_levemente_atrasado_publica_ja(self):
        self.assertEqual(I.espera_s({"publicar_em": "2026-11-25T14:01:00Z"}, AGORA), 0)
        self.assertEqual(I.espera_s({"publicar_em": "2026-11-25T13:55:00Z"}, AGORA), 0)

    def test_recusa_passado_distante_futuro_distante_e_formato_ruim(self):
        with self.assertRaises(I.IGError): I.espera_s({"publicar_em": "2026-11-25T12:00:00Z"}, AGORA)
        with self.assertRaises(I.IGError): I.espera_s({"publicar_em": "2026-11-26T14:00:00Z"}, AGORA)
        with self.assertRaises(I.IGError): I.espera_s({"publicar_em": "amanha"}, AGORA)
        with self.assertRaises(I.IGError): I.espera_s({"publicar_em": "2026-11-25T15:00:00"}, AGORA)

    def test_limite_maximo(self):
        ok = (AGORA + timedelta(seconds=I.MAX_ESPERA_S + I.ANTECEDENCIA_S)).isoformat()
        self.assertEqual(I.espera_s({"publicar_em": ok}, AGORA), I.MAX_ESPERA_S)

    def test_janela_se_mede_pelo_alvo_nao_pelo_preparo(self):
        cfg = {"publicar_em": "2026-11-25T14:00:00Z"}
        self.assertEqual(I.espera_s(cfg, AGORA + timedelta(seconds=600)), 0)
        with self.assertRaises(I.IGError):
            I.espera_s(cfg, AGORA + timedelta(seconds=601))

    def test_container_pronto_cedo_so_publica_no_horario(self):
        cfg = {"publicar_em": "2026-11-25T14:01:00Z"}
        tempo = [AGORA]
        chamadas = []

        def dormir(segundos):
            tempo[0] += timedelta(seconds=segundos)

        def chamada(method, path, *args):
            chamadas.append((method, path, tempo[0]))
            return {"id": "mid"} if method == "POST" else {"permalink": "https://example.test/reel"}

        with patch.object(I, "_call", side_effect=chamada):
            mid, _ = I.confirmar_container(cfg, "fake", "ig", "cid", sleep=dormir,
                                           agora=lambda: tempo[0])
        self.assertEqual(mid, "mid")
        self.assertEqual(chamadas, [("POST", "ig/media_publish", AGORA + timedelta(seconds=60)),
                                    ("GET", "mid", AGORA + timedelta(seconds=60))])

    def test_container_pronto_depois_da_janela_nao_publica(self):
        cfg = {"publicar_em": "2026-11-25T14:00:00Z"}
        with patch.object(I, "_call") as chamada:
            with self.assertRaisesRegex(I.IGError, "nada publicado"):
                I.confirmar_container(cfg, "fake", "ig", "cid",
                                       agora=lambda: AGORA + timedelta(seconds=601))
            chamada.assert_not_called()

    def test_falha_de_recibo_nao_dispara_segundo_post(self):
        with patch.object(I, "_call", side_effect=[{"id": "mid"}, I.IGError("falha de rede")]) as chamada:
            with self.assertRaisesRegex(I.IGError, "POST_ACEITO_RECIBO_PENDENTE media_id=mid"):
                I.confirmar_container({}, "fake", "ig", "cid")
            self.assertEqual([x.args[0] for x in chamada.call_args_list], ["POST", "GET"])

    def test_retorno_ambiguo_nao_dispara_segundo_post(self):
        with patch.object(I, "_call", side_effect=I.IGError("falha de rede")) as chamada:
            with self.assertRaisesRegex(I.IGError, "PUBLICACAO_NAO_CONFIRMADA container=cid"):
                I.confirmar_container({}, "fake", "ig", "cid")
            chamada.assert_called_once()

    def test_orando_respeita_o_mesmo_portao_com_relogio_simulado(self):
        from agents import vnc_orando as O
        cfg = {"id": "O2", "liberado_pelo_dono": True, "publicar_em": "2026-11-25T14:01:00Z"}
        tempo = [AGORA]

        def dormir(segundos):
            tempo[0] += timedelta(seconds=segundos)

        def meta(method, path, *args):
            if path == "ig/media":
                return {"id": "cid"}
            if path == "cid":
                return {"status_code": "FINISHED"}
            if path == "ig/media_publish":
                self.assertGreaterEqual(tempo[0], AGORA + timedelta(seconds=60))
                return {"id": "mid"}
            if method == "GET" and path == "mid":
                return {"permalink": "https://example.test/reel"}
            self.fail((method, path))

        publicar = I.confirmar_container
        sondar = I.esperar_container
        validar = I.validar_janela_publicacao

        def confirmar(cfg, token, ig_id, cid, **kwargs):
            return publicar(cfg, token, ig_id, cid, agora=lambda: tempo[0], **kwargs)

        def esperar(cfg, token, cid, **kwargs):
            return sondar(cfg, token, cid, agora=lambda: tempo[0], **kwargs)

        def checar(cfg, agora=None):
            return validar(cfg, agora if agora is not None else tempo[0])

        with patch.dict(O.os.environ, {"IG_TOKEN": "fake"}, clear=True), \
             patch.object(O, "pacote", return_value={}), \
             patch.object(O, "urls", return_value=("v", "c", "video", "capa")), \
             patch.object(O, "legenda", return_value="texto"), \
             patch.object(O.time, "sleep", side_effect=dormir), \
             patch.object(I, "espera_s", return_value=0), \
             patch.object(I, "achar_conta", return_value=("p", "pagina", "ig", "user")), \
             patch.object(I, "_call", side_effect=meta) as chamada, \
             patch.object(I, "confirmar_container", side_effect=confirmar), patch.object(I, "esperar_container", side_effect=esperar), patch.object(I, "validar_janela_publicacao", side_effect=checar):
            retorno = O.modo_ig(cfg)
        self.assertEqual(retorno["ig_media_id"], "mid")
        self.assertEqual([x.args[1] for x in chamada.call_args_list].count("ig/media_publish"), 1)

    def test_container_ja_publicado_nao_gera_segundo_post(self):
        with patch.object(I, "_call", return_value={"status_code": "PUBLISHED"}) as chamada:
            with self.assertRaisesRegex(I.IGError, "CONTAINER_JA_PUBLICADO"):
                I.esperar_container({}, "fake", "cid")
            self.assertEqual([x.args[0] for x in chamada.call_args_list], ["GET"])

    def test_sondagem_interrompe_se_rede_consumir_a_janela(self):
        cfg = {"publicar_em": "2026-11-25T14:00:00Z"}
        tempo = [AGORA + timedelta(seconds=599)]

        def dormir(segundos):
            tempo[0] += timedelta(seconds=segundos)

        with patch.object(I, "_call", return_value={"status_code": "IN_PROGRESS"}) as chamada:
            with self.assertRaisesRegex(I.IGError, "janela de publicacao encerrada"):
                I.esperar_container(cfg, "fake", "cid", sleep=dormir, agora=lambda: tempo[0])
            chamada.assert_called_once()

    def test_resposta_malformada_preserva_status_ambiguo(self):
        with patch.object(I, "_call", return_value=[]) as chamada:
            with self.assertRaisesRegex(I.IGError, "PUBLICACAO_NAO_CONFIRMADA"):
                I.confirmar_container({}, "fake", "ig", "cid")
            chamada.assert_called_once()

    def test_recibo_malformado_preserva_id_aceito(self):
        with patch.object(I, "_call", side_effect=[{"id": "mid"}, []]) as chamada:
            with self.assertRaisesRegex(I.IGError, "POST_ACEITO_RECIBO_PENDENTE media_id=mid"):
                I.confirmar_container({}, "fake", "ig", "cid")
            self.assertEqual([x.args[0] for x in chamada.call_args_list], ["POST", "GET"])


if __name__ == "__main__":
    unittest.main()
