"""Teste de fumaca REAL dos tres motores: abre o Chrome, desenha quadros de cada cena (inclusive no meio das transicoes) e as capas, com pinturas sinteticas.
Pega erro de JavaScript, imagem que nao cobre a tela, quadro apagado ou estourado, antes de gastar 10 min de montagem. Nao baixa nada."""
import copy, io, json, os, shutil, tempfile, unittest
from pathlib import Path
from unittest import mock
R = Path(__file__).resolve().parents[1]; M = R / "motores"; ler = lambda p: json.loads(Path(p).read_text(encoding="utf8"))
try: import playwright.sync_api; TEM = bool(shutil.which("google-chrome") or shutil.which("chromium"))  # noqa: E702
except ImportError: TEM = False


def test_ci_tem_navegador():
    assert TEM or not os.environ.get("CI"), "no CI o Chrome e o playwright sao obrigatorios: sem eles os motores ficam sem teste"


def _mascara(im, *a, **k):
    import cv2, numpy as np
    h, w = im.shape[:2]; o = np.zeros((h, w), np.uint8); cv2.ellipse(o, (w // 2, h // 2), (w // 5, h // 3), 0, 0, 360, 1, -1); return o.astype("float32")


@unittest.skipUnless(TEM, "sem Chrome/playwright")
class Fumaca(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        import numpy as np
        from PIL import Image
        cls.t = Path(tempfile.mkdtemp()); y, x = np.mgrid[0:1300, 0:1500]
        im = np.dstack([90 + 60 * np.sin(x / 170), 80 + 50 * np.cos(y / 130), 60 + 50 * np.sin((x + y) / 210)]).clip(0, 255).astype("uint8"); Image.fromarray(im).save(cls.t / "o.jpg")

    def rodar(self, plano, tempos):
        import numpy as np
        from PIL import Image
        from motores.nucleo import render as N
        d = Path(tempfile.mkdtemp())
        with mock.patch("motores.nucleo.arte.mascara", _mascara):
            p = N.montar(copy.deepcopy(plano), lambda i: self.t / "o.jpg", d); pg = N.Pagina(d, p, tempos)
            try:
                self.assertTrue(pg.ev, "motor sem efeito sonoro nenhum")
                for c in tempos["cenas"]:
                    if c["id"] not in p["cenas"]: continue
                    for t in (c["ini"] + .02, (c["ini"] + c["fim"]) / 2, c["fim"] - .05):
                        a = np.asarray(Image.open(io.BytesIO(pg.foto(t))).convert("L"), dtype=float); meio = c["ini"] + .3 < t < c["fim"] - .3
                        if meio: self.assertGreater(a.std(), 6, f"quadro vazio em {t:.2f}s")   # no corte, o escuro e proposital
                        self.assertLess((a > 250).mean(), .5, f"quadro estourado em {t:.2f}s")
            finally: pg.fim()

    def capa(self, plano, cfg):
        from motores.nucleo import render as N
        with mock.patch("motores.nucleo.arte.mascara", _mascara): im, e = N.capa(plano, cfg, lambda i: self.t / "o.jpg")
        self.assertEqual((im.size, e), ((1080, 1920), []))

    def test_fora(self): self.rodar(ler(R / "contracts/arte_E37.json"), ler(R / "contracts/tempos_E37.json")); self.capa(ler(R / "contracts/arte_E37.json"), ler(R / "episodes/E37.json"))

    def test_dores_todas_as_entradas(self):
        p, t = ler(M / "dores_luz/exemplo.json"), ler(M / "dores_luz/exemplo_tempos.json")
        for c in p["cenas"].values():
            if "ponto" in c: c.update(ponto=[.5, .4], larg=3)
        for e in ("fusao", "escuro", "clarao"):
            for s in list(p["cenas"])[1:]: p["cenas"][s]["entra"] = e
            self.rodar(p, t)
        self.capa(p, {"number": 1, "title_lines": ["Um", "título"], "reference": "Salmos 23:1"})

    def test_dores_borda_aparecendo_para(self):
        p = ler(M / "dores_luz/exemplo.json"); s = next(s for s, c in p["cenas"].items() if "ponto" in c); p["cenas"][s].update(ponto=[.02, .02], larg=1)
        with self.assertRaisesRegex(Exception, "nao cobre a tela"): self.rodar(p, ler(M / "dores_luz/exemplo_tempos.json"))

    def test_historias_todas_as_saidas(self):
        p, t = ler(M / "historias_pintura/exemplo.json"), ler(M / "historias_pintura/exemplo_tempos.json")
        for s in ("fusao", "atravessar", "vela"): p["cenas"]["S01"]["saida"] = s; self.rodar(p, t)
        self.capa(p, {"number": 5, "title_lines": ["Davi e", "Golias"], "reference": "1 Samuel 17"})
