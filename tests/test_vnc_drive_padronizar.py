import unittest
from agents import vnc_drive_padronizar as P


class Padronizar(unittest.TestCase):
    def test_novo_nome(self):
        self.assertEqual(P.novo_nome("DORES DA VIDA 11 - ATÉ QUANDO, SENHOR?"), "DORES 11 - ATÉ QUANDO, SENHOR?")
        self.assertEqual(P.novo_nome("FORA DO CONTEXTO 3 - NÃO JULGUEIS - CAPA.jpg"), "FORA 3 - NÃO JULGUEIS - CAPA.jpg")
        self.assertEqual(P.novo_nome("ORANDO COM O VERBO 2 - X.mp4"), "ORANDO 2 - X.mp4")
        self.assertEqual(P.novo_nome("DORES 11 - X"), "DORES 11 - X")  # idempotente
        self.assertEqual(P.novo_nome("QUADRO - DORES DA VIDA"), "QUADRO - DORES DA VIDA")

    def test_chave_ep(self):
        self.assertEqual(P.chave_ep("DORES DA VIDA 8 - X"), "DORES 8")
        self.assertEqual(P.chave_ep("DORES 10 - X"), "DORES 10")
        self.assertIsNone(P.chave_ep("QUADRO - FORA DO CONTEXTO"))

    def test_planejar_nomes(self):
        r = P.planejar_nomes("DORES DA VIDA 1 - A", ["DORES DA VIDA 1 - A.mp4", "outro.txt"])
        self.assertEqual(r, [("pasta", "DORES DA VIDA 1 - A", "DORES 1 - A"), ("arquivo", "DORES DA VIDA 1 - A.mp4", "DORES 1 - A.mp4")])
        self.assertEqual(P.planejar_nomes("DORES 1 - A", ["DORES 1 - A.mp4"]), [])

    def test_exige_liberacao(self):
        with self.assertRaises(P.PadErro): P.padronizar(object(), {}, [])


if __name__ == "__main__":
    unittest.main()
