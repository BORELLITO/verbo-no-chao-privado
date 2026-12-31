"""Parametro que o motor ignora nao passa; e a lista de campos nao pode envelhecer em relacao ao codigo."""
import copy, json, re, unittest
from pathlib import Path
from motores import travas as T
from motores.campos import CAMPOS, INFO, ignorados
R = Path(__file__).resolve().parents[1]; ler = lambda p: json.loads(Path(p).read_text(encoding="utf8"))
PLANOS = [ler(f) for f in sorted((R / "contracts").glob("arte_E*.json"))]


class Campos(unittest.TestCase):
    def test_todo_campo_da_lista_e_lido_por_algum_codigo_do_motor(self):
        for m, c in CAMPOS.items():
            src = "\n".join((R / "motores" / p).read_text(encoding="utf8") for p in (f"{m}/motor.js", f"{m}/preparo.py", f"{m}/capa.py", "nucleo/nucleo.js", "nucleo/render.py", "travas.py")) + (R / "agents/vnc_cover.py").read_text(encoding="utf8")
            nomes = set().union(*(v if isinstance(v, set) else set().union(*v.values()) for v in c.values())) - INFO
            for k in sorted(nomes): self.assertRegex(src, rf"(\.{k}\b|[\"']{k}[\"']|[{{,]{k}[,:}}])", f"{m}: ninguem le {k!r}")

    def test_planos_reais_sem_parametro_morto(self):
        for p in PLANOS:
            if p.get("motor"): self.assertEqual(ignorados(p), [], p["episode"])

    def test_erro_de_digitacao_reprova_em_cada_nivel(self):
        for ep, onde in (("E37", lambda p: p["cenas"]["S01"]["camera"]), ("E37", lambda p: p["cenas"]["S01"]["elementos"][0]), ("E37", lambda p: p["capa_motor"]), ("E36", lambda p: p["cenas"]["S02"]), ("E38", lambda p: p)):
            p = copy.deepcopy(next(x for x in PLANOS if x["episode"] == ep)); onde(p)["zooom"] = 1
            self.assertTrue(any("zooom" in e for e in T.completo(p)), ep)

    def test_altura_do_recorte_na_capa_e_respeitada(self):
        from motores.fora_mesa.capa import plano_capa
        p = copy.deepcopy(next(x for x in PLANOS if x["episode"] == "E37")); cfg = ler(R / "episodes/E37.json"); y = lambda: next(e for e in plano_capa(p, cfg)["cenas"]["S01"]["elementos"] if "obra" in e and e["e"] != "estampa")["y"]
        self.assertEqual(y(), 430); p["capa_motor"]["y"] = 470; self.assertEqual(y(), 470)

    def test_trocar_so_a_cor_nao_faz_capa_nova(self):
        import numpy as np
        from PIL import Image
        from agents.vnc_cover_gate import parecida_no_quadro
        im = Image.open(R / "publicacao/capas_arte/E37.jpg").convert("RGB"); a = np.asarray(im, dtype=float); outra = Image.fromarray((a * [1.25, .8, .9]).clip(0, 255).astype("uint8"))
        self.assertIn("E37", " ".join(parecida_no_quadro({"id": "E35"}, outra)))
        for ep in ("E32", "E33", "E34", "E35", "E36", "E37", "E38"): self.assertEqual(parecida_no_quadro({"id": ep}, Image.open(R / f"publicacao/capas_arte/{ep}.jpg")), [], ep)
