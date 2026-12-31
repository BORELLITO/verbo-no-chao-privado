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
        r = self.raiz("data", "episodes", "contracts"); (r / "contracts/som_E72.json").unlink(missing_ok=True)   # desde 31/12 o E72 tem trilha composta; aqui vale o caminho da trilha registrada
        c = ler("episodes/E72.json"); self.assertEqual(P.music_check("E72", c, r), [])
        c["music_page"] = ler("episodes/E71.json")["music_page"]; self.assertTrue([x for x in P.music_check("E72", c, r) if "nao e a registrada" in x])

    def test_capa_diferente_da_hospedada_nao_posta(self):
        r = self.raiz("data", "episodes", "publicacao", "contracts", "assets/voice"); self.assertFalse([x for x in V.conteudo("E72", r) if "capa" in x])
        (r / "publicacao/capas_arte/E72.jpg").write_bytes(b"outra"); self.assertTrue([x for x in V.conteudo("E72", r) if "capa do repo" in x])

    def test_painel_conta_so_trilha_que_serve(self):
        self.assertFalse(TR.serve({"medida": {"nota": 100, "buraco_db": -30}}))

    # segunda revisao: cada caso exige o MOTIVO certo, nao qualquer erro
    def muda(self, f, mut): d = json.loads(f.read_text(encoding="utf8")); mut(d); f.write_text(json.dumps(d, ensure_ascii=False), encoding="utf8")

    def test_montagem_isolada_das_outras_travas(self):
        def e(m):
            p = ler("contracts/arte_E72.json"); [c.pop(k, None) for c in p["cenas"].values() for k in ("cortina", "cenario")]
            p.pop("montagem"); p.update({"montagem": m} if m else {}); return " ".join(T.comparar(p, T.anteriores(p, R)))
        self.assertIn("obrigatoria e sorteada", e(None)); self.assertIn("sorte", e("galeria"))

    def test_mesma_pintura_duas_vezes_e_museu_sem_licenca_vista(self):
        p = ler("contracts/arte_E72.json"); k = next(iter(p["obras"])); p["obras"]["copia"] = dict(p["obras"][k]); self.assertIn("duas vezes no plano", " ".join(T.completo(p)))
        p = ler("contracts/arte_E72.json"); p["episode"] = "E73"; p["obras"][k]["url"] = "https://museu.org/x.jpg"; self.assertIn("licenca_vista", " ".join(T.validar(p)))
        p["obras"][k]["licenca_vista"] = "https://museu.org/x 27/12/2026"; self.assertNotIn("licenca_vista", " ".join(T.validar(p)))

    def test_pintura_repetida_barra_antes_da_voz(self):
        p = ler("contracts/arte_E72.json"); c = ler("episodes/E72.json"); self.assertEqual(G.check_motor(p, c, R), [])
        k = next(iter(p["obras"])); p["obras"][k] = dict(next(iter(ler("contracts/arte_E34.json")["obras"].values()))); self.assertIn("obra repetida", " ".join(G.check_motor(p, c, R)))

    def test_trilha_de_outro_quadro(self):
        c = ler("episodes/E72.json"); b = ler("contracts/vnc_trilhas_v1.json")["faixas"]; c["music_page"] = TR.PAG % next(s for s, f in b.items() if f["quadro"] == "FORA")
        self.assertIn("trilha e do quadro FORA", " ".join(P.trilha_do_quadro("E72", c, R)))

    def test_um_video_por_dia_e_registro_so_da_grade(self):
        import datetime as dt
        # usa sempre o proximo video ainda nao postado: o teste nao vence quando a grade anda
        r = self.raiz("data"); g = json.loads((r / "data/grade_atual.json").read_text(encoding="utf8"))["itens"]; post = V.feitos(r)
        n = next((i for i, x in enumerate(g[:-1]) if not V.completo(x["id"], post)), None)
        if n is None: self.skipTest("grade inteira ja postada")
        ag = dt.datetime.fromisoformat(g[n]["quando"]); self.assertNotIn("mesmo dia", " ".join(V.vez(g[n]["id"], ag, r)))
        self.muda(r / "data/grade_atual.json", lambda d: d["itens"][n + 1].update(quando=d["itens"][n]["quando"][:10] + "T11:00:00-03:00"))
        self.assertIn("mesmo dia", " ".join(V.vez(g[n]["id"], ag, r)))
        with self.assertRaisesRegex(V.Trava, "fora da grade"): V.registrar("E72", "youtube", "publicado", "https://x", root=r)

    def test_posta_so_o_que_foi_aprovado(self):
        r = self.raiz("data", "episodes", "publicacao", "contracts", "assets/voice"); self.assertEqual([x for x in V.conteudo("E39", r)], [])
        self.muda(r / "publicacao/midia_v1.json", lambda d: d["public_ids"].update(E40=d["public_ids"]["E39"])); self.assertIn("outro episodio", " ".join(V.conteudo("E40", r)))
        self.muda(r / "episodes/E39.json", lambda d: d["scenes"][2].update(text="outro")); self.assertIn("roteiro mudou", " ".join(V.conteudo("E39", r)))

    def test_entrada_da_voz_pelo_conector(self):
        import contextlib, io, os
        from agents import vnc_ingest_voice as I
        r = self.raiz("contracts", "episodes"); (r / "assets/voice").mkdir(parents=True); v = r / "assets/voice/E72.mp3"; v.write_bytes(b"aprovada")
        self.muda(r / "episodes/E72.json", lambda d: d.update(audio_sha256="PREENCHER")); aqui = os.getcwd(); b = io.StringIO(); os.chdir(r)
        try:
            with contextlib.redirect_stdout(b):
                self.assertEqual(I.main("E72"), 5); v.unlink(); self.muda(r / "contracts/vnc_voice_v1.json", lambda d: d.update(historias_autorizadas=[])); self.assertEqual(I.main("E72"), 5)
        finally: os.chdir(aqui)
        self.assertIn("voz ja existe", b.getvalue()); self.assertIn("sem autorizacao do dono", b.getvalue())

    # auditoria 360 (dono autorizou em 27/12 12:11)
    def test_sem_revisao_biblica_nao_posta(self):
        r = self.raiz("data", "episodes", "publicacao", "contracts", "assets/voice"); self.assertEqual(V.conteudo("E38", r), [])
        self.muda(r / "episodes/E38.json", lambda d: d["scenes"][6].update(text="Outra frase.")); self.assertIn("roteiro mudou depois da revisao", " ".join(V.conteudo("E38", r)))
        (r / "episodes/E39_revisao_independente.json").unlink(); self.assertIn("sem revisao biblica independente", " ".join(V.conteudo("E39", r)))

    def test_video_fora_do_log_e_so_nomes_conhecidos_saem_do_pacote(self):
        import io, zipfile
        from tools import vnc_extrair_log as X
        self.assertNotIn("VNC_MASTER_B64", (R / "agents/vnc_master_build.py").read_text(encoding="utf8"))
        b = io.BytesIO()
        with zipfile.ZipFile(b, "w") as z: z.writestr("master.mp4", "v"); z.writestr("../capa.jpg", "x"); z.writestr("intruso.sh", "x")
        with tempfile.TemporaryDirectory() as d: self.assertEqual(X.do_zip(b.getvalue(), d), ["video.mp4"]); self.assertEqual([p.name for p in Path(d).iterdir()], ["video.mp4"])

    def test_versoes_unicas_em_todo_workflow_em_uso(self):
        import re
        fixas = dict(l.split("==") for l in (R / "contracts/pip_versoes.txt").read_text(encoding="utf8").splitlines() if l and l[0] != "#"); self.assertGreaterEqual({k.lower() for k in fixas}, {"pillow", "rembg", "numpy", "playwright", "faster-whisper", "torch", "transformers"})
        for w in ("arte", "linha", "tests", "drive", "media", "curate", "qa-lab", "voice"):
            t = (R / f".github/workflows/vnc-{w}.yml").read_text(encoding="utf8"); self.assertIn("PIP_CONSTRAINT: ${{ github.workspace }}/contracts/pip_versoes.txt", t, w)
            self.assertEqual(re.findall(r"pip install[^\n]*==", t), [], w)   # versao so no arquivo unico


if __name__ == "__main__": unittest.main()


def test_torch_com_versoes_fixas_tem_pypi_junto():
    """27/12: com PIP_CONSTRAINT, o servidor do torch nao tem as dependencias nas versoes fixadas e a curadoria parou (ResolutionImpossible).
    No vnc-arte elas ja chegam instaladas pelo rembg; nos outros o PyPI precisa estar junto."""
    import pathlib
    for f in (pathlib.Path(__file__).parents[1] / ".github/workflows").glob("*.yml"):
        t = f.read_text(encoding="utf8")
        if "PIP_CONSTRAINT" not in t or f.name == "vnc-arte.yml": continue
        for l in t.splitlines():
            if "download.pytorch.org" in l: assert "--extra-index-url https://pypi.org/simple" in l, f"{f.name}: {l.strip()[:120]}"
