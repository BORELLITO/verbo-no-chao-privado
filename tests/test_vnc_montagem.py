"""Montagens alternadas do FORA (dono, 26/12/2026): sorteio, travas e desenho real das seis."""
import copy, json, unittest
from motores import identidade as I, travas as T
from motores.campos import ignorados
from tests import test_motores_render as G   # pelo modulo, para nao repetir os testes dele aqui
from tools import vnc_montagem as V
R, TEM, ler = G.R, G.TEM, G.ler
M = list(V.regra()["montagens"]); P = lambda m: V.exemplo(ler(R / "contracts/arte_E66.json"), m)


class Sorteio(unittest.TestCase):
    def test_nunca_repete_as_tres_ultimas_e_usa_todas(self):
        h = []
        for n in range(67, 167): m = V.escolher(f"E{n}", hist=h)["nome"]; self.assertNotIn(m, [x for _, x in h[:3]]); h.insert(0, (f"E{n}", m))
        c = [sum(x == m for _, x in h) for m in M]; self.assertGreaterEqual(min(c), 10, c)
    def test_repetivel(self): self.assertEqual(V.escolher("E67", hist=[]), V.escolher("E67", hist=[]))
    def test_do_67_em_diante_obrigatoria_e_a_sorteada(self):
        p = {**P("mural"), "episode": "E99"}; self.assertEqual(V.conferir(p, []), []); self.assertTrue(V.conferir({**p, "montagem": None}, [])); self.assertTrue(V.conferir({**p, "montagem": "xadrez"}, []))
        self.assertTrue(V.conferir(p, [{"episode": "E98"}, {"episode": "E97"}, {"episode": "E96", "montagem": "mural"}])); self.assertEqual(V.conferir(p, [{"episode": f"E{98 - i}"} for i in range(3)] + [{"episode": "E95", "montagem": "mural"}]), [])
        self.assertEqual(V.conferir({"episode": "E66"}, []), [])   # os aprovados antes da regra continuam valendo
    def test_plano_diferente_do_sorteio_nao_passa(self):
        import tempfile
        from pathlib import Path
        r = Path(tempfile.mkdtemp()); (r / "contracts").mkdir(); (r / "data/linha").mkdir(parents=True); (r / "contracts/vnc_montagens_v1.json").write_text((R / "contracts/vnc_montagens_v1.json").read_text(encoding="utf8"), encoding="utf8")
        (r / "data/linha/E99.json").write_text(json.dumps({"episodio": "E99", "estado": "EM_CRIACAO", "montagem": {"nome": "dossie"}}), encoding="utf8")
        self.assertTrue(V.conferir({"episode": "E99", "montagem": "mural"}, [], r)); self.assertEqual(V.conferir({"episode": "E99", "montagem": "dossie"}, [], r), []); self.assertEqual(V.historico("E100", r), [("E99", "dossie")])


class Regras(unittest.TestCase):
    def test_as_seis_passam_na_trava_e_na_abertura(self):
        for m in M: p = P(m); self.assertEqual((T.validar(p), ignorados(p), I.abertura(p)), ([], [], []), m)
    def test_peca_de_uma_montagem_nao_entra_na_outra(self):
        for m in M:
            for o in M:
                if {m, o} & {"quebracabeca", "pintura"} and m != o: self.assertTrue(T.validar({**P(m), "montagem": o}), f"{m} -> {o}")
    def test_cada_uma_tem_de_mostrar_a_ideia_dela(self):
        p = P("mural"); p["cenas"]["S12"]["camera"].pop("geral"); self.assertTrue(any("vista geral" in e for e in T.validar(p)))
        p = P("julgamento"); [v.pop("corte", None) for v in p["estacoes"].values()]; self.assertTrue(any("divididas" in e for e in T.validar(p)))
        p = P("pintura"); p["estacoes"][p["cenas"]["S12"]["estacao"]]["zoom"] = 2; self.assertTrue(any("obra inteira" in e for e in T.validar(p)))
        p = P("dossie"); p["estacoes"]["X"] = {}; self.assertTrue(any("sem uso" in e for e in T.validar(p)))


@unittest.skipUnless(TEM, "sem Chrome/playwright")
class Desenho(G.Fumaca):
    def test_as_cinco_novas_no_episodio_inteiro_e_na_capa(self):
        from tools.vnc_motor_previa import tempos
        for m in M[1:]:
            with self.subTest(m): self.rodar(P(m), tempos("E66")); self.capa(P(m), ler(R / "episodes/E66.json"))
    def test_abertura_do_quebracabeca_chega_em_pedacos(self):   # regressao de 26/12: a foto nascia ja montada
        import tempfile
        from pathlib import Path
        from unittest import mock
        from motores.nucleo import render as N
        from tools.vnc_motor_previa import tempos
        p = P("quebracabeca"); d = Path(tempfile.mkdtemp())
        with mock.patch.multiple("motores.nucleo.arte", mascara=G._mascara, _isnet_na_regiao=lambda *a: None): pg = N.Pagina(d, N.montar(p, lambda i: self.t / "o.jpg", d), tempos("E66"))
        try: g = lambda t: pg.g.evaluate("t=>{quadro(t);return [...document.querySelectorAll('.ped>div')].map(x=>Math.abs(new DOMMatrix(getComputedStyle(x).transform).e))}", t); self.assertGreater(min(g(.01)), 60); self.assertLess(max(g(1.2)), 1)
        finally: pg.fim()
for n in [n for n in dir(G.Fumaca) if n.startswith("test_")]: setattr(Desenho, n, None)   # so herda as ferramentas, nao repete os testes
