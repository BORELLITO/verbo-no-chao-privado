"""27/12/2026: casos errados que passavam pelas travas (revisao pedida pelo dono)."""
import copy, json, shutil, tempfile, unittest
from pathlib import Path
from agents import vnc_pipeline_gate as G, vnc_prevoice as P
from motores import travas as T
from tools import vnc_postar as V, vnc_trilha as TR
R = Path(__file__).resolve().parents[1]
ler = lambda p: json.loads((R / p).read_text(encoding="utf8"))


class Travas2712(unittest.TestCase):
    def raiz(self, *pastas):
        d = tempfile.TemporaryDirectory(); self.addCleanup(d.cleanup); r = Path(d.name)
        for p in pastas: shutil.copytree(R / p, r / p)
        return r

    def test_voz_de_historias_so_com_o_numero_autorizado(self):
        r = self.raiz("contracts"); f = r / "contracts/vnc_numeracao_v1.json"; n = json.loads(f.read_text(encoding="utf8"))
        for i, (q, k) in enumerate((("HDB", 999), ("DORES", 999), ("FORA", 999))): n["episodios"].append({"id": f"E99{i}", "quadro": q, "numero": k, "titulo": "X", "referencia": "Y"})
        f.write_text(json.dumps(n), encoding="utf8")
        self.assertIn("sem autorizacao do dono", " ".join(G.voz_autorizada("E990", r)))
        self.assertEqual(G.voz_autorizada("E991", r) + G.voz_autorizada("E992", r) + G.voz_autorizada("E72", r), [])

    def test_pre_voz_usa_a_autorizacao(self):
        r = self.raiz("contracts", "episodes"); f = r / "contracts/vnc_voice_v1.json"; v = json.loads(f.read_text(encoding="utf8")); v["historias_autorizadas"] = []
        f.write_text(json.dumps(v), encoding="utf8")
        e = G.pre_voice("E72", r, review=lambda ep: {"status": "APROVADO"}, verses={})
        self.assertTrue([x for x in e if x.startswith("VOZ: HISTORIAS 15")], e)

    def test_licenca_que_nao_e_livre_reprova_no_plano(self):
        p = ler("contracts/arte_E72.json"); self.assertFalse([x for x in T.validar(p) if "licenca" in x]); k = next(iter(p["obras"]))
        for lic in ("CC BY-NC 4.0", "All rights reserved", "CC BY-SA 4.0"):
            q = copy.deepcopy(p); q["obras"][k]["lic"] = lic; self.assertTrue([x for x in T.validar(q) if "licenca" in x], lic)

    def test_trilha_trocada_depois_do_registro(self):
        c = ler("episodes/E72.json"); self.assertEqual(P.music_check("E72", c, R), [])
        c["music_page"] = ler("episodes/E71.json")["music_page"]; self.assertTrue([x for x in P.music_check("E72", c, R) if "nao e a registrada" in x])

    def test_capa_diferente_da_hospedada_nao_posta(self):
        r = self.raiz("data", "episodes", "publicacao"); self.assertFalse([x for x in V.conteudo("E72", r) if "capa" in x])
        (r / "publicacao/capas_arte/E72.jpg").write_bytes(b"outra"); self.assertTrue([x for x in V.conteudo("E72", r) if "capa do repo" in x])

    def test_painel_conta_so_trilha_que_serve(self):
        self.assertIn("T.serve(f)", (R / "tools/vnc_inicio.py").read_text(encoding="utf8")); self.assertFalse(TR.serve({"medida": {"nota": 100, "buraco_db": -30}}))


if __name__ == "__main__": unittest.main()
