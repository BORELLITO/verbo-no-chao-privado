import unittest
from agents import vnc_plan as P

class T(unittest.TestCase):
    def test_prefer_por_cena(self):
        v = {"queries": ["fog", "mist"]}
        self.assertEqual(P.scene_prefer(v, {"prefer": ["clouds"]}, {"prefer": ["sky"]}), ["fog", "mist"])
        self.assertEqual(P.scene_prefer({}, {"prefer": ["clouds"]}, {"prefer": ["sky"]}), ["clouds", "sky"])
    def test_avoid_sem_colisao_e_global(self):
        a = P.scene_avoid({"queries": ["snow", "wind"], "avoid": ["snow", "city"]})
        self.assertNotIn("snow", a); self.assertIn("city", a); self.assertIn("satellite", a)
