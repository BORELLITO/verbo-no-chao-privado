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
    """Auditoria de 27/12/2026: a trava so via o nome do arquivo e os 6 ultimos planos; 9 obras voltaram."""
    def f(self, url, titulo="", autor=""):
        from tools.vnc_obras_repetidas import ficha
        return ficha({"url": "https://x/" + url, "titulo": titulo, "autor": autor})

    def test_acervo_inteiro_sem_repeticao_nova(self):
        from tools.vnc_obras_repetidas import repetidas
        self.assertEqual(repetidas(), [])

    def test_mesma_pintura_em_outro_arquivo_e_pega(self):
        from tools.vnc_obras_repetidas import mesma
        self.assertIn("museu", mesma(self.f("The_Widow_Rijksmuseum_SK-A-1802.jpg", "A viúva do pintor", "K. Bisschop"), self.f("De_schildersweduwe,_SK-A-1802.jpg", "Viúva e filha", "K. Bisschop")))
        self.assertTrue(mesma(self.f("a.jpg", "Idosa em oração", "Nicolaes Maes"), self.f("b.jpg", "Idosa em oração (1655)", "N. Maes")))
        self.assertTrue(mesma(self.f("The_Prodigal_Son_-_1958.jpg", "O filho", "Albrecht Dürer"), self.f("The_Prodigal_Son,_NGA.jpg", "Longe de casa", "Albrecht Dürer")))

    def test_outra_impressao_da_mesma_gravura_e_pega(self):
        from tools.vnc_obras_repetidas import mesma
        a, b = self.f("Opwekking,_RP-P-OB-46.032.jpg", "A ressurreição de Lázaro (gravura)", "Rijksmuseum"), self.f("Lazarus,_RP-P-1911-99.jpg", "A ressurreição de Lázaro (gravura)", "Rijksmuseum")
        self.assertIn("impressao", mesma(a, b))

    def test_obras_diferentes_passam(self):
        from tools.vnc_obras_repetidas import mesma
        self.assertIsNone(mesma(self.f("Woede,_RP-P-OB-41.555.jpg", "A cólera (gravura)", "Rijksmuseum"), self.f("Huilende_vrouw,_RP-P-1910-2100.jpg", "O choro (gravura)", "Rijksmuseum")))
        self.assertIsNone(mesma(self.f("a.jpg", "Idosa em oração", "Nicolaes Maes"), self.f("b.jpg", "Idosa em oração", "Matthias Stom")))

    def test_plano_novo_reprova_e_antigo_nao(self):
        import json
        from pathlib import Path
        from tools.vnc_obras_repetidas import conferir
        p = json.loads(Path("contracts/arte_E36.json").read_text(encoding="utf8")); self.assertEqual(conferir(p), [])
        self.assertTrue(conferir({**p, "episode": "E999"}))

    def test_repetida_aceita_so_as_9_antigas(self):
        import json
        from pathlib import Path
        d = json.loads(Path("contracts/vnc_obras_aceitas_v1.json").read_text(encoding="utf8"))["pares"]
        self.assertEqual(sum(x["repetida"] for x in d), 9); self.assertTrue(all(len(x["motivo"]) > 20 for x in d))
