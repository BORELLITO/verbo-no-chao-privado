"""Extrai de um Runflow (run id) o que o dono precisa ver: video, folha de contato, capa, SRT e as linhas de QA.
O proxy bloqueia o download de artefatos; o motor imprime tudo em base64 no log, entao basta ler o log.
  python tools/vnc_extrair_log.py <run_id> [pasta_saida]     (padrao: /tmp/vnc_<run_id>)
Saida: video.mp4, folha.jpg, capa.jpg (se houver), legenda.srt e as linhas VNC_AUDIO_QA/TIMING/PIPELINE impressas."""
import base64, json, re, subprocess, sys
from pathlib import Path

REPO = "BORELLITO/verbo-no-chao-privado"
PAT = {"video": re.compile(r"VNC_MASTER_B64 (\d+) (\S+)"), "folha": re.compile(r"VNC_MASTER_SHEETB64 (\d+) (\S+)"), "capa": re.compile(r"VNC_COVERB64 vertical (\d+) (\S+)"), "planos": re.compile(r"VNC_ARTEFOLHAB64 (\d+) (\S+)")}
PL = re.compile(r"VNC_PLACASB64 (\d+) (\d+) (\S+)")
LIN = re.compile(r"(VNC_AUDIO_QA\S*|VNC_PIPELINE_\w+|VNC_MASTER_VIDEO|VNC_COVER_GATE\S*|VNC_ALIGN\S*) ?(.*)")


def gh(*a):
    return subprocess.run(["gh", "api", *a], capture_output=True, text=True, errors="ignore")


def extrair(run_id, out):
    out = Path(out); out.mkdir(parents=True, exist_ok=True)
    jobs = json.loads(gh(f"repos/{REPO}/actions/runs/{run_id}/jobs").stdout)["jobs"]
    parts = {k: {} for k in PAT}; qa = []; placas = {}
    for j in jobs:
        nome_job = j["name"].split(" / ")[-1]   # na linha inteira o job aparece como "Montagem / build"
        if nome_job in ("build", "cover", "lab") and j["conclusion"] not in ("success", "skipped"): print("AVISO job", j["name"], j["conclusion"])
        if nome_job not in ("build", "cover", "lab") or j["conclusion"] == "skipped": continue  # job "build" do vnc-arte tambem
        p = subprocess.Popen(["gh", "api", f"repos/{REPO}/actions/jobs/{j['id']}/logs"], stdout=subprocess.PIPE, text=True, errors="ignore")
        for l in p.stdout:
            m = PL.search(l)
            if m: placas.setdefault(int(m.group(1)), {})[int(m.group(2))] = m.group(3); continue
            for k, rx in PAT.items():
                m = rx.search(l)
                if m: parts[k][int(m.group(1))] = m.group(2); break
            else:
                m = LIN.search(l)
                if m: qa.append((m.group(1) + " " + m.group(2))[:300])
                m = re.search(r"VNC_SRT (\S+)", l)
                if m: (out / "legenda.srt").write_bytes(base64.b64decode(m.group(1)))
    nome = {"video": "video.mp4", "folha": "folha.jpg", "capa": "capa.jpg", "planos": "planos.jpg"}
    for k, d in parts.items():
        if d: (out / nome[k]).write_bytes(base64.b64decode("".join(d[i] for i in sorted(d)))); print("OK", nome[k], (out / nome[k]).stat().st_size, "bytes")
        else: print("AUSENTE", nome[k])
    for si, d in sorted(placas.items()):
        try: (out / f"placas_{si}.jpg").write_bytes(base64.b64decode("".join(d[i] for i in sorted(d)))); print("OK", f"placas_{si}.jpg")
        except ValueError: print("CORROMPIDO", f"placas_{si}.jpg: usar o artefato previa-quadros")
    print("\n".join(qa)); return out


if __name__ == "__main__":
    if len(sys.argv) < 2: sys.exit(__doc__)
    extrair(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else f"/tmp/vnc_{sys.argv[1]}")
