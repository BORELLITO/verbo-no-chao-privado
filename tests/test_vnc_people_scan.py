"""QA visual de pessoas por blocos: veredito, cache e integracao (sem CLIP real: backend falso)."""
import unittest
from agents import vnc_vision as V


class FakeB:
    def __init__(self): self.calls = 0
    def embed_texts(self, ps):
        return [[1.0, 0.0] if p in V.PEOPLE_PROMPTS else [0.0, 1.0] for p in ps]
    def embed_images(self, imgs):
        self.calls += 1
        return [[1.0, 0.0] if i == "pessoa" else [0.0, 1.0] for i in imgs]


class PeopleScan(unittest.TestCase):
    def test_veredito(self):
        self.assertIsNone(V.people_verdict([0.1] * 24))
        self.assertIsNone(V.people_verdict([0.9] + [0.1] * 23))          # 1 bloco isolado nao veta (ruido)
        self.assertIn("pessoas", V.people_verdict([0.9, 0.8] + [0.1] * 22))

    def test_probs_e_cache(self):
        b = FakeB(); cache = {}
        a = V.Annotator(cache, backend_obj=b)
        ps = a.people_probs("k", lambda: ["pessoa", "pessoa", "ceu", "ceu"])
        self.assertTrue(ps[0] > 0.9 and ps[3] < 0.1)
        ps2 = a.people_probs("k", lambda: self.fail("nao deve recalcular"))
        self.assertEqual(ps, ps2); self.assertEqual(b.calls, 1)
        self.assertIn("k", cache["peoplescan"])


if __name__ == "__main__":
    unittest.main()
