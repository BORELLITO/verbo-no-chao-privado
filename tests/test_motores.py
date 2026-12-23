"""Travas dos motores independentes: selo, isolamento, planos validos e erros que ja aconteceram."""
import copy, json, re, unittest
from pathlib import Path
from motores import travas as T
R = Path(__file__).resolve().parents[1]; M = R / "motores"
ler = lambda p: json.loads(Path(p).read_text(encoding="utf8"))


class Motores(unittest.TestCase):
    def setUp(self): self.p = ler(R / "contracts/arte_E37.json")
    def erro(self, trecho): self.assertTrue(any(trecho in e for e in T.validar(self.p)), T.validar(self.p))

    def test_codigo_selado(self): self.assertEqual(T.conferir(), [])

    def test_motor_nao_depende_de_outro_motor(self):
        for m in T.MOTORES:
            for f in [x for x in ("motor.js", "motor.css", "preparo.py", "capa.py") if (M / m / x).exists()]:
                t = (M / m / f).read_text(encoding="utf8")
                for o in T.MOTORES:
                    if o != m: self.assertNotIn(o, t, f"{m}/{f} cita {o}")
                for i in re.findall(r"from (motores[\w.]*)", t): self.assertTrue(i.startswith("motores.nucleo"), i)

    def test_cada_motor_tem_instrucoes_e_memoria(self):
        for m in T.MOTORES:
            self.assertIn("Não fazer", (M / m / "INSTRUCOES.md").read_text(encoding="utf8")); t = (M / m / "MEMORIA.md").read_text(encoding="utf8")
            for s in ("Decisões do dono", "Erros que não podem voltar", "## Versões", f"- v{ler(M / m / 'trava.json')['versao']} "): self.assertIn(s, t, m)

    def test_planos_validos(self):
        for f in [M / "dores_luz/exemplo.json", M / "historias_pintura/exemplo.json", *sorted((R / "contracts").glob("arte_*.json"))]:
            p = ler(f)
            if p.get("motor"): self.assertEqual(T.validar(p), [], f.name)

    def test_quadro_errado(self): self.p["quadro"] = "DORES DA VIDA"; self.erro("so serve ao quadro")
    def test_sem_variacao(self): self.p["variacao"]["virada"] = ""; self.erro("variacao.virada")
    def test_frase_final_errada(self): self.p["frase_final"] = "O AMOR DO DINHEIRO É A RAIZ DE TODO MAL"; self.erro("frase_final difere")
    def test_obra_sem_licenca(self): self.p["obras"]["E37-paulo"].pop("lic"); self.erro("sem url/licenca")
    def test_obra_em_dois_lugares(self): self.p["cenas"]["S12"]["elementos"][0]["obra"] = "E37-paulo"; self.erro("obra repetida")
    def test_invade_logo_e_legenda(self):
        e = self.p["cenas"]["S05"]["elementos"]; e[0]["y"] = 200; e[1]["y"] = 1400; self.erro("invade a logo"); self.erro("invade a legenda")
    def test_sem_pagina(self): self.p["cenas"]["S03"]["elementos"] = []; self.erro("falta a pagina")

    def test_referencias_de_tempo_existem_no_roteiro(self):
        import unicodedata
        n = lambda s: re.sub(r"[^a-z0-9]", "", "".join(c for c in unicodedata.normalize("NFD", s.lower()) if not unicodedata.combining(c)))
        for f in sorted((R / "contracts").glob("arte_*.json")):
            p = ler(f)
            if not p.get("motor"): continue
            ro = {s["id"]: [n(w) for w in s["text"].split()] for s in ler(R / f"episodes/{p['episode']}.json")["scenes"]}
            for s, w in re.findall(r'"(S\d\d):([^"#@+-][^"@+-]*)', json.dumps(p["cenas"], ensure_ascii=False)): self.assertIn(n(w), ro[s], f"{f.name} {s}:{w}")

    def test_historias_abre_no_rosto(self):
        self.p = ler(M / "historias_pintura/exemplo.json"); self.p["cenas"]["S01"]["tipo"] = "passeio"; self.erro("primeira cena")
    def test_dores_precisa_de_verso(self):
        self.p = ler(M / "dores_luz/exemplo.json"); self.p["cenas"]["S03"].pop("verso"); self.erro("verso")


def test_nevoa_conta_o_tempo_da_cena():
    """A nevoa andava pelo tempo do video e acabava depois de ~37 s, deixando emenda vertical (DORES 20)."""
    from pathlib import Path
    js = (Path(__file__).resolve().parents[1] / "motores/dores_luz/motor.js").read_text(encoding="utf8")
    assert "-t*30" not in js and "-t*52" not in js and js.count("-(t-a)*") == 3
