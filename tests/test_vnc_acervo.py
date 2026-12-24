import unittest
from tools import vnc_acervo as A


def pg(t="File:David.jpg", lic="Public domain", w=2000, h=2000): return {"title": t, "imageinfo": [{"width": w, "height": h, "extmetadata": {"LicenseShortName": {"value": lic}}}]}


class Acervo(unittest.TestCase):
    def test_so_passa_obra_livre_grande_e_inedita(self):
        self.assertTrue(A.serve(pg(), set())[0]); self.assertTrue(A.serve(pg(lic="CC0"), set())[0])
        for x in (pg(lic="CC BY-SA 4.0"), pg(lic=""), pg(w=800), pg(t="File:Statue of David.jpg"), pg(t="File:David.svg")): self.assertFalse(A.serve(x, set())[0], x)
        self.assertEqual(A.serve(pg(t="File:The_Boy (1610).jpg"), {A.chave("The%20Boy_(1610).jpg")})[1], "ja usada")
    def test_le_as_obras_dos_planos_anteriores(self): self.assertIn(A.chave("Carl_Bloch_001.jpg"), A.usadas())
