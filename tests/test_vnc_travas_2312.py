import io, json, re, unittest
from agents import vnc_arte as A, vnc_script_review as R


def _resp(lic):
    return lambda req, timeout=0: io.BytesIO(json.dumps({"query": {"pages": {"1": {"title": "File:X.jpg",
        "imageinfo": [{"extmetadata": {"LicenseShortName": {"value": lic}}}]}}}}).encode())


class Travas(unittest.TestCase):
    OBRA = [{"url": "https://commons.wikimedia.org/wiki/Special:FilePath/X.jpg?width=3000"}]

    def test_licenca_livre_passa_e_restrita_para(self):
        self.assertEqual(A.conferir_licencas(self.OBRA, opener=_resp("Public domain")), 1)
        for ruim in ("CC BY-SA 4.0", ""):
            with self.assertRaises(AssertionError): A.conferir_licencas(self.OBRA, opener=_resp(ruim))

    def test_sem_resposta_e_nao_verificado(self):
        def falha(req, timeout=0): raise OSError("fora")
        with self.assertRaises(AssertionError): A.conferir_licencas(self.OBRA, opener=falha, sleep=lambda s: None)

    def test_promessa_de_riqueza_continua_barrada(self):
        rx = [r for r, why in R.FORBIDDEN if why == "prosperidade/dinheiro"][0].replace("|dinheiro", "")
        for frase in ("deus vai te dar riqueza", "o caminho da prosperidade", "voce vai enriquecer"):
            self.assertRegex(frase, rx)

    def test_palavra_da_biblia_so_vale_dentro_da_citacao_inteira(self):
        v = "o profundidade da riqueza de deus!"
        self.assertNotIn("riqueza", R.fora_do_versiculo("romanos onze: " + v, v))
        self.assertIn("riqueza", R.fora_do_versiculo(v + " deus quer a sua riqueza", v))
        self.assertIn("riqueza", R.fora_do_versiculo("o profundidade da riqueza", v))
        self.assertEqual(R.fora_do_versiculo("riqueza!", ""), "riqueza!")


class ObraRepetida(unittest.TestCase):
    def test_janela_recente_sem_repeticao_nova(self):
        import importlib.util, pathlib
        R_ = pathlib.Path(__file__).resolve().parent.parent
        sp = importlib.util.spec_from_file_location("obr", R_ / "tools/vnc_obras_repetidas.py")
        m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
        self.assertEqual(m.repetidas(janela=2), {})
