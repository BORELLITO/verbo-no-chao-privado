import json, shutil, tempfile, unittest
from pathlib import Path
from agents.vnc_drive import capa_liberada
R = Path(__file__).resolve().parents[1]


class SoCapa(unittest.TestCase):
    """Trocar a capa no Drive so com video aprovado e com o mesmo arquivo ja hospedado."""
    def setUp(self):
        self.r = Path(tempfile.mkdtemp()); self.addCleanup(shutil.rmtree, self.r)
        for f in ("publicacao/capas_arte/E57.jpg", "publicacao/midia_v1.json", "data/linha/E57.json"): (self.r / f).parent.mkdir(parents=True, exist_ok=True); shutil.copy(R / f, self.r / f)

    def test_aprovada_e_hospedada_passa(self): self.assertEqual(capa_liberada("E57", self.r)[1], [])

    def test_arquivo_diferente_do_hospedado_para(self):
        (self.r / "publicacao/capas_arte/E57.jpg").write_bytes(b"outra"); self.assertIn("hospedagem", capa_liberada("E57", self.r)[1][0])

    def test_sem_aprovacao_ou_sem_capa_para(self):
        g = self.r / "data/linha/E57.json"; g.write_text(json.dumps({"dono_aprovou": False}), encoding="utf8"); self.assertIn("aprovacao", capa_liberada("E57", self.r)[1][0]); self.assertTrue(capa_liberada("E58", self.r)[1])
