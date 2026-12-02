import json, os, unittest
from unittest import mock
from agents import vnc_orando as o


class Orando(unittest.TestCase):
    def test_pacote_e_legenda_com_convite(self):
        for i in ("O1", "O2"):
            p = o.pacote(i)
            for rede, citadas in (("instagram", ("TikTok", "YouTube", "Facebook")), ("facebook", ("Instagram", "TikTok", "YouTube"))):
                t = o.legenda(rede, p)
                self.assertIn(p["base"], t); self.assertIn("#ORANDOCOMOVERBO", t)
                for c in citadas: self.assertIn(c, t)
                self.assertNotIn(f"no {rede.capitalize()} (", t)  # nao convida para a propria rede
            self.assertTrue(len(p["video"]["sha256"]) == 64)
            self.assertTrue((o.ROOT / p["capa"]).exists())

    def test_public_ids_estaveis(self):
        p = o.pacote("O1")
        a = o.public_ids("O1", p, b"x"); self.assertEqual(a, o.public_ids("O1", p, b"x"))
        self.assertNotEqual(a[1], o.public_ids("O1", p, b"y")[1])

    def test_ig_e_fb_exigem_liberacao(self):
        for f in (o.modo_ig, o.modo_fb):
            with self.assertRaises(o.OrandoError): f({"id": "O1"})
        with mock.patch.dict(os.environ, {"CLOUDINARY_CLOUD_NAME": "c"}):
            r = o.modo_ig({"id": "O1", "liberado_pelo_dono": True, "dry_run": True, "IG": 1}) if os.environ.get("IG_TOKEN") else None
            self.assertTrue(r is None or r["dry_run"])

    def test_dry_run_ig_nao_publica(self):
        with mock.patch.dict(os.environ, {"CLOUDINARY_CLOUD_NAME": "c", "IG_TOKEN": "t"}):
            r = o.modo_ig({"id": "O2", "liberado_pelo_dono": True, "dry_run": True})
        self.assertTrue(r["dry_run"]); self.assertIn("res.cloudinary.com/c/video/upload/orando/o2-", r["video"])


if __name__ == "__main__":
    unittest.main()
