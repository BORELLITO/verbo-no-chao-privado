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
    def test_sorteio_e_auditavel_e_respeita_o_quadro(s):
        ep = "E47"
        if not [f for f in T.livres("FORA").values() if (f.get("medida") or {}).get("nota", 0) >= 70]: s.skipTest("banco FORA esgotado")
        a = T.sortear(ep, nonce="x"); s.assertEqual(a["slug"], T.sortear(ep, nonce="x")["slug"]); s.assertEqual(a["quadro"], "FORA")
        s.assertGreaterEqual(len({T.sortear(ep, nonce=str(i))["slug"] for i in range(40)}), min(2, len(a["entre"])))
