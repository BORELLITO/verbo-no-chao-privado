import copy, json, shutil, tempfile, unittest
from pathlib import Path
from som import contrato as C, compositor as K, mesa as M
R = C.R


class Som(unittest.TestCase):
    def setUp(s):
        s.r = Path(tempfile.mkdtemp()); (s.r / "contracts").mkdir(); [shutil.copy(R / "contracts" / f, s.r / "contracts" / f) for f in ("vnc_efeitos_v1.json", "vnc_numeracao_v1.json", "som_E73.json")]; (s.r / "assets/trilha").mkdir(parents=True); shutil.copy(R / "assets/trilha/E73.ogg", s.r / "assets/trilha/E73.ogg"); n = json.loads((s.r / "contracts/vnc_numeracao_v1.json").read_text(encoding="utf8")); n["episodios"] = [e for e in n["episodios"] if int(e["id"][1:]) <= 73] + [{"id": f"E{i}", "quadro": q, "numero": 100 + i, "titulo": "T"} for i, q in ((90, "FORA"), (91, "FORA"), (92, "DORES"), (93, "HDB"), (94, "FORA"))]; (s.r / "contracts/vnc_numeracao_v1.json").write_text(json.dumps(n), encoding="utf8")
    def tearDown(s): shutil.rmtree(s.r)
    def novo(s, ep, **k): return C.criar(ep, s.r, ideia="A pergunta aperta, o texto responde e a resposta abre em paz.", porques=["porque escrito desta cena"] * 12, **k)
    def grava(s, c): C.arq(c["episodio"], s.r).write_text(json.dumps(c), encoding="utf8")
    def test_tres_quadros_validos_e_nada_repete(s):
        cs = [s.novo(e) for e in ("E90", "E91", "E92", "E93", "E94")]
        for c in cs: s.assertEqual(C.validar(c["episodio"], None, s.r), [], c["episodio"])
        f = [c for c in cs if c["quadro"] == "FORA"]; s.assertEqual(len({c["sorteio"]["conjunto"] for c in f}), 3); s.assertEqual(len({c["assinatura"] for c in cs}), 5); s.assertNotIn("cordas", {f[0]["sorteio"]["conjunto"], f[1]["sorteio"]["conjunto"]}); s.assertNotEqual(set(f[0]["efeitos"]["folha"]), set(f[1]["efeitos"]["folha"]))
    def test_cada_trava_pelo_motivo_certo(s):
        b = s.novo("E90"); v73 = C.ler(C.arq("E73", s.r))
        def caso(motivo, mut, assina=True):
            c = copy.deepcopy(b); mut(c); c["assinatura"] = K.assinatura(c) if assina else c["assinatura"]; s.grava(c); e = C.validar("E90", None, s.r); s.assertTrue([x for x in e if motivo in x], (motivo, e))
        caso("porque da musica", lambda c: c["cenas"]["S04"].update(porque="")); caso("falta a ideia", lambda c: c.update(ideia="")); caso("repetido nos 2 ultimos", lambda c: c["sorteio"].update(conjunto="cordas")); caso("mesmo tom", lambda c: c["sorteio"].update(tom="D")); caso("fora do estilo", lambda c: c["sorteio"].update(conjunto="harpa"))
        caso("melodia repetida", lambda c: c["sorteio"].update(motivo=v73["sorteio"]["motivo"], ritmo=v73["sorteio"]["ritmo"])); caso("mudou depois do sorteio", lambda c: c["sorteio"].update(tom="F#" if b["sorteio"]["tom"] != "F#" else "A"), False); caso("fora do banco", lambda c: c.update(extras=[{"id": 1, "em": "S01"}])); caso("tres cenas seguidas", lambda c: [c["cenas"][k].update(funcao="pulso") for k in ("S01", "S02", "S03")]); caso("mesmos efeitos de folha", lambda c: c["efeitos"].update(folha=v73["efeitos"]["folha"]))
        d = s.novo("E92"); d["cenas"]["S05"]["funcao"] = "aperto"; s.grava(d); s.assertTrue([x for x in C.validar("E92", None, s.r) if "fora do estilo do quadro" in x])
    def test_versiculo_sem_pulso(s):
        cfg = json.loads((R / "episodes/E73.json").read_text(encoding="utf8")); s.assertEqual(C.validar("E73", cfg), []); c = C.ler(C.arq("E73", s.r)); c["cenas"]["S03"]["funcao"] = "firme"; s.grava(c); s.assertTrue([x for x in C.validar("E73", cfg, s.r) if "versiculo" in x])
    def test_trilha_aprovada_nao_muda(s):
        (s.r / "assets/trilha/E73.ogg").write_bytes(b"x"); s.assertTrue([x for x in C.validar("E73", None, s.r) if "trilha aprovada" in x])
        with s.assertRaises(SystemExit): C.criar("E73", s.r)
    def test_prevoz_exige_som_do_31_em_diante_e_poupa_os_antigos(s):
        from agents import vnc_prevoice as P
        s.assertTrue([x for x in P.music_check("E94", {}, s.r) if "falta contracts/som_E94" in x]); s.assertEqual(P.music_check("E72", json.loads((R / "episodes/E72.json").read_text(encoding="utf8")), R), [])
    def test_impressao_muda_com_o_som(s):
        from tools import vnc_linha as L
        a = L.impressao("E73", s.r)["plano"]; c = C.ler(C.arq("E73", s.r)); c["ideia"] += "."; s.grava(c); s.assertNotEqual(a, L.impressao("E73", s.r)["plano"])
    def test_banco_completo_e_licenca(s):
        E = K.estilos(); usados = {v for q in C.PADRAO for k in E[q]["conjuntos"].values() for n, v in k.items() if n != "perc" and v} | {"timpano", "bumbo", "prato_cresc", "tambor_mao", "tamborim", "darbuka", "harpa", "piano"}
        for i in usados: s.assertTrue(list((K.BANCO / i).glob("*.ogg")), i)
        s.assertIn("CC0", (K.BANCO / "LICENCA.md").read_text(encoding="utf8")); s.assertEqual([f for f in R.glob("assets/**/*.mp3") if "voice" not in str(f) and "sfx" in f.name], []); s.assertFalse([k for k in E["DORES"]["conjuntos"].values() if k["perc"]])
    def test_compoe_igual_e_mistura_no_nivel(s):
        import numpy as np
        t = {"palavras": [{"t": "a", "ini": i + .1, "fim": i + .8, "cena": f"S{i // 2 + 1:02d}"} for i in range(24)], "cenas": [{"id": f"S{i + 1:02d}", "ini": 2.0 * i, "fim": 2.0 * i + 2} for i in range(12)], "voz": 24.0, "fim": 27.0}; c = s.novo("E92"); a, m, S = K.compor(c, t, (), 32); b = K.compor(c, t, (), 32)[0]
        s.assertTrue(np.array_equal(a, b)); s.assertEqual(a.shape, (32 * K.SR, 2)); s.assertLess(np.abs(a).max(), .75); s.assertGreater(K.rms(a[:2 * K.SR]), -45); s.assertEqual(len(S), 12)
        s.assertEqual(M.limites({"voz_menos_musica_db": 12, "musica_0_2s_db": -25, "musica_nas_pausas_db": -25, "efeitos_db": -39}), []); s.assertEqual(len(M.limites({"voz_menos_musica_db": 19, "musica_0_2s_db": -50, "musica_nas_pausas_db": -40, "efeitos_db": -20})), 4)
        x = np.sin(2 * np.pi * 997 * np.arange(K.SR * 3) / K.SR); s.assertAlmostEqual(M.lufs(x), -3.0, delta=.15)


if __name__ == "__main__": unittest.main()
