import datetime as dt, json, shutil, tempfile, unittest
from pathlib import Path
from agents import vnc_facebook as F
from tools import vnc_postar as P
R = P.R


class Postar(unittest.TestCase):
    def setUp(self):
        self.r = Path(tempfile.mkdtemp())
        for d in ("data", "episodes", "publicacao", "run"): (self.r / d).mkdir()
        for p in ("data/grade_atual.json", "publicacao/midia_v1.json"): shutil.copy(R / p, self.r / p)
        for d in ("data/linha", "publicacao/capas_arte"): shutil.copytree(R / d, self.r / d)
        (self.r / "assets").mkdir(); (self.r / "contracts").symlink_to(R / "contracts"); (self.r / "assets/voice").symlink_to(R / "assets/voice"); [shutil.copy(R / f"episodes/{x['id']}_revisao_independente.json", self.r / "episodes") for x in P.grade(R)["itens"]]   # so leitura
        g = P.grade(R); self.I = g["itens"]
        for x in self.I: x.pop("postado", None); shutil.copy(R / f"episodes/{x['id']}.json", self.r / "episodes")
        g.update(postagem_liberada_pelo_dono=False, meta_liberada_pelo_dono=False, via="", liberacao={"frase": None, "quando": None}); self.g = g; self.salva(); self.a = self.I[0]["id"]; self.h = dt.datetime.fromisoformat(self.I[0]["quando"])
    def salva(self): P.gravar(self.r / "data/grade_atual.json", self.g)
    def abre(self, meta=True): self.g.update(postagem_liberada_pelo_dono=True, meta_liberada_pelo_dono=meta, liberacao={"frase": "teste", "quando": "teste"}); self.salva()
    def arm(self, ep=None, h=None): return P.armar(ep or self.a, h or self.h, self.r)
    def test_fechada_nao_arma_nem_registra(self):
        self.assertRaisesRegex(P.Trava, "SUSPENSA", self.arm); self.assertRaises(P.Trava, P.registrar, self.a, "youtube", "publicado", "https://x", self.r); self.assertEqual(list((self.r / "run").iterdir()), [])
    def test_frase_vazia_ou_meta_parada_continua_fechada(self):
        self.abre(meta=False); self.assertRaisesRegex(P.Trava, "META", self.arm); self.abre(); self.g["liberacao"]["frase"] = " "; self.salva(); self.assertRaisesRegex(P.Trava, "SUSPENSA", self.arm)
    def test_os_21_videos_tem_conteudo_pronto(self):
        for x in self.I: self.assertEqual(P.conteudo(x["id"], self.r), [], x)
    def test_legenda_sem_convite_nao_passa(self):
        ep = self.I[1]["id"]; f = self.r / f"episodes/{ep}.json"; c = json.loads(f.read_text()); c["posting"].pop("convite_redes"); P.gravar(f, c); self.assertIn("convite", " ".join(P.conteudo(ep, self.r)))
    def test_na_grade_mas_depois_da_liberacao_nao_posta(self):   # dono, 31/12/2026: a grade cresceu, a liberacao nao
        self.abre(); self.g["liberada_ate"] = "2027-01-14"; self.salva(); x = next(i for i in self.I if i["quando"][:10] == "2027-01-15"); h = dt.datetime.fromisoformat(x["quando"])
        self.assertIn("NAO LIBERADA", " ".join(P.vez(x["id"], h, self.r))); self.assertRaisesRegex(P.Trava, "NAO LIBERADA", P.registrar, x["id"], "youtube", "publicado", "https://x", self.r)
        y = next(i for i in self.I if i["quando"][:10] == "2027-01-14"); self.assertNotIn("NAO LIBERADA", " ".join(P.vez(y["id"], h, self.r)))
    def test_ordem_e_horario(self):
        self.abre(); self.assertRaisesRegex(P.Trava, "fora de ordem", self.arm, self.I[1]["id"]); self.assertRaisesRegex(P.Trava, "cedo", self.arm, None, self.h - dt.timedelta(hours=2)); self.assertRaisesRegex(P.Trava, "passou", self.arm, None, self.h + dt.timedelta(hours=2)); self.assertEqual(self.arm(), ["facebook", "instagram"])
    def test_so_conta_postado_com_as_4_e_nao_repete(self):
        self.abre(); reg = lambda r, e="publicado", l="https://x/1": P.registrar(self.a, r, e, l, self.r)
        for r in P.REDES[:3]: reg(r)
        self.assertEqual(P.proximo(P.grade(self.r), P.feitos(self.r))["id"], self.a); self.assertEqual(self.arm(), ["facebook"])
        self.assertRaises(P.Trava, reg, "facebook", "publicado", None); reg("facebook", "nao_verificado", None); self.assertRaisesRegex(P.Trava, "NAO VERIFICADA", self.arm); reg("facebook")
        self.assertRaisesRegex(P.Trava, "nao repetir", self.arm); self.assertTrue(P.grade(self.r)["itens"][0]["postado"]); self.assertRaisesRegex(P.Trava, "duplicidade", reg, "tiktok", "publicado", "https://x/2")
    def test_ensaio_aceita_hora_sem_fuso(self): self.assertIn(P.main(["ensaio", "--em", "2026-12-29T19:05"]), (0, 1))   # antes quebrava com erro de programa
    def test_ensaio_nunca_escreve_no_repo_e_gatilho_sai_desligado(self):
        s = Path(tempfile.mkdtemp()); e, t, p = P.ensaio(self.a, self.h, s, self.r); self.assertEqual(e, []); self.assertEqual(len(t), 2); self.assertEqual(list((self.r / "run").iterdir()), [])
        for v in json.loads((s / f"{self.a}_gatilhos_NAO_ENVIADOS.json").read_text()).values(): self.assertFalse(v["liberado_pelo_dono"]); self.assertTrue(v["dry_run"])
        self.assertRaises(P.Trava, P.ensaio, self.a, self.h, self.r / "x", self.r)


class FacebookNaHora(unittest.TestCase):
    T = dt.datetime(2026, 12, 28, 16, 2, tzinfo=dt.timezone.utc)
    def roda(self, cfg, reels=(), ini=-600):
        import os
        ch, t = [], [self.T + dt.timedelta(seconds=ini)]; os.environ.setdefault("CLOUDINARY_CLOUD_NAME", "x")
        def call(m, p, tok, params=None, opener=None, **k):
            ch.append((m, p, params or {})); return {"data": [{"id": F.PAGE_ID, "name": "p", "access_token": "t"}]} if p == "me/accounts" else {"data": list(reels)} if m == "GET" else {"video_id": "1", "upload_url": "https://u"}
        o, F._call = F._call, call
        try: return F.publicar("t", {"episodio": "E52", "publicar_em": "2026-12-28T16:02:00Z", "liberado_pelo_dono": True, **cfg}, sleep=lambda s: t.__setitem__(0, t[0] + dt.timedelta(seconds=s)), agora=lambda: t[0]), ch, t[0]
        finally: F._call = o
    def test_publica_na_hora_sem_agendar(self):
        _, ch, t = self.roda({}); fim = ch[-1][2]; self.assertEqual(fim["video_state"], "PUBLISHED"); self.assertNotIn("scheduled_publish_time", fim); self.assertGreaterEqual(t, self.T)
    def test_trava_ensaio_repetido_e_atraso(self):
        self.assertRaises(F.FBError, self.roda, {"liberado_pelo_dono": False}); self.assertEqual(self.roda({"dry_run": True})[1], [])
        self.assertRaisesRegex(F.FBError, "ja existe", self.roda, {}, [{"description": F.legenda("E52")[0]}]); self.assertRaises(F.FBError, self.roda, {}, (), 3600); self.assertRaises(F.FBError, self.roda, {}, (), -7200)


if __name__ == "__main__": unittest.main()
