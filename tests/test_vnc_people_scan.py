"""QA visual de pessoas (detector torchvision): regras de veredito e integracao, sem rede nem modelo."""
import unittest
from agents import vnc_vision as V


class PeopleVerdict(unittest.TestCase):
    def test_sem_pessoas(self):
        self.assertIsNone(V.people_verdict([[], [], [], [], []]))
        self.assertIsNone(V.people_verdict([[[0.4, 0.01]], [], [[0.5, 0.01]], [], []]))     # abaixo do limiar "provavel"

    def test_um_quadro_provavel_nao_veta(self):
        self.assertIsNone(V.people_verdict([[[0.7, 0.01]], [], [], [], []]))

    def test_dois_quadros_provaveis_vetam(self):
        self.assertIn("pessoas", V.people_verdict([[[0.7, 0.01]], [], [[0.65, 0.02]], [], []]))

    def test_deteccao_inequivoca_veta_sozinha(self):
        self.assertIn("pessoas", V.people_verdict([[[0.95, 0.05]], [], [], [], []]))

    def test_curate_checa_escolhidos(self):
        import inspect
        from agents import vnc_curate as C
        src = inspect.getsource(C)
        self.assertIn("people_check(", src); self.assertIn("VNC_PEOPLE_SCAN", src)
        from agents import vnc_gates as G
        self.assertTrue(callable(G.check_curate_config))


if __name__ == "__main__":
    unittest.main()
