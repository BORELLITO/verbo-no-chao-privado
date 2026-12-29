import json, random, unittest
from pathlib import Path
from agents import vnc_align as A

ROOT = Path(__file__).resolve().parents[1]
REFIT = json.loads((ROOT / "contracts/e01_v3_12_scene_refit_v1.json").read_text(encoding="utf8"))["scenes"]
TW = json.loads((ROOT / "contracts/e01_v3_voice_johnes_word_timing_v1.json").read_text(encoding="utf8"))["words"]
SCENES = [{"id": s["id"][-3:], "text": s["text"]} for s in REFIT]
DUR = 76.67


def asr(shift=0.0, drop=(), jitter=0.0, seed=1):
    r = random.Random(seed)
    return [{"text": w["text"].strip(".,?!"), "start": w["start"] + shift + r.uniform(-jitter, jitter), "end": w["end"] + shift}
            for i, w in enumerate(TW) if i not in drop]


class Align(unittest.TestCase):
    def setUp(self):
        self.canon, self.first = A.words_from_scenes(SCENES)

    def test_final_words_omitted_by_asr_are_anchored_after_previous(self):
        # E09: o ASR omitiu "ou B" no fim; ancorar apos a ultima palavra reconhecida (limite de 2) em vez de bloquear
        a = asr(); n = len(a)
        w, s = A.align(self.canon, a[:n - 2], DUR)
        self.assertEqual(s["trailing_interpolated"], 2)
        self.assertEqual(w[-1]["alignment"], "INTERPOLATED_TRAILING")
        self.assertLessEqual(w[-2]["end"], w[-1]["start"] + 0.05)
        self.assertLessEqual(w[-1]["end"], DUR)

    def test_too_many_final_words_omitted_still_blocks(self):
        a = asr(); n = len(a)
        with self.assertRaises(A.AlignError): A.align(self.canon, a[:n - 3], DUR)

    def test_word_before_long_pause_is_anchored_not_blocked(self):
        # palavra omitida pelo ASR antes de uma pausa longa (narracao com pausas dramaticas) deve ser ancorada na vizinha anterior
        a = asr(); i = 10
        a[i + 1] = dict(a[i + 1], start=a[i]["end"] + 2.5, end=a[i]["end"] + 2.9)
        for k in range(i + 2, len(a)): a[k] = dict(a[k], start=a[k]["start"] + 2.5, end=a[k]["end"] + 2.5)
        w, s = A.align(self.canon, [x for j, x in enumerate(a) if j != i], DUR + 3)
        self.assertEqual(s["edge_interpolated"], 1); self.assertEqual(w[i]["alignment"], "INTERPOLATED_EDGE")
        self.assertLessEqual(w[i]["end"], w[i + 1]["start"])

    def test_scene_split_matches_e01(self):
        self.assertEqual(len(self.canon), 182)
        self.assertEqual(self.first[:4], [0, 16, 20, 34])

    def test_align_recovers_times_and_scene_bounds(self):
        w, s = A.align(self.canon, asr(), DUR)
        self.assertEqual(s["interpolated"], 0)
        sc = A.scenes_from_words(w, self.first, DUR)
        self.assertEqual(sc[0]["start_seconds"], 0.0)
        self.assertEqual(sc[-1]["end_seconds"], DUR)
        for a, b in zip(sc, sc[1:]):
            self.assertEqual(a["end_seconds"], b["start_seconds"])
        for x, y in zip(sc, REFIT):  # fronteiras dentro de 0,5 s das do contrato aprovado (o refit centrava a fronteira na pausa)
            self.assertLess(abs(x["start_seconds"] - y["start_seconds"]), 0.5)

    def test_few_missing_words_are_interpolated_many_are_blocked(self):
        w, s = A.align(self.canon, asr(drop=(30, 77)), DUR)
        self.assertEqual(s["interpolated"], 2)
        with self.assertRaises(A.AlignError):
            A.align(self.canon, asr(drop=tuple(range(40, 70))), DUR)

    def test_cross_check_accepts_close_and_blocks_divergent_models(self):
        a, _ = A.align(self.canon, asr(), DUR); b, _ = A.align(self.canon, asr(shift=0.05, jitter=0.03), DUR)
        self.assertLess(A.cross_check(a, b)["median_abs_start_diff"], 0.15)
        c, _ = A.align(self.canon, asr(shift=0.4), DUR)
        with self.assertRaises(A.AlignError):
            A.cross_check(a, c)

    def test_check_model_tolerates_unrecognized_words(self):
        a, _ = A.align(self.canon, asr(), DUR)
        b, s = A.align(self.canon, asr(drop=tuple(range(15, 25))), DUR, strict=False)
        self.assertEqual(s["unmatched"], 10)
        self.assertEqual(A.cross_check(a, b)["compared"], 172)

    def test_scenes_must_be_twelve_in_order(self):
        with self.assertRaises(A.AlignError):
            A.words_from_scenes(SCENES[:11])

    def test_auto_captions_from_aligned_words(self):
        from agents.e01_v2_caption_pipeline import make_cues
        canon = [dict(c, block=w["block"]) for c, w in zip(self.canon, TW)]
        w, _ = A.align(canon, asr(), DUR)
        cues = make_cues(w, DUR)
        self.assertGreaterEqual(len(cues), 30)
        self.assertLessEqual(sum(1 for c in cues if c.get("rule_violations")), 2)


class TirarDoSilencio(unittest.TestCase):   # HISTORIAS 5, 24/12/2026: "Davi" entrava 1,5 s antes da voz
    def test_palavra_dentro_da_pausa_vai_para_onde_a_voz_volta(self):
        from agents import vnc_align as A
        sr = 16000; s = [.2] * sr + [0.0] * int(1.5 * sr) + [.2] * sr   # voz 0-1, pausa 1-2,5, voz 2,5-3,5
        w = [{"text": "lutar.", "start": .5, "end": 1.0}, {"text": "Davi", "start": 1.02, "end": 1.47}, {"text": "tinha", "start": 2.8, "end": 3.2}]
        r, m = A.tirar_do_silencio(w, s, sr, 3.5); self.assertEqual(m["tiradas_do_silencio"], 1); self.assertAlmostEqual(r[1]["start"], 2.5, delta=.03); self.assertLessEqual(r[1]["end"], 2.81); self.assertEqual((r[0]["start"], r[2]["start"]), (.5, 2.8))
        w = [{"text": "Mas", "start": .93, "end": 2.6}, {"text": "Deus", "start": 2.7, "end": 3.0}]; self.assertAlmostEqual(A.tirar_do_silencio(w, s, sr, 3.5)[0][0]["start"], 2.5, delta=.03)   # palavra que atravessa a pausa

    def test_fim_de_frase_marcado_tarde_volta_para_a_voz(self):   # FORA 21, 25/12/2026: "cre?" acendia 0,8 s depois
        from agents import vnc_align as A
        sr = 16000; s = [.2] * int(.7 * sr) + [0.0] * int(.1 * sr) + [.2] * int(.2 * sr) + [0.0] * int(.6 * sr) + [.2] * sr   # nao 0-0,7 | cre 0,8-1,0 | pausa | Ha 1,6
        w = [{"text": "não", "start": .4, "end": .7}, {"text": "crê?", "start": 1.0, "end": 1.2}, {"text": "Há", "start": 1.6, "end": 1.8}]
        r, m = A.tirar_do_silencio(w, s, sr, 2.6); self.assertAlmostEqual(r[1]["start"], .8, delta=.03); self.assertAlmostEqual(r[1]["end"], 1.0, delta=.03); self.assertEqual(r[2]["start"], 1.6)



    def test_primeira_palavra_da_frase_espera_a_voz_voltar(self):   # FORA 23, 29/12/2026: "Mateus" acendia 0,6 s antes
        from agents import vnc_align as A
        sr = 16000; s = [.2] * int(.9 * sr) + [0.0] * int(.5 * sr) + [.2] * sr   # carga. 0,5-0,87 | pausa 0,9-1,4 | Mateus 1,4
        w = [{"text": "carga.", "start": .5, "end": .8}, {"text": "Mateus", "start": .82, "end": 1.27}, {"text": "dezenove,", "start": 1.8, "end": 2.3}]
        r, m = A.tirar_do_silencio(w, s, sr, 2.4); self.assertAlmostEqual(r[1]["start"], 1.4, delta=.03); self.assertEqual((r[0]["start"], r[2]["start"]), (.5, 1.8))
        w = [{"text": "na", "start": .5, "end": .8}, {"text": "carga", "start": .82, "end": 1.27}, {"text": "e", "start": 1.4, "end": 1.6}]
        self.assertEqual(A.tirar_do_silencio(w, s, sr, 2.4)[0][1]["start"], .82)   # no meio da frase nao mexe
        w = [{"text": "verdade.", "start": .3, "end": .68}, {"text": "Ele", "start": .68, "end": 1.52}, {"text": "escrevia", "start": 1.8, "end": 2.3}]   # FORA 22: marcada 0,2 s antes do fim do som
        self.assertAlmostEqual(A.tirar_do_silencio(w, s, sr, 2.4)[0][1]["start"], 1.4, delta=.03)
        w = [{"text": "granjeastes;", "start": .1, "end": .54}, {"text": "aos", "start": .54, "end": .72}, {"text": "seus", "start": 1.5, "end": 1.7}]   # FORA 34: palavra inteira no chiado final da frase anterior
        self.assertAlmostEqual(A.tirar_do_silencio(w, s, sr, 2.4)[0][1]["start"], 1.4, delta=.03)
        w = [{"text": "fim.", "start": .1, "end": .54}, {"text": "Então,", "start": .54, "end": .85}, {"text": "siga", "start": 1.4, "end": 1.7}]
        self.assertEqual(A.tirar_do_silencio(w, s, sr, 2.4)[0][1]["start"], .54)   # virgula depois: a pausa e dela mesma


class NumeroPorExtenso(unittest.TestCase):
    def test_algarismo_ouvido_vira_as_palavras_do_roteiro(self):
        from agents import vnc_align as A
        self.assertEqual((A.por_extenso(41), A.por_extenso(13), A.por_extenso(121), A.por_extenso(30)), (["quarenta", "e", "um"], ["treze"], ["cento", "e", "vinte", "e", "um"], ["trinta"]))
        c = [{"text": t, "key": A.norm(t)} for t in "Isaías quarenta e um, versículo treze:".split()]
        asr = [{"text": t, "key": A.norm(t), "start": i, "end": i + .9} for i, t in enumerate("Isaías 41, versículo 13.".split())]
        r = A.abrir_numeros(c, asr); self.assertEqual([w["key"] for w in r], [w["key"] for w in c]); self.assertAlmostEqual(r[3]["end"], 1.9); self.assertTrue(all(a["end"] <= b["start"] + 1e-6 for a, b in zip(r, r[1:])))
        self.assertEqual([w["key"] for w in A.abrir_numeros(c, [{"text": "42", "key": "42", "start": 0, "end": 1}])], ["42"])   # numero trocado pela voz continua acusando erro


if __name__ == "__main__":
    unittest.main()


class TrailingMeasured(unittest.TestCase):
    def _sig(self, sr=16000, dur=3.0, bursts=((1.0, 1.3), (2.0, 2.4))):
        import math
        n = int(sr * dur); s = [0.0] * n
        for a, b in bursts:
            for i in range(int(a * sr), int(b * sr)): s[i] = 0.2 * math.sin(2 * math.pi * 200 * i / sr)
        return s, sr

    def _words(self):
        return [{"text": "fim", "start": 0.5, "end": 0.9, "alignment": "EXACT"},
                {"text": "ou", "start": 0.92, "end": 1.2, "alignment": "INTERPOLATED_TRAILING"},
                {"text": "B.", "start": 1.22, "end": 1.5, "alignment": "INTERPOLATED_TRAILING"}]

    def test_two_bursts_give_one_word_each(self):
        s, sr = self._sig(); w, r = A.refine_trailing(self._words(), s, sr, 3.0)
        self.assertEqual(r["trailing_measured"], 2)
        self.assertAlmostEqual(w[1]["start"], 1.0, delta=0.03); self.assertAlmostEqual(w[2]["start"], 2.0, delta=0.03)
        self.assertEqual(w[2]["alignment"], "TRAILING_MEASURED_ENERGY")

    def test_single_burst_split_by_weight(self):
        s, sr = self._sig(bursts=((2.0, 2.4),)); w, _ = A.refine_trailing(self._words(), s, sr, 3.0)
        self.assertAlmostEqual(w[1]["start"], 2.0, delta=0.03); self.assertAlmostEqual(w[2]["end"], 2.4, delta=0.03)
        self.assertLessEqual(w[1]["end"], w[2]["start"] + 1e-6)

    def test_silence_after_last_word_blocks(self):
        s, sr = self._sig(bursts=())
        with self.assertRaises(A.AlignError): A.refine_trailing(self._words(), s, sr, 3.0)

    def test_previous_word_tail_is_not_a_new_word(self):
        s, sr = self._sig(bursts=((0.5, 0.95), (2.0, 2.4)))
        w, _ = A.refine_trailing(self._words(), s, sr, 3.0)
        self.assertGreaterEqual(w[1]["start"], 1.9)


class PortugueseNotation(unittest.TestCase):
    @staticmethod
    def words(*tokens):
        return [{"text": t, "key": A.norm(t), "scene": "S01"} for t in tokens]

    @staticmethod
    def timed(*tokens):
        return [{"text": t, "start": i * 0.2, "end": (i + 1) * 0.2}
                for i, t in enumerate(tokens)]

    def test_equivalent_notation_is_opt_in_and_preserves_text(self):
        canon = self.words("Pra", "cinco,", "sete.", "carregá-la")
        asr = self.timed("Para", "5", "7", "carregá", "-la")
        self.assertEqual(A.align(canon, asr, 1.2, strict=False)[1]["unmatched"], 4)
        timed, report = A.align(canon, asr, 1.2, pt_notation=True)
        self.assertEqual(report["interpolated"], 0)
        self.assertEqual(report["aliases"], 4)
        self.assertEqual([w["text"] for w in timed], [w["text"] for w in canon])
        self.assertEqual((timed[-1]["start"], timed[-1]["end"]), (0.6, 1.0))

    def test_lexical_differences_and_distant_clitics_remain_unmatched(self):
        canon = self.words("vossa", "carregá-la", "cinco")
        asr = [{"text": "voz", "start": 0.1, "end": 0.2},
               {"text": "carregá", "start": 0.2, "end": 0.4},
               {"text": "-la", "start": 1.1, "end": 1.2},
               {"text": "7", "start": 1.3, "end": 1.5}]
        self.assertEqual(A.align(canon, asr, 2.0, strict=False, pt_notation=True)[1]["unmatched"], 3)
        with self.assertRaises(A.AlignError):
            A.align(canon, asr, 2.0, pt_notation=True)

    def test_nomes_grafados_em_ingles_valem_so_para_o_mesmo_nome(self):
        canon = self.words("Ester", "Órfã,", "Hamã,")
        timed, report = A.align(canon, self.timed("Esther", "Orphan,", "Hamam,"), 1.0)
        self.assertEqual(report["interpolated"], 0)
        self.assertEqual([w["text"] for w in timed], ["Ester", "Órfã,", "Hamã,"])
        self.assertEqual(A.align(canon, self.timed("Rute", "viúva", "Amom"), 1.0, strict=False)[1]["unmatched"], 3)

    def test_ceifar_grafado_com_s_soa_igual(self):
        canon = self.words("ceifará.", "Ceifar")
        self.assertEqual(A.align(canon, self.timed("seifará.", "Seifar"), 1.0)[1]["interpolated"], 0)
        self.assertEqual(A.align(canon, self.timed("deixará", "safar"), 1.0, strict=False)[1]["unmatched"], 2)


def test_ouvir_buracos_so_preenche_o_que_foi_ouvido():
    from agents import vnc_align as A
    def w(t, a=None, b=None, al="EXACT"): return {"text": t, "key": A.norm(t), "start": a, "end": b, "alignment": al}
    base = lambda: [w("um:", 0, 1), w("Nu", 1.1, 1.1, "INTERPOLATED"), w("saí", 1.2, 1.2, "INTERPOLATED"), w("do", 1.3, 1.3, "INTERPOLATED"), w("mãe", 3, 3.3)]
    fala = lambda t0, t1, m: [{"text": x, "key": A.norm(x), "start": a, "end": a + .2} for x, a in (("Nu", 1.0), ("saí", 1.3), ("do", 1.6))]
    ws, m = A.ouvir_buracos(base(), None, 5, escuta=fala)
    assert m["ouvidas_no_trecho"] == 3 and abs(ws[1]["start"] - 1.95) < .01 and ws[1]["alignment"] == "EXACT_TRECHO"
    ws, m = A.ouvir_buracos(base(), None, 5, escuta=lambda *a: [])      # nada ouvido: nada e inventado
    assert m["ouvidas_no_trecho"] == 0 and ws[1]["alignment"] == "INTERPOLATED"
    ws, m = A.ouvir_buracos([w("a", 0, 1), w("b"), w("c", 2, 3)], None, 3, escuta=fala); assert m["ouvidas_no_trecho"] == 0   # uma palavra so segue a regra antiga
    som = lambda fr: (lambda t0, t1, m: [{"text": x, "key": A.norm(x), "start": i * .4, "end": i * .4 + .35} for i, x in enumerate(fr.split())])
    vers = lambda: [w("um:", 0, 1), w("Nu"), w("saí"), w("do"), w("ventre"), w("de", 3, 3.2)]
    ws, m = A.ouvir_buracos(vers(), None, 5, escuta=som("No saído vem tris...")); assert m["ouvidas_no_trecho"] == 4 and ws[1]["start"] < ws[2]["start"] < ws[4]["start"] < 3   # mesmo som, outra separacao
    ws, m = A.ouvir_buracos(vers(), None, 5, escuta=som("nossa saúde")); assert m["ouvidas_no_trecho"] == 0 and ws[1]["start"] is None   # som diferente continua reprovando
    longe = lambda t0, t1, m: [{"text": x, "key": A.norm(x), "start": a, "end": a + .9} for x, a in (("No", 1.0), ("saído", 1.3), ("ventre", 1.9))]
    ws, m = A.ouvir_buracos(vers(), None, 5, escuta=longe); assert ws[4]["end"] <= 3 and all(x["start"] <= x["end"] for x in ws) and ws[1]["start"] <= ws[2]["start"] <= ws[4]["start"]   # nao invade a palavra seguinte
