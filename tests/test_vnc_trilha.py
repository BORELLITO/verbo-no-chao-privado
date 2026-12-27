import json, unittest
from tools import vnc_trilha as T

class Trilha(unittest.TestCase):
    def setUp(s): s.b = T.ler(T.R / T.BANCO)
    def test_faixa_pertence_a_um_quadro_e_usada_nao_volta(s):
        ids, sl = T.usadas()
        for q in s.b["perfis"]:
            for k, f in T.livres(q).items(): s.assertEqual(f["quadro"], q); s.assertNotIn(k, sl); s.assertNotIn(str((f.get("medida") or {}).get("id")), ids)
        m = [f["medida"]["id"] for f in s.b["faixas"].values() if f.get("medida")]; s.assertEqual(len(m), len(set(m)))
    def test_perfis_sao_diferentes(s):
        s.assertEqual(set(s.b["perfis"]), {"FORA", "DORES", "HDB"}); s.assertEqual(len({json.dumps(p["medida"]) for p in s.b["perfis"].values()}), 3)
    def test_nota_reprova_o_que_foge_do_tom(s):
        p = s.b["perfis"]["FORA"]["medida"]; bom = {"bpm": 95, "ataques_s": 2, "percussao": .1, "arco_db": 2, "voz": .3, "menor": True, "buraco_db": -5}
        s.assertEqual(T.nota(bom, p)[0], 100); s.assertLess(T.nota({**bom, "menor": False, "bpm": 170, "voz": .95}, p)[0], 70)
    def test_faixa_que_some_no_meio_nao_entra_no_sorteio(s):
        s.assertTrue(T.serve({"medida": {"nota": 85, "buraco_db": -13.9}})); s.assertFalse(T.serve({"medida": {"nota": 85, "buraco_db": -15.9}})); s.assertFalse(T.serve({}))
    def test_sorteio_e_auditavel_e_respeita_o_quadro(s):
        ep = "E47"
        if not [f for f in T.livres("FORA").values() if T.serve(f)]: s.skipTest("banco FORA esgotado")
        a = T.sortear(ep, nonce="x"); s.assertEqual(a["slug"], T.sortear(ep, nonce="x")["slug"]); s.assertEqual(a["quadro"], "FORA")
        s.assertGreaterEqual(len({T.sortear(ep, nonce=str(i))["slug"] for i in range(40)}), min(2, len(a["entre"])))


class Trava(unittest.TestCase):
    def _c(s, ep, slug, ini=None): from agents import vnc_prevoice as P; return P.trilha_do_quadro(ep, {"music_page": T.PAG % slug, **({} if ini is None else {"music_inicio": ini})})
    def test_antigo_intocado_passa_e_refeito_e_conferido(s):
        s.assertEqual(s._c("E48", "we-ll-be-okay"), [])                       # aprovado antes da regra: nao mexe
        s.assertTrue(s._c("E48", "we-ll-be-okay", 0)); s.assertTrue(s._c("E48", "epic-games", 26.0))   # refeito: fora do banco e quadro errado
        s.assertEqual(s._c("E48", "finding-myself", 2.0), [])
    def test_faixa_com_buraco_escolhida_a_mao_reprova_so_no_episodio_novo(s):
        from unittest import mock; from agents import vnc_naming as N
        with mock.patch.object(N, "entry", lambda ep, root=None: {"quadro": "FORA"}): s.assertIn("some no meio", s._c("E73", "cinematic-jazz", 32.39)[0]); s.assertEqual(s._c("E65", "cinematic-jazz", 32.39), [])
    def test_aprovado_do_dia_25_continua_valendo(s): s.assertEqual(s._c("E47", "fallen-asper", 94.97), [])


class Nome(unittest.TestCase):
    def test_nome_da_faixa_nao_constrange_o_canal(s):
        ruim = ("meditation", "yoga", "buddha", "zen", "horror", "vampire", "halloween", "sexy", "devil", "acid", "ganja", "kill")
        s.assertEqual([f["titulo"] for f in T.ler(T.R / T.BANCO)["faixas"].values() if any(r in f["titulo"].lower() for r in ruim)], [])
