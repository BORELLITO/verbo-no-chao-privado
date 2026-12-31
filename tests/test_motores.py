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
        e = [x for x in self.p["cenas"]["S05"]["elementos"] if x["e"] != "estampa"]; e[0]["y"] = 200; e[1]["y"] = 1400; self.erro("invade a logo"); self.erro("invade a legenda")   # a estampa forra a mesa e nao tem altura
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


class Integracao(unittest.TestCase):
    """O caminho antigo nao pode voltar e os tres quadros precisam estar no fluxo."""
    def test_plano_sem_motor_nao_monta(self):
        import shutil, subprocess, sys, tempfile   # copia isolada: todos os planos reais ja usam motor
        d = Path(tempfile.mkdtemp()); shutil.copytree(R / "motores", d / "motores"); (d / "contracts").mkdir(); (d / "contracts/arte_E1.json").write_text('{"episode": "E1", "obras": {}, "cenas": {}}', encoding="utf8")
        r = subprocess.run([sys.executable, "-m", "motores.travas", "exigir", "E1"], cwd=d, capture_output=True, text=True); self.assertEqual(r.returncode, 1); self.assertIn("visual antigo", r.stdout)
        y = (R / ".github/workflows/vnc-arte.yml").read_text(encoding="utf8"); self.assertLess(y.index("motores.travas exigir"), y.index("vnc_master_build")); self.assertIn("VNC_COVER_REPROVADA", y)
        self.assertIn("visual_antigo", (R / ".github/workflows/vnc-runflow.yml").read_text(encoding="utf8"))

    def test_planos_vigentes_passam_na_trava_completa(self):
        for f in sorted((R / "contracts").glob("arte_*.json")):
            p = ler(f)
            if p.get("motor"): self.assertEqual(T.completo(p), [], f.name)

    def test_quadro_do_cadastro(self): p = ler(R / "contracts/arte_E37.json"); p["episode"] = "E36"; self.assertTrue(T.cadastro(p))

    def test_montagem_engessada_reprova(self):
        p = ler(R / "prototipos/melhoria_estoque/originais/arte_E36.json")   # exemplo fixo em "cenas": o plano vigente pode trocar de montagem
        for c in p["cenas"].values(): c.update(z0=1, z1=1.08); [c.pop(k, None) for k in ("entra", "dx", "dy", "x1")]
        e = " ".join(T.validar(p)); self.assertIn("4 cenas seguidas", e); self.assertIn("mesmo movimento", e); self.assertIn("uma transicao so", e)

    def test_copia_do_episodio_anterior_reprova(self):
        a = ler(R / "contracts/arte_E36.json"); b = copy.deepcopy(a); b["episode"] = "E99"; e = " ".join(T.comparar(b, [a]))
        for x in ("variacao.virada", "montagem quase igual", "luz no mesmo lugar"): self.assertIn(x, e)

    def test_todo_quadro_tem_motor_e_capa(self):
        n = ler(R / "contracts/vnc_numeracao_v1.json")["quadros"]; self.assertEqual({q["curto"].upper() for q in n.values()}, set(T.MOTORES.values()))
        for m in T.MOTORES: self.assertTrue((M / m / "capa.py").exists(), m)

    def test_historias_entra_no_cadastro_e_no_drive(self):
        import shutil, tempfile
        from agents import vnc_naming as N
        with tempfile.TemporaryDirectory() as d:
            d = Path(d); shutil.copytree(R / "contracts", d / "contracts"); shutil.copytree(R / "episodes", d / "episodes"); f = d / "contracts/vnc_numeracao_v1.json"; r = ler(f)
            n = N.next_number("HDB", d); r["episodios"].append({"id": "E99", "quadro": "HDB", "numero": n, "titulo": "TESTE", "referencia": "1 Samuel 17"}); f.write_text(json.dumps(r), encoding="utf8")
            (d / "episodes/E99.json").write_text(json.dumps({"id": "E99", "number": n, "reference": "1 Samuel 17", "title_lines": ["x"]}), encoding="utf8")
            self.assertEqual(N.check(d), []); self.assertEqual(N.files("E99", d)["video"], f"HDB {n:02d} - TESTE.mp4"); self.assertEqual(N.next_number("HDB", d), n + 1)

    def test_legenda_nao_junta_fala_entre_aspas_com_a_frase_seguinte(self):
        from agents.e01_v2_caption_pipeline import fim_de_frase as f
        self.assertTrue(f("conheço.”") and f("noite.") and f("aqui?")); self.assertFalse(f("depois,") or f("“Não"))

    def test_versiculo_comeca_em_legenda_propria(self):
        from agents.e01_v2_caption_pipeline import abre_versiculo as v
        self.assertTrue(v("assim:", "Lançando")); self.assertFalse(v("Pedro:", "ele") or v("sete,", "Diz"))

    def test_episodio_novo_nao_reprova_o_antigo(self):
        import shutil, tempfile
        with tempfile.TemporaryDirectory() as d:
            d = Path(d); (d / "contracts").mkdir(); a = ler(R / "contracts/arte_E36.json"); b = copy.deepcopy(a); b["episode"] = "E40"
            for x in (a, b): (d / f"contracts/arte_{x['episode']}.json").write_text(json.dumps(x), encoding="utf8")
            self.assertEqual(T.anteriores(a, d), []); self.assertEqual([x["episode"] for x in T.anteriores(b, d)], ["E36"])

    def test_pintura_chapada_reprova(self):
        p = ler(R / "contracts/arte_E36.json"); [c.pop("perto", None) for c in p["cenas"].values()]; self.assertIn("cru:", " ".join(T.validar(p)))

    def test_plano_que_falta_avisa_sem_estourar(self):
        import subprocess, sys
        r = subprocess.run([sys.executable, "-m", "motores.travas", "exigir", "E999"], cwd=R, capture_output=True, text=True); self.assertEqual((r.returncode, r.stderr), (1, "")); self.assertIn("falta o plano", r.stdout)

    def test_documento_tambem_dispara_os_testes(self):
        y = (R / ".github/workflows/vnc-tests.yml").read_text(encoding="utf8")
        for x in ("docs/**", "CLAUDE.md"): self.assertIn(x, y)
