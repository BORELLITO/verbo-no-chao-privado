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


class SegundaImagem(unittest.TestCase):
    def test_so_logo_depois_da_cena_mae_e_no_motor_dores(s):
        import copy, json
        from agents import vnc_pipeline_gate as G
        p = json.loads((C.Path(__file__).resolve().parents[1] / "contracts/arte_E48.json").read_text(encoding="utf8")); cfg = json.loads((C.Path(__file__).resolve().parents[1] / "episodes/E48.json").read_text(encoding="utf8"))
        def com(em, depois="S01"):
            q = copy.deepcopy(p); q["cenas"].pop("S01b", None); q["obras"]["E48-x"] = dict(q["obras"]["E48-estrada"]); b = {**q["cenas"]["S02"], "obra": "E48-x", "em": em, "entra": "piscar"}; o = {}
            for k, v in q["cenas"].items():
                o[k] = v
                if k == depois: o["S01b"] = b
            q["cenas"] = o; return [e for e in G.check_motor(q, cfg) if "segunda imagem" in e or "mesmas cenas" in e]
        s.assertEqual(com("S01:está-0.1"), []); s.assertTrue(com("S02:caminho")); s.assertTrue(com("S01:está", "S02"))


def test_historias_aceita_segunda_imagem_so_com_instante():
    import copy, json
    from pathlib import Path
    from agents import vnc_pipeline_gate as G
    R = Path(__file__).resolve().parents[1]; le = lambda f: json.loads((R / f).read_text(encoding="utf8"))
    p, c = le("prototipos/abertura_HISTORIAS9_teste.json"), le("prototipos/abertura_HISTORIAS9_episodio.json")
    assert not [e for e in G.check_motor(p, c) if "segunda imagem" in e or "mesmas cenas" in e]
    q = copy.deepcopy(p); q["cenas"]["S01b"].pop("em"); assert any("segunda imagem" in e for e in G.check_motor(q, c))
