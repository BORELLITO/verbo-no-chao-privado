"""Velocidade sem mudar o resultado (dono, 28/12/2026 20:56): preparo reaproveitado identico, previa que nao se repete e busca que nao trava."""
import json, os, shutil, sys, tempfile, unittest
from pathlib import Path
from unittest import mock
R = Path(__file__).resolve().parents[1]; ler = lambda p: json.loads(Path(p).read_text(encoding="utf8"))


class Preparo(unittest.TestCase):
    def setUp(self):
        import numpy as np
        from PIL import Image
        from motores.nucleo import arte as A
        t = tempfile.TemporaryDirectory(); self.addCleanup(t.cleanup); self.t = Path(t.name); y, x = np.mgrid[0:1100, 0:850]; Image.fromarray(np.dstack([90 + 60 * np.sin(x / 90), 80 + 50 * np.cos(y / 70), 60 + 50 * np.sin((x + y) / 99)]).clip(0, 255).astype("uint8")).save(self.t / "o.jpg")
        f = lambda im, *a, **k: np.clip(1.3 - np.hypot((np.arange(im.shape[1])[None] / im.shape[1] - .5) / .3, (np.arange(im.shape[0])[:, None] / im.shape[0] - .55) / .4), 0, 1).astype(np.float32)
        for n in ("mascara", "perto"): p = mock.patch.object(A, n, f); p.start(); self.addCleanup(p.stop)
        self.ob = lambda i: self.t / "o.jpg"

    def test_reaproveitado_e_igual_e_mudanca_refaz(self):
        from motores.nucleo import render as M
        for ep in ("E83", "E66", "E79"):   # um de cada motor
            with self.subTest(ep):
                p = ler(R / f"contracts/arte_{ep}.json"); le = lambda d: {f.name: f.read_bytes() for f in d.iterdir()}
                with mock.patch.dict(os.environ): os.environ.pop("VNC_CACHE_MOTOR", None); a = M.montar(p, self.ob, self.t / f"{ep}a")
                with mock.patch.dict(os.environ, VNC_CACHE_MOTOR=str(self.t / "c")):
                    M.montar(p, self.ob, self.t / f"{ep}b")
                    with mock.patch.object(M, "_montar", side_effect=AssertionError("refez o preparo")): c = M.montar(p, self.ob, self.t / f"{ep}c")
                self.assertEqual(le(self.t / f"{ep}a"), le(self.t / f"{ep}c")); self.assertEqual(json.dumps(a, sort_keys=True), json.dumps(c, sort_keys=True))
                k = M._chave(p, self.ob); q = json.loads(json.dumps(p)); q["cenas"]["S02"]["nova"] = 1; self.assertNotEqual(k, M._chave(q, self.ob)); shutil.copy(self.t / "o.jpg", self.t / "z.jpg")
                (self.t / "z.jpg").write_bytes((self.t / "z.jpg").read_bytes() + b"x"); self.assertNotEqual(k, M._chave(p, lambda i: self.t / "z.jpg"))

    def test_plano_reprovado_nao_passa_pelo_atalho(self):
        from motores.nucleo import render as M
        p = ler(R / "contracts/arte_E83.json"); p.pop("montagem"); p["cenas"].pop("S05")
        with mock.patch.dict(os.environ, VNC_CACHE_MOTOR=str(self.t / "c")), self.assertRaises(SystemExit): M.montar(p, self.ob, self.t / "x")


class Previa(unittest.TestCase):
    def test_previa_aprovada_nao_se_repete_e_plano_novo_pede_outra(self):
        from tools import vnc_linha as L
        with tempfile.TemporaryDirectory() as t:
            r = Path(t)
            for d in ("episodes", "contracts", "data/linha"): shutil.copytree(R / d, r / d)
            (r / "data/linha/E83.json").unlink(); shutil.rmtree(r / "data/linha/previas", ignore_errors=True)
            self.assertEqual(L.modo("E83", r)[0], "completo"); L.previa_ok("E83", 7, r); self.assertEqual((L.modo("E83", r)[0], L.modo("E83", r, refazer=True)[0]), ("sem_previa",) * 2)
            g = r / "data/linha/E83.json"; g.write_text(json.dumps({"episodio": "E83", "etapas": {"previa": {"ok": True, "run": "1", "quando": "antiga"}}}), encoding="utf8")
            with mock.patch.dict(os.environ): os.environ.pop("GITHUB_OUTPUT", None); os.environ.pop("GITHUB_STEP_SUMMARY", None); L.registrar({"EPISODIO": "E83", "GITHUB_RUN_ID": "9", "MODO": "sem_previa", "MONTAGEM": "success", "CONFERENCIA": "success"}, r)
            self.assertEqual((str(ler(g)["etapas"]["previa"]["run"]), ler(g)["etapas"]["montagem"]["run"]), ("7", "9")); g.unlink()   # vale a previa deste plano, nao a antiga
            f = r / "episodes/E83.json"; e = ler(f); e["audio_sha256"] = "outra voz"; f.write_text(json.dumps(e), encoding="utf8"); self.assertEqual(L.modo("E83", r)[0], "sem_previa")   # a voz nao entra na previa
            f = r / "contracts/arte_E83.json"; p = ler(f); p["cenas"]["S02"]["gama"] = 9; f.write_text(json.dumps(p), encoding="utf8"); self.assertEqual(L.modo("E83", r)[0], "completo")


class Busca(unittest.TestCase):
    def test_servidor_ocupado_nao_trava_as_outras_e_avisa_no_fim(self):
        from tools import vnc_acervo as A
        n, sono = {}, []
        def busca(t):
            n[t] = n.get(t, 0) + 1
            if t == "nunca" or (t == "depois" and n[t] < 3): raise A.Ocupado
            return [t]
        r = A.todas(["a", "depois", "nunca", "b", "a"], busca=busca, dormir=sono.append)
        self.assertEqual(r, {"a": ["a"], "b": ["b"], "depois": ["depois"], "nunca": []}); self.assertEqual(n["a"], 1); self.assertLessEqual(sum(sono), 240)


class Regras(unittest.TestCase):
    def test_imagem_repetida_no_video_pede_motivo(self):
        from motores import travas as T
        p = ler(R / "contracts/arte_E83.json"); self.assertEqual(T.imagem_repetida(p), []); p["episode"] = "E999"; self.assertEqual(T.imagem_repetida(p), [])
        q = json.loads(json.dumps(p)); o = q["cenas"]["S04"]["obra"]; q["cenas"]["S09"]["obra"] = o; self.assertIn(o, T.imagem_repetida(q)[0]); q["repete"] = {o: "curto"}; self.assertTrue(T.imagem_repetida(q))
        q["repete"] = {o: "a fala da S09 volta aos evangelistas citados antes"}; self.assertEqual(T.imagem_repetida(q), [])
        d = json.loads(json.dumps(p)); d["obras"]["COPIA"] = dict(d["obras"][o]); self.assertIn("duas vezes", T.obra_unica(d)[0])   # mesma pintura com dois nomes: outra trava
        c = json.loads(json.dumps(p)); c["montagem"] = "costas"; c["pessoa"] = {"obra": "X"}; self.assertIn("X", T.imagem_repetida(c)[0])   # foi o que o dono reprovou no DORES 35
        for m, mt in T.MESMA_IMAGEM: self.assertTrue(T.imagem_repetida({"episode": "E999", "motor": m, "montagem": mt, "cenas": {"S01": {"obra": "A"}}}), mt)

    def test_planos_aprovados_passam_se_fossem_novos(self):
        """29/12/2026: a trava foi mexida, reprovava todo FORA (cena sem obra contava como a mesma pintura) e a suite nao viu: so testava DORES."""
        from motores import travas as T
        rep = {}
        for f in sorted((R / "contracts").glob("arte_E*.json")):
            p = ler(f)
            if not p.get("motor"): continue
            e, p["episode"] = p["episode"], "E999"; r = T.imagem_repetida(p); self.assertFalse(any("None" in x for x in r), e)
            if r: rep[e] = p["motor"]
        self.assertEqual(rep, {"E39": "historias_pintura", "E45": "dores_luz", "E57": "dores_luz", "E68": "dores_luz"})   # HISTORIAS 5 (duas cenas seguidas), DORES 22, 26 e 30 (montagem costas: a mesma pessoa acompanha o video, de proposito) repetem de verdade; anteriores a regra

    def test_logo_trocado_reprova(self):
        from agents import vnc_style as ST
        l = ST.load_lock(); self.assertEqual(ST.check_constants(l), []); l = json.loads(json.dumps(l)); l["logo_arquivos"]["assets/vnc_logo.png"] = "0"; self.assertIn("logo", ST.check_constants(l)[0])


class Fluxo(unittest.TestCase):
    def test_modelo_guardado_na_pasta_certa_e_nada_pesado_sem_uso(self):
        w = (R / ".github/workflows/vnc-arte.yml").read_text(encoding="utf8")
        self.assertIn("~/.rembg", w); self.assertNotIn(".u2net", w); self.assertNotIn("transformers", w); self.assertIn("VNC_CACHE_MOTOR", w); self.assertIn("previa_ok", w)


if __name__ == "__main__": unittest.main()
