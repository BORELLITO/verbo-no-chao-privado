"""Prompt Master V3 (24/12/2026): entrada unica, retomada, versoes, tentativas, cor automatica, escuta e ficha. Cada trava provada com a falha de verdade, numa copia."""
import datetime, json, shutil, tempfile, unittest
from pathlib import Path
from agents import vnc_naming as N
from tools import vnc_cores as C, vnc_ficha as F, vnc_linha as L, vnc_ouvir as O, vnc_producao as P
R = Path(__file__).resolve().parents[1]; TP = json.loads((R / "contracts/tempos_E37.json").read_text(encoding="utf8")); T0 = datetime.datetime(2026, 12, 24, 20, 0, tzinfo=datetime.timezone.utc)


class Copia(unittest.TestCase):
    def setUp(self):
        t = tempfile.TemporaryDirectory(); self.addCleanup(t.cleanup); self.r = Path(t.name)
        for d in ("episodes", "contracts", "data/linha"): shutil.copytree(R / d, self.r / d)
        shutil.copy(R / "data/pautas.json", self.r / "data"); (self.r / "assets/voice").mkdir(parents=True); shutil.copy(R / "assets/voice/E37.mp3", self.r / "assets/voice"); (self.r / "run").mkdir()
        for m in ("nucleo", "fora_mesa", "dores_luz", "historias_pintura"): (self.r / f"motores/{m}").mkdir(parents=True); shutil.copy(R / f"motores/{m}/trava.json", self.r / f"motores/{m}")
        shutil.copy(R / "motores/fora_mesa/paletas.json", self.r / "motores/fora_mesa"); (self.r / "data/linha/E37.json").unlink(); (self.r / "data/linha/previas/E37.json").unlink(missing_ok=True)   # uma previa avulsa de verdade nao pode mudar o teste
        for f in (self.r / "data/linha").glob("E*.json"):   # uma producao real aberta nao pode derrubar os testes
            if json.loads(f.read_text(encoding="utf8")).get("estado") in ("EM_CRIACAO", "CANCELADA"): f.unlink()
    def json(self, p, f=None):
        d = json.loads((self.r / p).read_text(encoding="utf8"))
        if f: f(d); (self.r / p).write_text(json.dumps(d, ensure_ascii=False), encoding="utf8")
        return d
    def reg(self, modo="completo", run="1", quando=T0, **k): L.registrar({"EPISODIO": "E37", "GITHUB_RUN_ID": run, "MODO": modo, "PREVIA": "success", "AVISOS": "0", "MONTAGEM": "success", "CONFERENCIA": "success", "CAPA": "skipped", **k}, self.r, quando); return L.registro("E37", self.r)
    def modo(self, h=1, **k): return L.modo("E37", self.r, T0 + datetime.timedelta(hours=h), **k)[0]


class Retomada(Copia):   # T03 e T06
    def test_pronto_nao_roda_de_novo_e_refazer_roda(self): self.reg(); self.assertEqual((self.modo(), self.modo(refazer=True)), ("nada", "completo"))
    def test_interrompida_depois_da_previa_aprovada_segue_dali(self):
        g = self.reg(MONTAGEM="cancelled", CONFERENCIA="skipped"); self.assertEqual((g["estado"], g["tentativas"], self.modo()), ("INTERROMPIDA", 0, "sem_previa"))
    def test_interrompida_depois_da_montagem_so_confere(self): self.reg(CONFERENCIA="cancelled"); self.assertEqual(self.modo(), "so_conferencia"); self.assertEqual(self.modo(h=90), "sem_previa")   # artefato do GitHub vence
    def test_so_a_capa_mudou_preserva_o_video(self):
        self.reg(); self.json("contracts/arte_E37.json", lambda d: d["capa_motor"].update(x=120)); self.assertEqual(L.modo("E37", self.r, T0)[:2], ("so_capa", "1")); self.assertEqual(self.modo(h=90), "completo")
        g = self.reg("so_capa", "2", PREVIA="skipped", MONTAGEM="skipped", CAPA="success"); self.assertEqual((g["estado"], g["run_id"], self.modo()), ("PRONTO_PARA_ASSISTIR", "2", "nada"))
    def test_postagem_mudou_nada_cai(self): self.reg(); self.json("episodes/E37.json", lambda d: d["posting"].update(hook="Outro gancho")); self.assertEqual(self.modo(), "nada")
    def test_roteiro_voz_ou_plano_mudou_derruba_tudo(self):
        for f in (lambda: self.json("episodes/E37.json", lambda d: d["scenes"][0].update(text="Outra frase.")), lambda: (self.r / "assets/voice/E37.mp3").open("ab").write(b"x"), lambda: self.json("contracts/arte_E37.json", lambda d: d.update(paleta="cafe"))): self.reg(); f(); self.assertEqual(self.modo(), "completo")
    def test_aprovacao_antiga_nao_vale_para_versao_nova(self):
        self.reg(); self.json("episodes/E37.json", lambda d: d["scenes"][0].update(text="Outra frase.")); self.assertEqual(L.guardar({"EVENTO": "workflow_dispatch", "EP_ENTRADA": "E37", "DONO_APROVOU": "true"}, self.r), 1)
    def test_registro_guarda_versoes_e_historico(self): self.reg(); g = self.reg(run="2"); self.assertEqual(g["versoes"]["fora_mesa"], json.loads((R / "motores/fora_mesa/trava.json").read_text())["versao"]); self.assertEqual(g["historico"][0]["run_id"], "1")


class Tentativas(Copia):
    def test_mesmo_defeito_bloqueia_na_terceira_e_versao_nova_nao_zera(self):
        for i, est in ((1, "PAROU_NOS_AVISOS"), (2, "PAROU_NOS_AVISOS"), (3, "BLOQUEADO")):
            self.json("contracts/arte_E37.json", lambda d: d["capa_motor"].update(x=100 + i)); g = self.reg(AVISOS="2", MONTAGEM="skipped", CONFERENCIA="skipped"); self.assertEqual((g["estado"], g["tentativas"]), (est, i))
        self.assertEqual((self.modo(), self.modo(refazer=True)), ("nada", "completo"))
    def test_defeito_diferente_recomeca_a_conta(self): self.reg(AVISOS="2", MONTAGEM="skipped", CONFERENCIA="skipped"); self.assertEqual(self.reg(MONTAGEM="failure", CONFERENCIA="skipped")["tentativas"], 1)
    def test_falha_nunca_vira_aprovacao(self):   # T07
        for k in ({"PREVIA": "failure", "MONTAGEM": "skipped", "CONFERENCIA": "skipped"}, {"MONTAGEM": "failure", "CONFERENCIA": "skipped"}, {"CONFERENCIA": "failure"}, {"CONFERENCIA": "skipped"}, {"CONFERENCIA": ""}): self.assertNotEqual(self.reg(**k)["estado"], "PRONTO_PARA_ASSISTIR", k)


class Entrada(Copia):   # T01, T04 e T07
    def test_mesmo_pedido_devolve_a_mesma_producao(self):
        a = P.iniciar(self.r, pedido="x"); b = P.iniciar(self.r, pedido="x"); self.assertEqual((a[0], b[2][:15]), (b[0], "pedido repetido"))
    def test_um_por_vez(self): a = P.iniciar(self.r, pedido="x")[0]; self.assertEqual(P.iniciar(self.r, pedido="y")[0], a); P.cancelar(a, "teste", self.r); self.assertNotEqual(P.iniciar(self.r, pedido="z")[0], a)
    def test_tema_automatico_nao_repete_e_segue_o_banco(self):
        ep, g, _ = P.iniciar(self.r, quadro="FORA"); self.assertNotIn("DINHEIRO", g["cadastro"]["titulo"]); n = N.next_number("FORA", self.r); self.assertEqual(g["cadastro"]["numero"], n); self.assertEqual(L.nome(ep, self.r).split(" — ")[0], f"FORA DO CONTEXTO {n}")
    def test_tema_ja_usado_e_recusado(self):
        with self.assertRaisesRegex(SystemExit, "ja usado"): P.iniciar(self.r, quadro="FORA", tema="Tudo posso", referencia="Filipenses 4:13")
        with self.assertRaisesRegex(SystemExit, "ja usado"): P.iniciar(self.r, quadro="DORES", tema="Titulo novo", referencia="Salmos 23:4")
    def test_nonce_repetido_nao_roda(self):
        self.reg(NONCE="n1"); self.json_novo({"episodio": "E37", "nonce": "n1", "refazer": True}); self.assertIn("repetido", L.pedido({"EVENTO": "push"}, self.r)[1]); self.json_novo({"episodio": "E37", "nonce": "n2"}); self.assertIsNone(L.pedido({"EVENTO": "push"}, self.r)[1])
    def json_novo(self, d): (self.r / "run/linha.json").write_text(json.dumps(d))
    def test_cancelar_impede_disparo_e_retomar_volta_ao_ponto(self):
        self.reg(MONTAGEM="cancelled", CONFERENCIA="skipped"); P.cancelar("E37", "dono pediu", self.r); self.assertEqual(self.modo(), "nada"); P.retomar("E37", self.r); self.assertEqual(self.modo(), "sem_previa")
    def test_retomar_nao_abre_dois_e_cancelada_aparece_no_painel(self):
        a = P.iniciar(self.r, pedido="1")[0]; P.cancelar(a, "x", self.r); self.assertIn("CANCELADA", L.painel(a, self.r)); P.iniciar(self.r, pedido="2")
        with self.assertRaisesRegex(SystemExit, "um por vez"): P.retomar(a, self.r)
    def test_episodio_aberto_aparece_na_lista_e_o_pacote_explica(self):
        ep = P.iniciar(self.r)[0]; self.assertIn(ep, L.resumo(self.r))
        with self.assertRaisesRegex(SystemExit, "depois do cadastro"): L.pacote(ep, self.r)
    def test_refazer_so_a_previa_nao_monta_video(self): self.assertEqual(P.refazer("E37", "previa", self.r)["only"], "previa"); self.assertFalse((self.r / "run/linha.json").exists())
    def test_numero_reservado_e_pulado(self):
        n = N.next_number("HDB", self.r); self.json("data/pautas.json", lambda d: d["numeros_reservados"].update(HDB={str(n): "roteiro fora do cadastro"})); self.assertEqual(P.iniciar(self.r, quadro="HDB")[1]["cadastro"]["numero"], n + 1)
    def test_aprovado_nao_se_cancela(self):
        with self.assertRaises(SystemExit): P.cancelar("E32", "x", self.r)
    def test_arquivo_ausente_ou_invalido_para_com_motivo(self):   # T07
        (self.r / "assets/voice/E37.mp3").write_bytes(b"lixo"); self.assertIn("sha", next(e for e in L.etapas("E37", self.r) if e[0][0] == "5")[2]); (self.r / "assets/voice/E37.mp3").unlink(); self.assertEqual(L.preparo({"EVENTO": "workflow_dispatch", "EP_ENTRADA": "E37"}, self.r), 1)
    def test_iniciar_nao_toca_em_nada_alem_do_registro(self):
        ant = {f: f.read_bytes() for f in self.r.rglob("*") if f.is_file()}; ep = P.iniciar(self.r)[0]; self.assertEqual({f.name for f in self.r.rglob("*") if f.is_file() and ant.get(f) != f.read_bytes()}, {f"{ep}.json"})




class Cores(Copia):   # T08
    def test_catalogo_real(self): self.assertEqual(C.conferir(), []); self.assertGreaterEqual(len(C.paletas()), 10)
    def test_cor_quase_igual_reprova(self): self.json("motores/fora_mesa/paletas.json", lambda d: d.update(cafe={"mesa": [80, 52, 34], "escuro": True}, vinho={"mesa": [82, 50, 36], "escuro": True})); self.assertTrue(any("parecidas" in e for e in C.conferir(self.r)))
    def test_historico_vazio_e_preenchido(self):
        self.assertIn(C.escolher("E50", root=self.r, hist=[])["paleta"], C.paletas()); h = [("E49", "vinho"), ("E48", "papel")]
        for n in range(50, 90): self.assertNotIn(C.escolher(f"E{n}", root=self.r, hist=h)["paleta"], ("vinho", "papel"))
    def test_menos_usadas_tem_preferencia(self):
        h = [("E1", k) for k in ("grafite", "noite") for _ in range(4)][::-1]; c = [C.escolher(f"E{n}", ("tensao",), self.r, [("E49", "rosa"), ("E48", "papel"), *h])["paleta"] for n in range(50, 250)]; self.assertGreater(c.count("petroleo"), 5 * c.count("noite"))
    def test_uma_so_elegivel(self): self.assertEqual(C.escolher("E50", ("tristeza",), self.r, [])["paleta"], "nevoa")
    def test_elegivel_acabou_de_ser_usada_abre_com_justificativa(self): x = C.escolher("E50", ("tristeza",), self.r, [("E49", "nevoa")]); self.assertNotEqual(x["paleta"], "nevoa"); self.assertIn("abriu", x["justificativa"])
    def test_nenhuma_elegivel_vai_para_correcao(self):
        self.json("contracts/vnc_cores_v1.json", lambda d: d["atmosferas"].append("raiva"))
        with self.assertRaisesRegex(C.SemCor, "revisar"): C.escolher("E50", ("raiva",), self.r)
        with self.assertRaisesRegex(C.SemCor, "desconhecida"): C.escolher("E50", ("abacaxi",), self.r)
    def test_repeticao_justificada(self):
        self.json("motores/fora_mesa/paletas.json", lambda d: [d.pop(k) for k in list(d) if k not in ("vinho", "papel")]); self.assertIn("repeticao justificada", C.escolher("E50", (), self.r, [("E49", "vinho"), ("E48", "papel")])["justificativa"])
    def test_retomada_preserva_a_cor(self): ep, g, _ = P.iniciar(self.r, quadro="FORA", pedido="c"); self.assertEqual(P.iniciar(self.r, pedido="c")[1]["cor"], g["cor"]); self.assertEqual(P.retomar(ep, self.r)[0], "criar"); self.assertEqual(L.registro(ep, self.r)["cor"], g["cor"])
    def test_producao_simultanea_reserva_a_cor(self): ep, g, _ = P.iniciar(self.r, quadro="FORA"); self.assertIn((ep, g["cor"]["paleta"]), C.historico("E77", self.r)); self.assertNotEqual(C.escolher("E77", root=self.r)["paleta"], g["cor"]["paleta"])
    def test_cancelada_nao_conta(self): ep, g, _ = P.iniciar(self.r, quadro="FORA"); P.cancelar(ep, "x", self.r); self.assertNotIn(ep, dict(C.historico("", self.r)))
    def test_plano_com_outra_cor_nao_passa_na_retomada(self): self.reg(); self.json("data/linha/E37.json", lambda d: d.update(cor={"paleta": "cafe"}, estado="INTERROMPIDA")); self.assertEqual(L.preparo({"EVENTO": "workflow_dispatch", "EP_ENTRADA": "E37", "REFAZER": "true"}, self.r), 1)


class Escuta(unittest.TestCase):   # T05: fala omitida e legenda fora do tempo
    WS = [{"text": w["t"], "scene": w["cena"], "start": w["ini"], "end": w["fim"]} for w in TP["palavras"]]
    LEG = [(TP["palavras"][l["i0"]]["ini"] - .07, TP["palavras"][l["i1"] - 1]["fim"], [" ".join(w["t"] for w in TP["palavras"][l["i0"]:l["i1"]])]) for l in TP["legendas"]]
    def test_bom_passa(self): self.assertEqual(O.avaliar(self.WS, self.LEG)[0], [])
    def test_palavra_solta_nao_ouvida_nao_reprova(self): self.assertEqual(O.avaliar([{**w, "start": None} if i in (9, 40, 80) else w for i, w in enumerate(self.WS)], self.LEG)[0], [])
    def test_fala_omitida(self): e, m = O.avaliar([{**w, "start": None} if 30 <= i < 38 else w for i, w in enumerate(self.WS)], self.LEG); self.assertIn("omitida", e[0]); self.assertEqual(m["maior_omissao"], 8)
    def test_legenda_atrasada_adiantada_e_so_um_trecho(self):
        for d in (1.2, -1.2): self.assertTrue(any("fora do tempo" in x for x in O.avaliar(self.WS, [(a + d, b + d, t) for a, b, t in self.LEG])[0]))
        self.assertTrue(any("fora do tempo" in x for x in O.avaliar(self.WS, [(a + (1.5 if i > 20 else 0), b, t) for i, (a, b, t) in enumerate(self.LEG)])[0]))
    def test_legenda_com_texto_trocado_ou_faltando(self): self.assertTrue(O.avaliar(self.WS, [(a, b, ["outra coisa"]) if i == 3 else (a, b, t) for i, (a, b, t) in enumerate(self.LEG)])[0]); self.assertTrue(O.avaliar(self.WS, self.LEG[:-3])[0])


class Ficha(unittest.TestCase):
    def test_tres_motores_com_linha_do_tempo_fechada(self):
        for ep in ("E36", "E37", "E38"):
            f = F.ficha(ep, json.loads((R / f"contracts/tempos_{ep}.json").read_text(encoding="utf8"))); self.assertEqual(F.conferir(f), []); self.assertEqual(len(f["cenas"]), 12); self.assertTrue(all(c["camera"] and (c["obras"] or c["eventos"]) for c in f["cenas"]), ep); self.assertIn("S12", F.md(f))
    def test_buraco_e_evento_fora_aparecem(self):
        f = F.ficha("E37", json.loads((R / "contracts/tempos_E37.json").read_text(encoding="utf8"))); f["cenas"][3]["ini"] += 1; f["cenas"][5]["eventos"][0]["t"] = 999; e = F.conferir(f); self.assertTrue(any("buraco" in x for x in e)); self.assertTrue(any("fora do video" in x for x in e))


class Workflow(unittest.TestCase):
    W = (R / ".github/workflows/vnc-linha.yml").read_text(encoding="utf8"); D = (R / ".github/workflows/vnc-drive.yml").read_text(encoding="utf8")
    def test_parada_fica_vermelha_e_interrupcao_e_registrada(self): self.assertIn("steps.r.outputs.estado != 'PRONTO_PARA_ASSISTIR'", self.W); self.assertIn("always() && needs.preparo.result", self.W)
    def test_escuta_e_ficha_no_portao(self): self.assertIn("tools/vnc_ouvir.py", self.W); self.assertIn("tools/vnc_ficha.py", self.W)
    def test_drive_guarda_a_capa_assistida(self): self.assertLess(self.D.index("test -s art/arte/capa.jpg"), self.D.index("python -m agents.vnc_cover"))
    def test_tema_do_botao_nao_vira_comando(self): self.assertIn('--tema "$TEMA"', self.W); self.assertNotIn("${{ inputs.tema }}\"", self.W)


class ArquivoReal(unittest.TestCase):   # T07: arquivo invalido nao vira aprovacao (24/12/2026: um video cortado pela metade passava)
    def test_inteiro_passa_cortado_ausente_e_vazio_reprovam(self):
        import subprocess
        from tools import vnc_conferir as V
        d = Path(tempfile.mkdtemp()); v = d / "v.mp4"; subprocess.run([V._bin(), "-v", "error", "-y", "-f", "lavfi", "-i", "testsrc2=s=1080x1920:r=30:d=60", "-f", "lavfi", "-i", "sine=d=60", "-c:v", "libx264", "-preset", "ultrafast", "-pix_fmt", "yuv420p", "-c:a", "aac", "-movflags", "+faststart", str(v)], check=True)
        leg = [(1, 2, ["a"])]; er = lambda f: V.avaliar(V.medir(str(f)), leg)[0]; self.assertEqual(er(v), []); b = v.read_bytes()
        (d / "c.mp4").write_bytes(b[:len(b) // 2]); self.assertTrue(any("cortado" in e for e in er(d / "c.mp4")), er(d / "c.mp4")); (d / "z.mp4").write_bytes(b""); self.assertTrue(er(d / "z.mp4")); self.assertTrue(er(d / "nada.mp4"))


class Grade(unittest.TestCase):   # dono, 25/12/2026 15:39: 1 video por dia nas 4 redes, quadros alternados, horarios sorteados
    D = json.loads((R / "data/grade_atual.json").read_text(encoding="utf8"))
    def test_um_por_dia_alternando_em_ordem_e_dentro_da_janela(self):
        from collections import defaultdict
        from tools.vnc_grade_random import JANELAS
        J = dict(zip(("FORA", "DORES", "HDB"), JANELAS.values())); dias, num, I = [], defaultdict(list), self.D["itens"]
        for x in I: q = datetime.datetime.fromisoformat(x["quando"]); dias.append(q.date()); num[x["quadro"]].append(x["numero"]); a, b = J[x["quadro"]]; self.assertTrue(x.get("excecao") or a <= f"{q:%H:%M}" <= b, x); self.assertTrue(q.minute or x.get("excecao"))
        self.assertEqual(dias, [dias[0] + datetime.timedelta(days=k) for k in range(len(I))]); self.assertTrue(all(a["quadro"] != b["quadro"] for a, b in zip(I, I[1:]))); self.assertEqual(len({x["id"] for x in I}), len(I)); self.assertEqual(len(self.D["redes"]), 4)
        for q, v in num.items(): self.assertEqual(v, list(range(v[0], v[0] + len(v))), q)   # nunca pular numeracao
    def test_so_aparece_pronto_o_que_o_dono_aprovou_e_postagem_comeca_suspensa(self):
        for x, (_, _, s) in zip(self.D["itens"], P.grade()):
            if s == "PRONTO": self.assertTrue(L.registro(x["id"])["dono_aprovou"])
            if not x["id"]: self.assertEqual(s, "A PRODUZIR")
        if not self.D["postagem_liberada_pelo_dono"]: self.assertIn("SUSPENSA", P.painel_grade())
