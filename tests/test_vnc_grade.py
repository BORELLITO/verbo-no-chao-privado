import datetime as dt, json, shutil, tempfile, unittest
from pathlib import Path
from tools import vnc_grade as G, vnc_postar as P
R = G.R


class Grade(unittest.TestCase):
    def raiz(self):
        r = Path(tempfile.mkdtemp()); (r / "data").mkdir(); (r / "docs").mkdir(); shutil.copy(R / "data/grade_atual.json", r / "data"); shutil.copy(R / "data/postagens.json", r / "data"); (r / "data/linha").symlink_to(R / "data/linha"); shutil.copy(R / "docs/14_INTEGRACAO_MASTER.md", r / "docs")
        for d in ("episodes", "publicacao", "contracts", "assets", "marca"): (r / d).symlink_to(R / d)
        return r
    def muda(self, r, f): g = P.grade(r); f(g); P.gravar(r / "data/grade_atual.json", g)
    def test_a_grade_de_verdade_passa(self): self.assertEqual(G.auditar()[0], [])
    def test_pega_relogio_repetido_e_numero_trocado(self):
        r = self.raiz()
        def f(g):
            v = [x for x in g["itens"] if x["quadro"] == "FORA"][-2:]; v[1]["quando"] = v[1]["quando"][:11] + v[0]["quando"][11:]
        self.muda(r, f); self.assertIn("mesmo relogio", " ".join(G.auditar(r)[0]))
        r = self.raiz()
        def f(g):
            v = [x for x in g["itens"] if x["quadro"] == "HDB"][-2:]; a, b = v[0]["quando"], v[1]["quando"]; v[0]["quando"], v[1]["quando"] = b, a; g["itens"].sort(key=lambda x: x["quando"])
        self.muda(r, f); self.assertIn("numeracao pulada", " ".join(G.auditar(r)[0]))
    def test_remarcar_empurra_todos_sem_mudar_ordem_nem_hora(self):
        I = P.grade()["itens"]; i = next(n for n, x in enumerate(I) if not x.get("postado")) if any(not x.get("postado") for x in I) else None
        if i is None: self.skipTest("grade toda postada")
        N = G.remarcar(I[i]["id"], G.quando(I[i]).date() + dt.timedelta(days=2)); self.assertEqual([x["id"] for x in N], [x["id"] for x in I]); self.assertEqual(N[:i], I[:i])
        self.assertTrue(all((G.quando(a) - G.quando(b)).days == 2 for a, b in zip(N[i:], I[i:])))
        if i: self.assertRaisesRegex(P.Trava, "ja postado", G.remarcar, I[0]["id"], dt.date(2030, 1, 1))
    def test_liberar_exige_frase_e_nao_passa_do_fim(self):
        r = self.raiz(); self.muda(r, lambda g: g.update(liberada_ate="2027-01-14")); fim = P.grade(r)["itens"][-1]["quando"][:10]
        self.assertRaises(P.Trava, G.liberar, fim, " ", "x", r); self.assertRaises(P.Trava, G.liberar, "2030-01-01", "pode postar", "x", r); self.assertRaises(P.Trava, G.liberar, "2027-01-10", "pode postar", "x", r)
        n = len(G.tarefas(r)); G.liberar(fim, "pode postar", "teste", r); self.assertGreater(len(G.tarefas(r)), n); self.assertEqual(P.grade(r)["liberacoes"][-1]["frase"], "pode postar")
    def test_pagina_sem_id_interno(self):
        d = Path(tempfile.mkdtemp()); n = G.pagina(d); j = json.loads((d / "dados.json").read_text(encoding="utf8")); self.assertEqual(len(j["itens"]), n); self.assertNotRegex((d / "dados.json").read_text(encoding="utf8"), r'"E\d\d"'); self.assertTrue(all((d / f"c/{x['q']}-{x['n']}.jpg").exists() for x in j["itens"]))


if __name__ == "__main__": unittest.main()
