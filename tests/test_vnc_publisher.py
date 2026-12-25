import datetime as dt
import json, re, subprocess, sys, tempfile, unittest
from zoneinfo import ZoneInfo
from pathlib import Path
from agents.vnc_pipeline_gate import convite_redes
R = Path(__file__).resolve().parent.parent
PK = R / "publicacao/pacote_v1.json"; REG = R / "contracts/vnc_publicados_v1.json"; NUM = R / "contracts/vnc_numeracao_v1.json"
TODAY = dt.datetime.now(ZoneInfo("America/Sao_Paulo")).date()
START = (TODAY + dt.timedelta(days=1)).isoformat()
PLAT = ("tiktok", "youtube", "instagram", "facebook")

class Publisher(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(cls.temp.cleanup)
        cls.out = Path(cls.temp.name) / "planejamento"
        cls.original = PK.read_bytes()
        cls.ver = Path(cls.temp.name) / "verificada.json"
        cls.ver.write_text(json.dumps({x: {p: "nao_agendado" for p in PLAT} for x in ("E03", "E07")}), encoding="utf8")
        subprocess.run([sys.executable, str(R / "tools/vnc_publisher.py"), "--inicio", START, "--saida", str(cls.out), "--fila-verificada", str(cls.ver)], check=True, cwd=R, capture_output=True)
        cls.pk = json.loads((cls.out / "pacote_v1.json").read_text(encoding="utf8")); cls.reg = json.loads(REG.read_text(encoding="utf8"))
        cls.num = json.loads(NUM.read_text(encoding="utf8"))

    def test_sem_rede_nem_api_de_publicacao(self):
        src = (R / "tools/vnc_publisher.py").read_text(encoding="utf8")
        for pat in ("requests", "urllib", "socket", "tiktokapis", "googleapis", "graph.facebook", "graph.instagram"):
            self.assertNotIn(pat, src)

    def test_publicados_fora_da_fila(self):
        ids = {x["id"] for x in self.pk["episodios"]}
        for e, st in self.reg["publicados"].items():
            if all(st.get(k) == "publicado" for k in PLAT):
                self.assertNotIn(e, ids)

    def test_ninguem_nasce_publicado_nem_aprovado(self):
        for x in self.pk["episodios"]:
            self.assertEqual(x["aprovacao_publicacao"], "PENDENTE_DO_DONO")
            for p in x["plataformas"].values():
                self.assertIn(p["estado"], ("nao_verificado", "nao_agendado", "agendado", "publicado", "conflito_revisar"))

    def test_legendas_dentro_dos_limites(self):
        for x in self.pk["episodios"]:
            l = x["legendas"]
            self.assertLessEqual(len(l["tiktok"].replace("\n\n" + convite_redes("tiktok"), "")), 400, x["id"])   # texto do episodio curto; o convite fixo fica fora da conta
            self.assertLessEqual(len(l["tiktok"]), 2200, x["id"])
            self.assertLessEqual(len(l["youtube_titulo"]), 100, x["id"])
            self.assertLessEqual(len(re.findall(r"#\w+", l["tiktok"])), 5, x["id"])

    def test_ordem_por_quadro_respeita_numeracao_do_dono(self):
        por = {}
        for x in self.pk["episodios"]:
            if x["sugestao_horario_brt"] is not None:
                por.setdefault(x["quadro"], []).append(x["numero"])
        for q, ns in por.items():
            self.assertEqual(ns, sorted(ns), q)

    def test_dois_por_dia_sem_horario_repetido(self):
        hs = [x["sugestao_horario_brt"] for x in self.pk["episodios"] if x["sugestao_horario_brt"]]
        self.assertEqual(len(hs), len(set(hs)))
        dias = [h.split()[0] for h in hs]
        self.assertTrue(all(dias.count(d) <= 2 for d in dias))

    def test_grade_vigente_sem_inventar_pacote_historias(self):
        self.assertEqual(self.pk["grade_brasilia"], {"FORA": "13:00", "DORES": "18:30", "HISTORIAS_DA_BIBLIA": "22:00"})
        self.assertTrue(any(ep["sugestao_horario_brt"] for ep in self.pk["episodios"]))
        for ep in self.pk["episodios"]:
            hora = ep["sugestao_horario_brt"]
            if hora:
                self.assertEqual(hora.split()[1], "13:00" if "FORA" in ep["quadro"] else "18:30")
        self.assertNotIn("HISTÓRIAS DA BÍBLIA", {ep["quadro"] for ep in self.pk["episodios"]})
        self.assertEqual(PK.read_bytes(), self.original)

    def test_publicacao_parcial_nao_gera_sugestao(self):
        import shutil
        from unittest.mock import patch
        from tools import vnc_publisher as P
        with tempfile.TemporaryDirectory() as d:
            pasta = Path(d)
            repo, saida = pasta / "repo", pasta / "saida"
            for nome in ("contracts", "episodes"):
                shutil.copytree(R / nome, repo / nome)
            reg = repo / "contracts/vnc_publicados_v1.json"
            dados = json.loads(reg.read_text(encoding="utf8"))
            piloto = next(x["id"] for x in self.pk["episodios"] if x["sugestao_horario_brt"])
            dados["publicados"][piloto] = {"instagram": "publicado"}
            reg.write_text(json.dumps(dados), encoding="utf8")
            with patch.object(P, "R", repo), patch.object(sys, "argv", ["vnc_publisher", "--inicio", START, "--saida", str(saida)]):
                P.main()
            ep = next(x for x in json.loads((saida / "pacote_v1.json").read_text(encoding="utf8"))["episodios"] if x["id"] == piloto)
            self.assertIsNone(ep["sugestao_horario_brt"])
            self.assertEqual(ep["plataformas"]["instagram"]["estado"], "publicado")
            self.assertEqual(ep["plataformas"]["facebook"]["estado"], "nao_verificado")

    def test_sem_readback_nao_sugere_nenhum_horario(self):
        out = Path(self.temp.name) / "sem_prova"
        subprocess.run([sys.executable, str(R / "tools/vnc_publisher.py"), "--inicio", START, "--saida", str(out)], check=True, cwd=R, capture_output=True)
        dados = json.loads((out / "pacote_v1.json").read_text(encoding="utf8"))
        self.assertTrue(dados["episodios"])
        self.assertTrue(all(ep["sugestao_horario_brt"] is None for ep in dados["episodios"]))

    def test_nao_sugere_horario_que_ja_passou_hoje(self):
        from tools.vnc_publisher import primeiro_dia_slot
        local = ZoneInfo("America/Sao_Paulo")
        agora = dt.datetime(2026, 12, 13, 18, 16, tzinfo=local)
        self.assertEqual(primeiro_dia_slot(agora.date(), "13:00", agora), agora.date() + dt.timedelta(days=1))
        self.assertEqual(primeiro_dia_slot(agora.date(), "18:30", agora), agora.date())

    def test_recusa_data_passada_pasta_operacional_e_sobrescrita(self):
        tool = str(R / "tools/vnc_publisher.py")
        for inicio, saida in (("2026-11-23", self.out / "passado"), (START, R / "publicacao"), (START, self.out)):
            p = subprocess.run([sys.executable, tool, "--inicio", inicio, "--saida", str(saida)], cwd=R, capture_output=True)
            self.assertEqual(p.returncode, 2, p.stderr)
        self.assertEqual(PK.read_bytes(), self.original)


if __name__ == "__main__":
    unittest.main()
