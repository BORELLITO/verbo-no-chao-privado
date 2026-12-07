import json, unittest, urllib.error
from agents import vnc_bank as B
from agents import vnc_sources as S
from agents import vnc_gates as G


def pagina(ids):
    return "".join(f'<a href="/free-stock-video/clip-{i}/">x</a><video src="https://assets.mixkit.co/videos/{i}/{i}-360.mp4"></video>' for i in ids)


def http(code):
    return urllib.error.HTTPError("u", code, "x", {}, None)


class Banco(unittest.TestCase):
    def test_mede_livres_paginacao_e_para_sem_novos(self):
        chamadas = []

        def get(url, binary=False):
            chamadas.append(url)
            if "page=2" in url:
                return pagina([3, 4])
            if "page=3" in url:
                return pagina([3, 4])   # repetida: sem ids novos -> para
            return pagina([1, 2, 3])
        r = B.medir_mixkit(["fog"], get, {"2", "4"}, sleep=lambda s: None)["fog"]
        self.assertEqual((r["status"], r["total"], r["livres"], r["usados"]), ("ok", 4, 2, 2))
        self.assertEqual(len(chamadas), 3)

    def test_ids_guardados_e_estoque_recalculado_sem_rede(self):
        r = B.medir_mixkit(["fog"], lambda u, b=False: pagina([1, 2, 3]) if "page" not in u else pagina([]), set(), sleep=lambda s: None)["fog"]
        self.assertEqual(r["ids"], ["1", "2", "3"])
        self.assertEqual(B.recalcular(r, {"1", "2"})["livres"], 1)
        medido = {"mixkit": {"fog": r}}
        self.assertEqual(B.sugestoes(["fog"], medido, {"fog": ["fog"]}, usados_mk={"1", "2"}), [])        # 1 livre < 3: sai da sugestao hoje
        self.assertEqual(B.sugestoes(["fog"], medido, {"fog": ["fog"]}, usados_mk=set()), ["fog"])

    def test_reaproveita_so_medida_ok_recente(self):
        import time as T
        agora = T.time(); iso = T.strftime("%Y-%m-%dT%H:%M:%SZ", T.gmtime(agora - 3600))
        prev = {"gerado_em": iso, "mixkit": {"a": {"status": "ok", "ids": ["1", "2"]}, "b": {"status": "erro:429", "total": 0}, "c": {"status": "nao_medida_tempo"}, "d": {"status": "ok"}}}
        r = B.reaproveitar(prev, {"1"}, agora=agora)
        self.assertEqual(list(r), ["a"]); self.assertEqual(r["a"]["livres"], 1)
        velho = dict(prev, gerado_em=T.strftime("%Y-%m-%dT%H:%M:%SZ", T.gmtime(agora - 9 * 86400)))
        self.assertEqual(B.reaproveitar(velho, set(), agora=agora), {})

    def test_tags_vazias_so_da_medicao_recente(self):
        import time as T
        agora = T.time(); iso = lambda d: T.strftime("%Y-%m-%dT%H:%M:%SZ", T.gmtime(agora - d))
        med = {"gerado_em": iso(3600), "mixkit": {"a": {"status": "vazia"}, "b": {"status": "ok"}, "c": {"status": "erro:429"}}}
        self.assertEqual(B.tags_vazias(med, agora), {"a"})
        self.assertEqual(B.tags_vazias(dict(med, gerado_em=iso(20 * 86400)), agora), set())
        self.assertEqual(B.tags_vazias({}, agora), set())

    def test_curate_pula_tag_vazia_e_usa_sugestoes(self):
        src = open("agents/vnc_curate.py", encoding="utf8").read()
        self.assertIn("BK.tags_vazias(BK.carregar_medido())", src); self.assertIn("VNC_CURATE_SUGESTAO_BANCO", src); self.assertIn("usados_mk=BK.usados(reg)[0]", src)

    def test_tag_inexistente_falha_cedo(self):
        chamadas = []

        def get(url, binary=False):
            chamadas.append(url); raise http(404)
        r = B.medir_mixkit(["nao-existe"], get, set(), sleep=lambda s: None, max_paginas=3)["nao-existe"]
        self.assertEqual(r["status"], "inexistente"); self.assertEqual(len(chamadas), 1)

    def test_limite_de_tempo_marca_nao_medida(self):
        r = B.medir_mixkit(["a"], lambda u, b=False: pagina([1]), set(), sleep=lambda s: None, limite_s=-1)
        self.assertEqual(r["a"]["status"], "nao_medida_tempo")

    def test_wikimedia_conta_so_cc0_e_largura(self):
        j = {"query": {"pages": {"1": {"pageid": 1, "title": "File:Rio.webm", "imageinfo": [{"url": "https://u/a.webm", "width": 1920, "size": 1000, "extmetadata": {"LicenseShortName": {"value": "CC0"}}}]},
                                 "2": {"pageid": 2, "title": "File:Mar.webm", "imageinfo": [{"url": "https://u/b.webm", "width": 1920, "size": 1000, "extmetadata": {"LicenseShortName": {"value": "CC BY 4.0"}}}]},
                                 "3": {"pageid": 3, "title": "File:Pequeno.webm", "imageinfo": [{"url": "https://u/c.webm", "width": 640, "size": 1000, "extmetadata": {"LicenseShortName": {"value": "CC0"}}}]}}}}
        r = B.medir_wikimedia(["river"], lambda u, b=False: json.dumps(j), {"commons-1"}, sleep=lambda s: None)["river"]
        self.assertEqual((r["total"], r["livres"]), (1, 0))

    def test_sugestoes_so_tags_medidas_com_livres(self):
        medido = {"mixkit": {"fog": {"status": "ok", "livres": 9}, "mist": {"status": "ok", "livres": 1}, "foggy": {"status": "inexistente", "livres": 0}, "clouds": {"status": "ok", "livres": 5}}}
        mapa = {"fog": ["fog", "mist", "foggy", "clouds"]}
        self.assertEqual(B.sugestoes(["foggy mountains", "fog horizon"], medido, mapa), ["fog", "clouds"])
        self.assertEqual(B.sugestoes(["fog"], medido, mapa, ja={"fog"}), ["clouds"])
        self.assertEqual(B.sugestoes(["fog"], {}, mapa), [])   # sem medicao: nada muda
        self.assertEqual(B.sugestoes(["river"], medido, mapa), [])

    def test_mapa_do_contrato_e_consistente(self):
        f = json.loads(B.FONTES.read_text(encoding="utf8"))
        todas = set(f["mixkit_tags_oficiais"]) | set(f["mixkit_tags_candidatas"])
        for chave, tags in f["mapa_temas"].items():
            for t in tags:
                self.assertIn(t, todas, f"{chave}->{t} nao esta nas tags a medir")
        self.assertTrue(set(f["mixkit_tags_oficiais"]).isdisjoint(f["mixkit_tags_candidatas"]))

    def test_fontes_candidatas_todas_bloqueadas(self):
        f = json.loads(B.FONTES.read_text(encoding="utf8"))
        self.assertEqual(B.candidatas_ativas(f), [])
        for n, e in f["candidatas"].items():
            ok, motivos = B.candidata_liberada(e)
            self.assertFalse(ok, n); self.assertTrue(motivos)
        self.assertEqual(S.enabled({}), ["mixkit", "wikimedia", "nasa"])   # candidata nunca entra pela porta dos fundos

    def test_trava_exige_prova_oficial_completa(self):
        prova = {"licenca_url": "https://lifeofvids.com/license/", "lida_em": "2026-12-08", "uso_comercial": True, "atribuicao_exigida": False, "rendimento_livres": 40, "trava_por_clipe": True, "liberado_pelo_dono": True}
        e = {"dominio": "lifeofvids.com", "prova": prova}
        self.assertEqual(B.candidata_liberada(e), (True, []))
        for k, v in [("licenca_url", "https://blog.exemplo.com/lifeofvids"), ("lida_em", ""), ("uso_comercial", None), ("atribuicao_exigida", True), ("rendimento_livres", 10), ("trava_por_clipe", False), ("liberado_pelo_dono", False)]:
            self.assertFalse(B.candidata_liberada({"dominio": "lifeofvids.com", "prova": dict(prova, **{k: v})})[0], k)
        self.assertFalse(B.candidata_liberada({"dominio": "lifeofvids.com", "prova": dict(prova, licenca_url="https://evil-lifeofvids.com/x")})[0])

    def test_gate_aceita_bank_so_com_dry_run(self):
        import tempfile, pathlib
        for dry, esperado in [(True, []), (False, ["curate.json: probe exige dry_run=true"])]:
            with tempfile.TemporaryDirectory() as d:
                r = pathlib.Path(d); (r / "run").mkdir()
                (r / "run" / "curate.json").write_text(json.dumps({"episode": "E21", "mode": "bank", "dry_run": dry, "nonce": "t"}))
                self.assertEqual([e for e in G.check_curate_config(r) if "probe" in e or "mode" in e], esperado)

    def test_termos_dos_episodios_le_queries(self):
        c = B.termos_dos_episodios()
        self.assertGreater(len(c), 50)
        self.assertTrue(all(k == B.slug(k) for k in c))


if __name__ == "__main__":
    unittest.main()
