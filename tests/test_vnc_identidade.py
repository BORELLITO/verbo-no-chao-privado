import copy, json, unittest
from unittest import mock
from motores import identidade as I, travas as T
P = lambda e: (json.loads((I.R / f"contracts/arte_{e}.json").read_text(encoding="utf8")), json.loads((I.R / f"episodes/{e}.json").read_text(encoding="utf8")))

class Identidade(unittest.TestCase):
    def setUp(s):
        em = (I.ler().get("em_teste") or {}).get("motores", []); real = I.diferentes   # teste de estilo aberto espera o dono: nao pode pintar a suite de vermelho e esconder defeito de verdade
        q = mock.patch.object(I, "diferentes", lambda d=None: [m for m in real(d) if m not in em]); q.start(); s.addCleanup(q.stop)
    def test_tudo_em_dia(s):
        d = I.ler(); s.assertEqual(I.pendencias(), []); s.assertEqual((I.R / I.DOC).read_text(encoding="utf8"), I.ficha())
        for q in d["quadros"].values(): s.assertTrue((I.R / q["prancha"]).exists()); s.assertEqual(q["nome"], T.MOTORES[q["motor"]]); s.assertTrue(q["fixo"] and q["varia"] and q["nunca"])
    def test_modelos_aprovados_passam(s):
        for e in ("E47", "E48", "E49"): s.assertEqual(I.conferir_plano(*P(e)), [], e)
    def test_mudar_o_motor_sem_ok_do_dono_nao_monta_nem_selado(s):
        real = T.hash_de
        with mock.patch.object(T, "hash_de", lambda m: "x" if m == "dores_luz" else real(m)):
            s.assertTrue(I.pendencias()); s.assertTrue(I.conferir_plano(*P("E48"))); s.assertEqual(I.conferir_plano(*P("E47")), [])
            d = I.ler(); d["em_teste"] = {"quadro": "DORES", "episodio": "E48", "motivo": "teste", "motores": ["dores_luz"]}
            s.assertEqual(I.conferir_plano(*P("E48"), d), []); s.assertTrue(I.conferir_plano({**P("E48")[0], "episode": "E45"}, P("E45")[1], d))   # teste vale so no episodio dele
    def test_mudar_a_base_comum_trava_os_tres(s):
        real = T.hash_de
        with mock.patch.object(T, "hash_de", lambda m: "x" if m == "nucleo" else real(m)): s.assertTrue(all(I.conferir_plano(*P(e)) for e in ("E47", "E48", "E49")))
    def test_abertura_antiga_nao_passa_em_episodio_novo(s):
        for e in ("E44", "E45", "E46"):
            p, c = P(e); f = I.R / f"prototipos/melhoria_estoque/originais/arte_{e}.json"   # exemplo fixo: o plano vigente ja tem a abertura nova
            if f.exists(): p = json.loads(f.read_text(encoding="utf8"))
            s.assertEqual(I.conferir_plano(p, c), []); s.assertTrue(I.conferir_plano({**p, "episode": "E50"}, c), e)
    def test_aprovar_exige_a_frase_do_dono(s):
        with s.assertRaises(AssertionError): I.aprovar("FORA", "E47", "ficou bom")
