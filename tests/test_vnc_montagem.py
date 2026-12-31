"""Montagens alternadas do FORA (dono, 26/12/2026): sorteio, travas e desenho real das seis."""
import copy, json, unittest
from motores import identidade as I, travas as T
from motores.campos import ignorados
from tests import test_motores_render as G   # pelo modulo, para nao repetir os testes dele aqui
from tools import vnc_montagem as V
R, TEM, ler = G.R, G.TEM, G.ler
M = list(V.regra()["montagens"]); P = lambda m: V.exemplo(ler(R / "prototipos/fora_30_plano_original_26dez.json"), m)   # plano fixo de exemplo: o do episodio muda quando ele e refeito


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

    def test_montagem_aposentada_nunca_mais_sai(self):   # dono, 30/12/2026: mosaico fora de vez
        for n in range(80, 380): self.assertNotEqual(V.escolher(f"E{n}", hist=[], motor="historias_pintura")["nome"], "mosaico")
        p = {"motor": "historias_pintura", "montagem": "mosaico"}; self.assertIn("aposentada", V.conferir({**p, "episode": "E99"}, [])[0])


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


class DoresSorteioERegras(unittest.TestCase):   # dono, 26/12/2026 19:18
    N = list(V.regra(motor="dores_luz")["montagens"]); B = ler(R / "contracts/arte_E61.json"); P = staticmethod(lambda m: V.exemplo(DoresSorteioERegras.B, m))
    def test_nunca_repete_as_tres_ultimas_e_usa_todas(self):
        h = []
        for n in range(67, 167): m = V.escolher(f"E{n}", hist=h, motor="dores_luz")["nome"]; self.assertNotIn(m, [x for _, x in h[:3]]); h.insert(0, (f"E{n}", m))
        self.assertEqual(set(self.N), {x for _, x in h}); self.assertGreaterEqual(min(sum(x == m for _, x in h) for m in self.N), 10)
    def test_quadros_nao_se_misturam(self):
        self.assertTrue(V.conferir({"episode": "E99", "motor": "dores_luz", "montagem": "mesa"}, [])); self.assertTrue(V.conferir({"episode": "E99", "motor": "fora_mesa", "montagem": "vitral"}, []))
        self.assertTrue(V.conferir({"episode": "E99", "motor": "dores_luz"}, [])); self.assertEqual(V.conferir({"episode": "E61", "motor": "dores_luz"}, []), []); self.assertTrue(V.conferir({"episode": "E99", "motor": "dores_luz", "montagem": "cenas"}, [{"episode": "E61"}]))
        self.assertEqual({m for _, m in V.historico("", motor="dores_luz")} - set(self.N), set()); self.assertEqual({m for _, m in V.historico("")} - set(M), set())
    def test_as_seis_passam_na_trava_e_na_abertura(self):
        for m in self.N: p = self.P(m); self.assertEqual((T.validar(p), ignorados(p), I.abertura(p)), ([], [], []), m)
    def test_cada_uma_tem_de_mostrar_a_ideia_dela(self):
        def erro(m, f, t): p = copy.deepcopy(self.P(m)); f(p["cenas"], p); self.assertTrue(any(t in e for e in T.validar(p)), (m, t, T.validar(p)))
        erro("caminhada", lambda c, p: [x.pop("rumo", None) for x in c.values()], "mesmo lado"); erro("cenas", lambda c, p: c["S05"].update(rumo="sobe"), "so existe na montagem caminhada")
        erro("pintura", lambda c, p: c["S02"].update(abre=1), "antes do versiculo"); erro("pintura", lambda c, p: c["S03"].pop("vai"), "tem de abrir")
        erro("porta", lambda c, p: c["S12"].pop("fora"), "volta para fora"); erro("porta", lambda c, p: c["S03"].update(fora=True), "lado de dentro")
        erro("vitral", lambda c, p: c["S12"].update(aberta=True), "ultima cena"); erro("costas", lambda c, p: c["S01"].update(sem_pessoa=True), "abre e fecha"); erro("costas", lambda c, p: p.pop("pessoa"), "precisa de obra")
    def test_pessoa_entra_nas_obras_baixadas(self):
        from agents.vnc_arte import obras_do_motor
        self.assertIn("E61-pessoa", obras_do_motor(self.P("costas"))); self.assertEqual(len(obras_do_motor(self.P("pintura"))), 1)


@unittest.skipUnless(TEM, "sem Chrome/playwright")
class DoresDesenho(G.Fumaca):
    def test_as_cinco_novas_no_episodio_inteiro_e_na_capa(self):
        from tools.vnc_motor_previa import tempos
        for m in DoresSorteioERegras.N[1:]:
            p = copy.deepcopy(DoresSorteioERegras.P(m))
            for c in p["cenas"].values():   # pintura sintetica: tira o enquadramento fino de cada obra
                if c["tipo"] in ("paisagem", "janela"): [c.pop(k, None) for k in ("caixa", "margem", "silhueta")]; c.update(ponto=[.5, .4], larg=3)
                if c["tipo"] == "porta": c.update(larg=2.6, ponto=[.5, .4], vao=[.4, .28, .6, .62])
            p["capa_motor"] = {**(p.get("capa_motor") or {}), "ajuste": {**((p.get("capa_motor") or {}).get("ajuste") or {}), "gama": 1.7}}   # tela cheia (31/12): imagem clara atras da letra se resolve no plano, a trava de contraste segue igual
            with self.subTest(m): self.rodar(p, tempos("E61")); self.capa(p, ler(R / "episodes/E61.json"))
    def test_camera_da_pintura_anda_e_o_escuro_abre(self):   # regressao de 26/12: o tempo da S01b vinha em palavra e a camera ficava parada
        import tempfile
        from pathlib import Path
        from motores.nucleo import render as N
        from tools.vnc_motor_previa import tempos
        tp = tempos("E61"); d = Path(tempfile.mkdtemp()); pg = N.Pagina(d, N.montar(DoresSorteioERegras.P("pintura"), lambda i: self.t / "o.jpg", d), tp)
        try: g = lambda t: pg.g.evaluate("t=>{quadro(t);return [document.getElementById('tela').style.transform,+document.getElementById('esc').style.opacity]}", t); a, b, c = g(.1), g(tp["cenas"][1]["ini"] - .2), g(tp["cenas"][2]["fim"] - .5); self.assertEqual(len({a[0], b[0], c[0]}), 3); self.assertGreater(a[1], .95); self.assertLess(c[1], .2)
        finally: pg.fim()
for n in [n for n in dir(G.Fumaca) if n.startswith("test_")]: setattr(DoresDesenho, n, None)


class HistoriasSorteioERegras(unittest.TestCase):   # dono, 26/12/2026 20:34
    MO = "historias_pintura"; N = list(V.regra(motor=MO)["montagens"]); B = ler(R / "prototipos/melhoria_estoque/originais/arte_E52.json"); P = staticmethod(lambda m: V.exemplo(HistoriasSorteioERegras.B, m))
    def test_nunca_repete_as_tres_ultimas_e_usa_todas(self):
        h = []
        for n in range(67, 167): m = V.escolher(f"E{n}", hist=h, motor=self.MO)["nome"]; self.assertNotIn(m, [x for _, x in h[:3]]); h.insert(0, (f"E{n}", m))
        cat = V.regra(motor=self.MO)["montagens"]; self.assertGreaterEqual(min(sum(x == m for _, x in h) for m in self.N if not cat[m].get("aposentada")), 10)
    def test_quadros_nao_se_misturam(self):
        self.assertTrue(V.conferir({"episode": "E99", "motor": self.MO, "montagem": "vitral"}, [])); self.assertTrue(V.conferir({"episode": "E99", "motor": "dores_luz", "montagem": "retabulo"}, [])); self.assertTrue(V.conferir({"episode": "E99", "motor": self.MO}, []))
        self.assertEqual(V.motor_de("E52"), self.MO); h = {m for _, m in V.historico("", motor=self.MO)}; self.assertIn("dentro", h); self.assertLessEqual(h, set(V.regra(V.R, self.MO)["montagens"]))
    def test_as_seis_passam_na_trava_e_na_abertura(self):
        for m in self.N: p = self.P(m); self.assertEqual((T.validar(p), ignorados(p), I.abertura(p)), ([], [], []), m)
    def test_cada_uma_tem_de_mostrar_a_ideia_dela(self):
        def erro(m, f, t): p = copy.deepcopy(self.P(m)); f(p["cenas"]); self.assertTrue(any(t in e for e in T.validar(p)), (m, t, T.validar(p)))
        erro("dentro", lambda c: c["S05"].update(painel="esq"), "so existe na montagem retabulo"); erro("galeria", lambda c: c["S05"].update(saida="vela"), "so existe na montagem original")
        erro("teatro", lambda c: [x.pop("cortina", None) for x in c.values()], "2 a 5 vezes"); erro("teatro", lambda c: c["S04"].update(cenario="roda"), "cenario desconhecido")
        erro("retabulo", lambda c: c["S12"].update(painel="esq"), "ultima cena e no centro"); erro("retabulo", lambda c: c["S02"].update(painel="centro"), "cedo demais"); erro("retabulo", lambda c: c["S04"].pop("painel"), "precisa de painel")
        erro("mergulho", lambda c: c["S04"].pop("olho"), "falta olho"); erro("mosaico", lambda c: c["S04"].update(fogo=True), "nao combina")
    def test_montagem_nova_nao_conta_como_repeticao_da_original(self): self.assertFalse(any("quase igual" in e for e in T.comparar({**self.P("galeria"), "episode": "E99"}, [self.B])))


@unittest.skipUnless(TEM, "sem Chrome/playwright")
class HistoriasDesenho(G.Fumaca):
    def simples(self, m):
        p = copy.deepcopy(HistoriasSorteioERegras.P(m))
        for i, c in enumerate(p["cenas"].values()): c.pop("caixa", None); c["pontos"] = ([[.5, .4, 1.0], [.5, .4, 1.15]], [[.5, .4, 1.2], [.5, .4, 1.0]], [[.3, .5, 1.3], [.7, .5, 1.3]])[i % 3]
        return p
    def test_as_cinco_novas_no_episodio_inteiro_e_na_capa(self):
        from tools.vnc_motor_previa import tempos
        for m in HistoriasSorteioERegras.N[1:]:
            with self.subTest(m): self.rodar(self.simples(m), tempos("E52")); self.capa(self.simples(m), ler(R / "episodes/E52.json"))
    def test_profundidade_nao_tira_a_cor_de_pintura_escura(self):   # regressao de 30/12: o dourado do rei virava cinza
        import io, tempfile
        from pathlib import Path
        from unittest import mock
        import numpy as np
        from PIL import Image
        from motores.nucleo import render as N
        from tools.vnc_motor_previa import tempos
        tp = tempos("E52"); f = self.t / "escura.jpg"; x = np.zeros((1300, 1500, 3), "uint8"); x[:] = (52, 34, 14); x[300:900, 400:1100] = (84, 52, 18); Image.fromarray(x).save(f); d = Path(tempfile.mkdtemp())
        with mock.patch.multiple("motores.nucleo.arte", mascara=G._mascara, _isnet_na_regiao=lambda *a: None), mock.patch("motores.historias_pintura.preparo._rede", G._rede): pg = N.Pagina(d, N.montar(self.simples("profundidade"), lambda i: f, d), tp)
        try: c = tp["cenas"][3]; a = np.asarray(Image.open(io.BytesIO(pg.foto((c["ini"] + c["fim"]) / 2))).convert("RGB"), dtype=float)[500:900, 400:700]; self.assertGreater((a[..., 0] - a[..., 2]).mean() / a[..., 0].mean(), .4)
        finally: pg.fim()
    def test_profundidade_pinta_ate_o_fim_e_a_figura_sai_inteira(self):   # dono, 30/12 15:43: preto embaixo desperdica a tela; recorte com degrau reprovado
        import io, tempfile
        from pathlib import Path
        from unittest import mock
        import numpy as np
        from PIL import Image
        from motores.historias_pintura import preparo as PR
        from motores.nucleo import render as N
        from tools.vnc_motor_previa import tempos
        tp = tempos("E52"); f = self.t / "clara.jpg"; Image.fromarray(np.full((1300, 1500, 3), 190, "uint8")).save(f); d = Path(tempfile.mkdtemp())
        with mock.patch.multiple("motores.nucleo.arte", mascara=G._mascara, _isnet_na_regiao=lambda *a: None), mock.patch("motores.historias_pintura.preparo._rede", G._rede): pg = N.Pagina(d, N.montar(self.simples("profundidade"), lambda i: f, d), tp)
        try: c = tp["cenas"][3]; a = np.asarray(Image.open(io.BytesIO(pg.foto((c["ini"] + c["fim"]) / 2))).convert("L"), dtype=float); self.assertGreater(a[1420:1560].mean(), 45); self.assertLess(a[1420:1560].mean(), a[500:900].mean() * .8)
        finally: pg.fim()
        q = np.zeros((800, 600), np.float32); q[200:600, 200:400] = 1   # recorte quadrado: a borda da vez de sair tem de ser macia
        with mock.patch("motores.nucleo.arte.mascara", lambda im, *a, **k: q), mock.patch("motores.historias_pintura.preparo._rede", G._rede): v = PR.profundidade(np.full((800, 600, 3), 120, np.uint8))[..., 1].astype(float)
        self.assertLess(np.abs(np.diff(v, axis=1)).max(), 25)
    def test_galeria_parede_nao_vaza_na_legenda(self):   # regressao de 26/12: parede larga demais cobria o escuro da legenda nos ultimos quadros
        import io, tempfile
        from pathlib import Path
        from unittest import mock
        import numpy as np
        from PIL import Image
        from motores.nucleo import render as N
        from tools.vnc_motor_previa import tempos
        tp = tempos("E52"); d = Path(tempfile.mkdtemp())
        with mock.patch.multiple("motores.nucleo.arte", mascara=G._mascara, _isnet_na_regiao=lambda *a: None): pg = N.Pagina(d, N.montar(self.simples("galeria"), lambda i: self.t / "o.jpg", d), tp)
        try:
            for c in tp["cenas"][1:]: self.assertLess(np.asarray(Image.open(io.BytesIO(pg.foto(c["ini"] + .2))).convert("L"), dtype=float)[1650:1900].mean(), 30, c["id"])
        finally: pg.fim()
for n in [n for n in dir(G.Fumaca) if n.startswith("test_")]: setattr(HistoriasDesenho, n, None)
