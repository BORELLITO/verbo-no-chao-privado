import subprocess, tempfile, unittest
from pathlib import Path
from tools import vnc_conferir as C

class Abertura(unittest.TestCase):
    def _video(s, filtro):
        f = Path(tempfile.mkdtemp()) / "v.mp4"; subprocess.run([C._bin(), "-v", "error", "-y", *filtro, "-pix_fmt", "yuv420p", str(f)], check=True); return f
    def test_mede_parada_e_troca(s):
        p = C.abertura(s._video(["-f", "lavfi", "-i", "color=gray:s=270x480:d=4:r=30"])); s.assertLess(p[1], 1)
        t = C.abertura(s._video(["-f", "lavfi", "-i", "color=black:s=270x480:d=2:r=30", "-f", "lavfi", "-i", "color=white:s=270x480:d=2:r=30", "-filter_complex", "concat=n=2"])); s.assertGreater(t[1], 100)
    def test_so_avisa(s):
        m = {"tam": [1080, 1920], "codec": "h264", "pix": "yuv420p", "audio": "aac", "dur": 66, "preto": [], "parado": [], "abertura": [1, 4]}; er, av = C.avaliar(m, [(0, 1, ["a"])])
        s.assertEqual(er, []); s.assertEqual(len(av), 2); s.assertEqual(C.avaliar({**m, "abertura": [18, 55]}, [(0, 1, ["a"])])[1], [])
