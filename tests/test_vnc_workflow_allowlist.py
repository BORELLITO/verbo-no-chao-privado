"""Guarda do repo privado: os workflows legados do E01 (provedores de video/voz, sondas one-shot) foram aposentados e NAO existem aqui.
O conjunto de workflows e fechado: qualquer novo exige revisao (editar a lista abaixo no mesmo commit). Sem agendamento, sem despacho manual
fora dos dois permitidos, segredos so da lista, e nenhum workflow chama provedores de geracao de video."""
import re
import unittest

import yaml
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WF = ROOT / ".github" / "workflows"
PERMITIDOS = {"vnc-curate.yml", "vnc-drive.yml", "vnc-ingest-voice.yml", "vnc-overlays.yml", "vnc-runflow.yml", "vnc-voice.yml", "vnc-media.yml", "vnc-tests.yml", "vnc-qa-lab.yml", "vnc-instagram.yml", "vnc-facebook.yml", "vnc-drive-organizar.yml", "vnc-orando.yml", "vnc-gemini-teste.yml", "vnc-arte.yml", "vnc-linha.yml", "vnc-voz-ator.yml"}
DISPATCH_OK = {"vnc-drive.yml", "vnc-linha.yml"}   # vnc-linha: um botao para o episodio inteiro, pedido do dono em 24/12/2026
SEGREDOS_OK = {"ELEVENLABS_API_KEY", "GDRIVE_CLIENT_ID", "GDRIVE_CLIENT_SECRET", "GDRIVE_REFRESH_TOKEN", "COVERR_API_KEY", "PEXELS_API_KEY", "PIXABAY_API_KEY", "GITHUB_TOKEN", "BUFFER_API_KEY", "CLOUDINARY_CLOUD_NAME", "CLOUDINARY_API_KEY", "CLOUDINARY_API_SECRET", "IG_TOKEN", "GEMINI_API_KEY_VNC"}
CAMINHOS_OPERACIONAIS = {
    "vnc-curate.yml": "run/curate.json",
    "vnc-drive-organizar.yml": "run/drive.json",
    "vnc-facebook.yml": "run/facebook.json",
    "vnc-ingest-voice.yml": "run/ingest_voice.json",
    "vnc-instagram.yml": "run/instagram.json",
    "vnc-media.yml": "run/media.json",
    "vnc-orando.yml": "run/orando.json",
    "vnc-overlays.yml": "run/overlays.json",
    "vnc-qa-lab.yml": "run/qa.json",
    "vnc-runflow.yml": "run/runflow.json",
    "vnc-voice.yml": "run/voice.json",
    "vnc-gemini-teste.yml": "run/gemini_teste.json",
    "vnc-arte.yml": "run/arte.json",
    "vnc-voz-ator.yml": "run/voz_ator.json",   # 31/12/2026: voz gratuita do video longo, so amostra em branch isolada
}
CAMINHOS_CI = {
    "agents/**", "contracts/**", "data/**", "docs/**", "CLAUDE.md", ".claude/**", "editorial/**", "engine/**",
    "episodes/**", "media/**", "motores/**", "orchestrator/**", "publicacao/**", "qa/**",
    "rights/**", "series/**", "tests/**", "tools/**", ".github/workflows/**", ".gitignore",
}
PROVEDORES_PROIBIDOS = ("gradio_client", "huggingface_hub", "generate_video", "ltx", "zerogpu")


def workflows():
    return sorted(p for p in WF.iterdir() if p.is_file() and p.suffix in {".yml", ".yaml"})


def workflow_config(path):
    # BaseLoader preserva a chave "on" como texto (nenhuma coerção YAML 1.1).
    return yaml.load(path.read_text(encoding="utf8"), Loader=yaml.BaseLoader)


class WorkflowAllowlist(unittest.TestCase):
    def test_conjunto_fechado(self):
        self.assertEqual({p.name for p in workflows()}, PERMITIDOS, "workflow ausente ou fora da allowlist")
        self.assertFalse(list(WF.glob("verbo-no-chao-e01-*")), "workflow legado do E01 nao pode existir no repo privado")

    def test_sem_agendamento_e_despacho_so_onde_permitido(self):
        for p in workflows():
            t = p.read_text(encoding="utf8")
            self.assertNotRegex(t, r"(?m)^\s*(schedule:|- cron:)", p.name)
            if "workflow_dispatch" in t: self.assertIn(p.name, DISPATCH_OK, p.name)

    def test_segredos_e_provedores(self):
        for p in workflows():
            t = p.read_text(encoding="utf8")
            self.assertEqual(set(re.findall(r"secrets\.([A-Z0-9_]+)", t)) - SEGREDOS_OK, set(), p.name)
            for x in PROVEDORES_PROIBIDOS: self.assertNotIn(x, t.lower(), f"{p.name}: {x}")

    def test_gatilhos_operacionais_limitados_a_main_e_arquivo_exato(self):
        for name, path in CAMINHOS_OPERACIONAIS.items():
            with self.subTest(workflow=name):
                on = workflow_config(WF / name)["on"]
                if name == "vnc-arte.yml": on = {k: v for k, v in on.items() if k != "workflow_call"}   # chamado so pela linha
                self.assertEqual(on, {"push": {"branches": ["main"], "paths": [path]}})

    def test_linha_nao_gasta_nao_publica_e_encadeia_na_ordem(self):
        w = workflow_config(WF / "vnc-linha.yml"); t = (WF / "vnc-linha.yml").read_text(encoding="utf8"); j = w["jobs"]
        self.assertEqual(set(w["on"]), {"workflow_dispatch", "push", "workflow_run"})
        self.assertEqual(w["on"]["push"], {"branches": ["main"], "paths": ["run/linha.json"]})
        self.assertEqual(w["on"]["workflow_run"], {"workflows": [workflow_config(WF / f)["name"] for f in ("vnc-voice.yml", "vnc-ingest-voice.yml")], "branches": ["main"], "types": ["completed"]})
        self.assertNotIn("secrets.", t); self.assertNotIn("secrets: inherit", t)
        for x in ("vnc_voice", "vnc_instagram", "vnc_facebook", "vnc_media", "vnc-instagram", "vnc-facebook", "vnc-media"): self.assertNotIn(x, t)
        self.assertEqual(j["previa"]["needs"], "preparo"); self.assertIn("previa", j["montagem"]["needs"]); self.assertIn("montagem", j["conferencia"]["needs"])
        self.assertIn("avisos == '0'", j["montagem"]["if"]); self.assertIn("refs/heads/main", j["guardar"]["if"])
        self.assertEqual([p["name"] for p in map(lambda k: workflow_config(WF / k), ("vnc-linha.yml",))], ["VNC Linha inteira"])
        for s in j["registro"]["steps"]:
            if "vnc_persist_main" in s.get("run", ""): self.assertIn("refs/heads/main", s["if"])

    def test_drive_so_apos_runflow_main_ou_despacho_manual(self):
        triggers = workflow_config(WF / "vnc-drive.yml")["on"]
        self.assertEqual(set(triggers), {"workflow_run", "workflow_dispatch"})
        self.assertEqual(triggers["workflow_run"], {
            "workflows": ["VNC Runflow central (privado)"],
            "branches": ["main"],
            "types": ["completed"],
        })

    def test_runflow_falha_sem_artefatos_obrigatorios(self):
        jobs = workflow_config(WF / "vnc-runflow.yml")["jobs"]
        expected = {
            "build": ("vnc-build", ("/tmp/master/master.mp4", "/tmp/master/caps/captions.srt", "/tmp/master/report.json")),
            "cover": ("vnc-cover", ("/tmp/cover_out/vertical.jpg",)),
        }
        for name, (artifact, paths) in expected.items():
            with self.subTest(job=name):
                job = jobs[name]
                self.assertEqual(job.get("continue-on-error", "false"), "false")
                steps = job["steps"]
                uploads = [i for i, step in enumerate(steps)
                           if step.get("uses", "").startswith("actions/upload-artifact@")]
                self.assertEqual(len(uploads), 1)
                idx = uploads[0]
                self.assertEqual(steps[idx]["with"]["name"], artifact)
                self.assertEqual(steps[idx]["with"]["if-no-files-found"], "error")
                self.assertEqual(steps[idx].get("continue-on-error", "false"), "false")
                checked = {line.strip() for step in steps[:idx]
                           if step.get("continue-on-error", "false") == "false"
                           for line in step.get("run", "").splitlines()}
                for path in paths:
                    self.assertIn(f"test -s {path}", checked)

    def test_ci_pr_sem_filtros_sem_segredos_e_sem_escrita(self):
        path = WF / "vnc-tests.yml"
        ci = workflow_config(path)
        self.assertEqual(set(ci["on"]), {"pull_request", "push"})
        self.assertEqual(ci["on"]["pull_request"], {"branches": ["main"]})
        self.assertEqual(set(ci["on"]["push"]), {"branches", "paths"})
        self.assertEqual(ci["on"]["push"]["branches"], ["main"])
        self.assertEqual(set(ci["on"]["push"]["paths"]), CAMINHOS_CI)
        self.assertEqual(ci["permissions"], {"contents": "read"})
        self.assertNotRegex(path.read_text(encoding="utf8"), r"\bsecrets\s*[.\[]")
        for job in ci["jobs"].values():
            self.assertEqual(job.get("permissions", {"contents": "read"}), {"contents": "read"})
            for step in job.get("steps", []):
                if step.get("uses", "").startswith("actions/checkout@"):
                    self.assertEqual(step.get("with", {}).get("persist-credentials"), "false")


if __name__ == "__main__":
    unittest.main()
