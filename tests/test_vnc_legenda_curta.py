"""Legenda-relampago (DORES 23): escolhe outra divisao ou usa a folga real; sem folga continua reprovando."""
import unittest
try:
    from PIL import ImageFont as _PIL
except ImportError:
    _PIL = None
from agents.content_production import ProductionError
from agents import e01_v2_caption_pipeline as P


def w(t, a, b): return {"word": t, "text": t, "start": a, "end": b, "block": "S01", "scene": "S01"}


def cues(ini):
    """ini + 22 frases longas o bastante para a conferencia de cobertura."""
    p = list(ini); t = 4.0
    for _ in range(22):
        for x in ("Deus", "cuida", "de", "mim."): p.append(w(x, round(t, 2), round(t + .3, 2))); t += .3
        t += .4
    return P.make_cues(p, round(t, 2))


@unittest.skipUnless(_PIL is not None, "Pillow")
class LegendaCurta(unittest.TestCase):
    def test_usa_folga_ate_a_proxima_palavra(self):
        c = cues([w("Deus.", .3, .4), w("Confie", 2.0, 2.4), w("nele.", 2.4, 2.9)])
        self.assertEqual([x["words"][0]["text"] for x in c[:2]], ["Deus.", "Confie"])
        self.assertLessEqual(c[0]["end"], c[1]["start"])

    def test_prefere_juntar_com_a_vizinha(self):
        c = cues([w("Repare,", .3, .4), w("Deus", .4, .8), w("cuida.", .8, 1.4)])
        self.assertEqual(len(c[0]["words"]), 3)

    def test_sem_folga_reprova_e_diz_qual(self):
        with self.assertRaisesRegex(ProductionError, r"cue_too_short \[Deus\.\]"):
            cues([w("Deus.", .3, .4), w("Confie", .42, .9), w("nele.", .9, 1.4)])


if __name__ == "__main__":
    unittest.main()
