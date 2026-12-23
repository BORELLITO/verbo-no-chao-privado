"""A versao arte tem de chegar ao ESTOQUE com as legendas de postagem, sem sobrescrever as que ja existem."""
import json, tempfile, unittest
from pathlib import Path
from unittest import mock

from agents import vnc_drive as D


class LegendasNaArte(unittest.TestCase):
    def _enviar(self, ja_existe):
        cfg = json.loads(Path("episodes/E37.json").read_text(encoding="utf8"))
        nome = D.plan(cfg)["files"]["posting"]; chamadas = []
        def rc(args, env):
            chamadas.append(args)
            if args[0] == "lsjson":
                return json.dumps([{"Name": nome, "ID": "x"}] if ja_existe else [])
            return ""
        with tempfile.TemporaryDirectory() as d:
            (Path(d) / "master.mp4").write_bytes(b"0" * 1_000_001)
            env = {"GDRIVE_CLIENT_ID": "a", "GDRIVE_CLIENT_SECRET": "b", "GDRIVE_REFRESH_TOKEN": "c"}
            with mock.patch.dict("os.environ", env), mock.patch.object(D, "rc", rc):
                self.assertEqual(D.main_arte("E37", d, d), 0)
        return [a for a in chamadas if a[0] == "copyto" and a[-1].endswith(nome)]

    def test_envia_quando_falta(self):
        self.assertEqual(len(self._enviar(False)), 1)

    def test_nao_sobrescreve(self):
        self.assertEqual(self._enviar(True), [])


if __name__ == "__main__":
    unittest.main()
