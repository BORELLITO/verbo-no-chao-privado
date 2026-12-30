"""Linha inteira: cada trava provada com uma falha de verdade, numa copia do repo."""
import json, shutil, tempfile, unittest
from unittest import mock
from pathlib import Path
from agents import vnc_align as AL, vnc_pipeline_gate as G
from motores import identidade as I
from tools import vnc_conferir as C, vnc_linha as L
R = Path(__file__).resolve().parents[1]


class Base(unittest.TestCase):
    def setUp(self):
        em = (I.ler().get("em_teste") or {}).get("motores", []); real = I.diferentes   # teste de estilo aberto espera o dono: nao pode pintar a suite de vermelho e esconder defeito de verdade
        q = mock.patch.object(I, "diferentes", lambda d=None: [m for m in real(d) if m not in em]); q.start(); self.addCleanup(q.stop)
        t = tempfile.TemporaryDirectory(); self.addCleanup(t.cleanup); self.r = Path(t.name)
        for d in ("episodes", "contracts", "data/linha"): shutil.copytree(R / d, self.r / d)
        (self.r / "assets/voice").mkdir(parents=True); shutil.copy(R / "assets/voice/E37.mp3", self.r / "assets/voice"); (self.r / "run").mkdir()
        (self.r / "data/linha/E37.json").unlink(missing_ok=True)
    def grava(self, p, d): (self.r / p).write_text(json.dumps(d, ensure_ascii=False), encoding="utf8")
    def sit(self): return {n[0]: s for n, s, *_ in L.etapas("E37", self.r)}
    def env(self, **k): return {"EPISODIO": "E37", "GITHUB_RUN_ID": "1", "PREVIA": "success", "MONTAGEM": "success", "CONFERENCIA": "success", "AVISOS": "0", **k}
    def muda_plano(self): p = json.loads((self.r / "contracts/arte_E37.json").read_text(encoding="utf8")); p["cenas"]["S02"]["camera"] = {"zoom": [1.0, 1.09]}; self.grava("contracts/arte_E37.json", p)
    def estado(self): return json.loads((self.r / "data/linha/E37.json").read_text(encoding="utf8"))


class Etapas(Base):
    def test_episodio_completo_pede_a_linha(self):
        s = self.sit(); self.assertEqual([s[k] for k in "12345"], ["OK"] * 5); self.assertTrue(L.proximo(L.etapas("E37", self.r))[0].startswith("6"))
    def test_sem_voz_para_na_voz_e_pede_o_dono(self):
        (self.r / "assets/voice/E37.mp3").unlink(); p = L.proximo(L.etapas("E37", self.r)); self.assertTrue(p[0].startswith("5")); self.assertIn("UMA geracao", p[3])
    def test_sem_plano_para_no_plano_antes_da_voz(self):
        (self.r / "contracts/arte_E37.json").unlink(); (self.r / "assets/voice/E37.mp3").unlink(); self.assertTrue(L.proximo(L.etapas("E37", self.r))[0].startswith("4"))
    def test_texto_mudado_derruba_a_revisao(self):
        c = json.loads((self.r / "episodes/E37.json").read_text(encoding="utf8")); c["scenes"][3]["text"] += " Mudou."; self.grava("episodes/E37.json", c); self.assertEqual(self.sit()["2"], "FALTA")
    def test_video_antigo_nao_e_refeito(self):
        self.grava("data/linha/E37.json", {"estado": "FEITO_ANTES_DA_LINHA", "run_id": "9"}); self.assertIsNone(L.proximo(L.etapas("E37", self.r)))


class PreVoz(Base):
    """Defeito de 24/12/2026: com plano de motor a pre-voz quebrava; sem plano, exigia 12 clipes do visual bloqueado."""
    def _pv(self): return [e for e in G.pre_voice("E37", self.r, review=lambda e: {"status": "OK"}, verses=lambda v: None) if e.startswith(("MOTOR", "ARTE", "CLIPES"))]
    def test_plano_de_motor_passa(self): self.assertEqual(self._pv(), [])
    def test_sem_plano_pede_o_plano_e_nao_clipes(self):
        (self.r / "contracts/arte_E37.json").unlink(); e = self._pv(); self.assertEqual(len(e), 1); self.assertIn("ANTES da voz", e[0])
    def test_plano_ruim_bloqueia(self):
        p = json.loads((self.r / "contracts/arte_E37.json").read_text(encoding="utf8")); p["cenas"].pop("S12"); self.grava("contracts/arte_E37.json", p); self.assertTrue(any("mesmas cenas" in x for x in self._pv()))


class Registro(Base):
    def test_onde_parou(self):
        for k, est in (({"PREVIA": "failure"}, "PAROU_NA_PREVIA"), ({"MONTAGEM": "skipped", "AVISOS": "2"}, "PAROU_NOS_AVISOS"), ({"MONTAGEM": "failure"}, "PAROU_NA_MONTAGEM"), ({"CONFERENCIA": "failure"}, "PAROU_NA_CONFERENCIA"), ({}, "PRONTO_PARA_ASSISTIR")):
            L.registrar(self.env(**k), self.r); self.assertEqual(self.estado()["estado"], est); self.assertFalse(self.estado()["dono_aprovou"])
    def test_registro_guarda_montagem_e_motor_sorteados(self):
        q = self.r / "data/linha/E37.json"; d = json.loads(q.read_text(encoding="utf8")) if q.exists() else {}; m = {"nome": "mural", "ressorteio": {"saiu": "dossie", "motivo": "teste"}}
        q.parent.mkdir(parents=True, exist_ok=True); q.write_text(json.dumps({**d, "montagem": m, "motor": "fora_mesa"}), encoding="utf8"); L.registrar(self.env(), self.r)
        self.assertEqual((self.estado()["montagem"], self.estado()["motor"]), (m, "fora_mesa"))
    def test_guardar_exige_ok_do_dono_e_o_mesmo_video(self):
        e = {"EVENTO": "workflow_dispatch", "EP_ENTRADA": "E37"}; L.registrar(self.env(), self.r)
        self.assertEqual(L.guardar(e, self.r), 1); self.assertFalse(self.estado()["dono_aprovou"])
        L.registrar(self.env(MONTAGEM="failure"), self.r); self.assertEqual(L.guardar({**e, "DONO_APROVOU": "true"}, self.r), 1)
        L.registrar(self.env(), self.r); self.muda_plano(); self.assertEqual(L.guardar({**e, "DONO_APROVOU": "true"}, self.r), 1)
        L.registrar(self.env(), self.r); self.assertEqual(L.guardar({**e, "DONO_APROVOU": "true"}, self.r), 0); self.assertTrue(self.estado()["dono_aprovou"])


    def test_guardar_recusa_registro_que_aponta_para_outro_video(self):
        """DORES 35: a montagem conferida era outra e o registro ainda apontava para o video com o logo antigo."""
        e = {"EVENTO": "workflow_dispatch", "EP_ENTRADA": "E37", "DONO_APROVOU": "true"}; L.registrar(self.env(), self.r); d = self.estado(); d["run_id"] = "antiga"; self.grava("data/linha/E37.json", d)
        self.assertEqual(L.guardar(e, self.r), 1); self.assertFalse(self.estado()["dono_aprovou"])
    def test_todo_registro_real_aponta_para_o_video_conferido(self):
        self.assertEqual([f.stem for f in sorted((R / "data/linha").glob("E*.json")) if L.trocado(json.loads(f.read_text(encoding="utf8")))], [])


class Gatilhos(Base):
    def test_fim_da_voz_segue_so_se_gerou_e_se_ainda_nao_ha_video(self):
        e = {"EVENTO": "workflow_run", "ORIGEM": "VNC voz do episodio (privado)"}
        self.grava("run/voice.json", {"episode": "E37", "mode": "check"}); self.assertIsNotNone(L.pedido(e, self.r)[1])
        self.grava("run/voice.json", {"episode": "E37", "mode": "generate"}); self.assertEqual(L.pedido(e, self.r), ("E37", None))
        L.registrar(self.env(), self.r); self.assertIn("pronto", L.pedido(e, self.r)[1])
    def test_episodio_invalido(self):
        for x in ("", "E1", "E37; rm -rf /", "../E37"): self.assertIsNone(L.pedido({"EVENTO": "workflow_dispatch", "EP_ENTRADA": x}, self.r)[0])


class Pacote(unittest.TestCase):
    def test_leva_regras_vigentes_roteiro_e_o_que_nao_repetir(self):
        for ep, m in (("E37", "fora_mesa"), ("E36", "dores_luz"), ("E38", "historias_pintura")):
            t = L.pacote(ep); self.assertIn((R / f"motores/{m}/INSTRUCOES.md").read_text(encoding="utf8"), t); self.assertIn((R / f"motores/{m}/MEMORIA.md").read_text(encoding="utf8"), t)
            self.assertIn((R / "motores/README.md").read_text(encoding="utf8"), t); self.assertIn("S12", t); self.assertIn("NAO VERIFICADO", t)


class Conferencia(unittest.TestCase):
    BOM = {"dur": 66.0, "codec": "h264", "pix": "yuv420p", "tam": [1080, 1920], "fps": 30, "audio": "aac", "preto": [], "parado": []}
    LEG = [(0.1, 2, ["a", "b"]), (2, 4, ["c"])]
    def test_bom_passa_e_defeitos_reprovam(self):
        self.assertEqual(C.avaliar(self.BOM, self.LEG), ([], []))
        for k, v in (("tam", [720, 1280]), ("audio", None), ("dur", 30), ("preto", [[20, 21]]), ("pix", "yuv444p")): self.assertTrue(C.avaliar({**self.BOM, k: v}, self.LEG)[0], k)
        for l in ([], [(0, 2, ["a", "b", "c"])], [(0, 3, ["a"]), (1, 4, ["b"])], [(0, 99, ["a"])]): self.assertTrue(C.avaliar(self.BOM, l)[0])
        self.assertEqual(C.avaliar({**self.BOM, "parado": [12.0]}, self.LEG)[0], [])


class Modelo(unittest.TestCase):
    def test_falha_passageira_nao_derruba_e_falha_fixa_aparece(self):
        import sys, types; from unittest import mock
        n = []
        def criar(t, **k):
            n.append(t)
            if len(n) < 3: raise OSError("429")
            return "ok"
        def ruim(t, **k): raise OSError("429")
        with mock.patch.dict(sys.modules, {"faster_whisper": types.SimpleNamespace(WhisperModel=criar)}): self.assertEqual(AL._whisper("small", (0, 0, 0)), "ok")
        with mock.patch.dict(sys.modules, {"faster_whisper": types.SimpleNamespace(WhisperModel=ruim)}):
            with self.assertRaises(OSError): AL._whisper("small", (0, 0, 0))
