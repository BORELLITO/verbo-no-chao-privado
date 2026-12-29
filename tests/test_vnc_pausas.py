"""A voz unica longa perde so silencio: a fala continua identica, e nada e gravado quando nao cabe."""
import hashlib, json, shutil, tempfile, unittest
from pathlib import Path
import numpy as np
from tools import vnc_pausas as P


class T(unittest.TestCase):
    def test_tira_so_o_silencio(self):
        r = np.random.default_rng(1); fala = [(r.random(P.SR) - .5).astype("float32") for _ in range(3)]; z = np.zeros(P.SR, "float32")
        x = np.concatenate([fala[0], z, fala[1], z, fala[2]]); y = P.encurtar(x, [(1.0, 2.0), (3.0, 4.0)], .5)
        self.assertAlmostEqual(len(y) / P.SR, 4.0, delta=.03)
        self.assertTrue(np.array_equal(y[:P.SR], fala[0])); self.assertTrue(np.array_equal(y[-P.SR:], fala[2])); k = np.flatnonzero(y[P.SR:-P.SR])[0] + P.SR
        self.assertTrue(np.array_equal(y[k:k + P.SR], fala[1]))

    def test_pausa_curta_nao_muda(self):
        x = np.ones(P.SR * 3, "float32"); self.assertTrue(np.array_equal(P.encurtar(x, [(1.0, 1.4)], .5), x))

    @unittest.skipUnless(shutil.which("ffmpeg"), "sem ffmpeg")
    def test_nao_grava_quando_nao_cabe_nem_repete(self):
        with tempfile.TemporaryDirectory() as t:
            r = Path(t); (r / "assets/voice").mkdir(parents=True); (r / "episodes").mkdir(); a, j = r / "assets/voice/E99.mp3", r / "episodes/E99.json"
            shutil.copy(P.R / "assets/voice/E83.mp3", a); b = a.read_bytes(); j.write_text(json.dumps({"audio_sha256": hashlib.sha256(b).hexdigest()}), encoding="utf8")
            self.assertEqual((P.main("E99", 10, r), P.main("E99", 999, r)), (1, 0)); self.assertEqual(a.read_bytes(), b)
            j.write_text(json.dumps({"audio_nota": "pausas encurtadas"}), encoding="utf8"); self.assertEqual(P.main("E99", 10, r), 1); self.assertEqual(a.read_bytes(), b)
