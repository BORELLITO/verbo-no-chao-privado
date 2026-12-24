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
        with mock.patch.multiple("motores.nucleo.arte", mascara=_mascara, _isnet_na_regiao=lambda *a: None):
            p = N.montar(copy.deepcopy(plano), lambda i: self.t / "o.jpg", d); pg = N.Pagina(d, p, tempos)
            try:
                self.assertTrue(pg.ev, "motor sem efeito sonoro nenhum"); self.assertEqual(pg.limites(tempos), [])
                for c in tempos["cenas"]:
                    if c["id"] not in p["cenas"]: continue
                    for t in (c["ini"] + .02, (c["ini"] + c["fim"]) / 2, c["fim"] - .05):
                        a = np.asarray(Image.open(io.BytesIO(pg.foto(t))).convert("L"), dtype=float); meio = c["ini"] + .3 < t < c["fim"] - .3
                        if meio: self.assertGreater(a.std(), 6, f"quadro vazio em {t:.2f}s")   # no corte, o escuro e proposital
                        self.assertLess((a > 250).mean(), .5, f"quadro estourado em {t:.2f}s")
            finally: pg.fim()

    def capa(self, plano, cfg):
        from motores.nucleo import render as N
        with mock.patch.multiple("motores.nucleo.arte", mascara=_mascara, _isnet_na_regiao=lambda *a: None): im, e = N.capa(plano, cfg, lambda i: self.t / "o.jpg")
        self.assertEqual((im.size, e), ((1080, 1920), []))

    def test_fora(self):   # referencia: E32, o primeiro com a legenda oficial e as tiras fora dos icones (o E37 e anterior a regra)
        from tools.vnc_motor_previa import tempos
        self.rodar(ler(R / "contracts/arte_E32.json"), tempos("E32")); self.capa(ler(R / "contracts/arte_E32.json"), ler(R / "episodes/E32.json"))

    def test_fora_tira_sob_icones_reprova(self):
        from tools.vnc_motor_previa import tempos
        p = ler(R / "contracts/arte_E32.json"); next(e for e in p["cenas"]["S06"]["elementos"] if e["e"] == "tira")["x"] = 420
        with self.assertRaisesRegex(AssertionError, "icones da direita"): self.rodar(p, tempos("E32"))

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

    def test_dores_episodio_inteiro_com_profundidade(self): self.rodar(self.solto("E36"), ler(R / "contracts/tempos_E36.json"))

    def solto(self, ep):
        """Plano real com pintura sintetica: tira o enquadramento fino, que depende da proporcao de cada obra."""
        p = ler(R / f"contracts/arte_{ep}.json")
        for c in p["cenas"].values():
            if "ponto" in c: c.update(ponto=[.5, .4], larg=3, dx=max(-150, min(150, c.get("dx", 0)))); c.pop("caixa", None)
        return p

    def test_historias_episodio_inteiro(self):
        """12 cenas com todos os tipos, saidas e movimentos: o motor so tinha rodado com 2."""
        t = ler(R / "contracts/tempos_E36.json"); mo = ([[.5, .4, 1], [.5, .4, 1.15]], [[.5, .4, 1.2], [.5, .4, 1]], [[.3, .5, 1.3], [.7, .5, 1.3]]); fr = {"ancora": [.5, .3], "x0": 540, "y0": 620, "z0": 1, "z1": 1.1}; ce = {}
        for i in range(12):
            s = f"S{i + 1:02d}"; sa = ("fusao", "vela", "fusao", "atravessar")[i % 4] if i < 11 else "fusao"; tp = "revelar" if not i else ("passeio", "foco")[i % 2]
            c = {"tipo": tp, "obra": f"o{i}", "pontos": mo[i % 3], "saida": sa}
            if tp != "passeio" or sa == "atravessar": c["frente"] = dict(fr)
            if tp == "foco": c["foco"] = s + "+0.6"
            if not i: c["titulo"] = "DAVI"
            ce[s] = c
        p = {"episode": "TESTE", "motor": "historias_pintura", "quadro": "HISTÓRIAS DA BÍBLIA", "passagem": "Salmos 23", "passagem_em": "S03", "variacao": {k: k for k in ("objeto_simbolo", "abertura", "transicao", "virada")}, "cenas": ce, "obras": {f"o{i}": {"url": "x", "lic": "PD"} for i in range(12)}}
        from motores import travas as T
        self.assertEqual(T.validar(p), []); self.rodar(p, t)

    def test_capa_longa_demais_reprova(self):
        from motores.nucleo import render as N
        with mock.patch.multiple("motores.nucleo.arte", mascara=_mascara, _isnet_na_regiao=lambda *a: None): _, e = N.capa(ler(M / "dores_luz/exemplo.json"), {"number": 1, "title_lines": ["Um", "título", "que", "não", "cabe"], "reference": "Salmos 23:1"}, lambda i: self.t / "o.jpg")
        self.assertTrue(any("fora da area segura" in x for x in e), e)
