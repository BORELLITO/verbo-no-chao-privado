"""Extrai de um Runflow (run id) o que o dono precisa ver: video, folha de contato, capa, SRT e as linhas de QA.
Video, capa, legenda e planos vem do artefato (vale 3 dias); folha e linhas de QA, do log. Execucao anterior a 27/12/2026 ainda trazia o video no log.
  python tools/vnc_extrair_log.py <run_id> [pasta_saida]     (padrao: /tmp/vnc_<run_id>)
Saida: video.mp4, folha.jpg, capa.jpg (se houver), legenda.srt e as linhas VNC_AUDIO_QA/TIMING/PIPELINE impressas."""
import base64, io, json, re, subprocess, sys, zipfile
from pathlib import Path

REPO = "BORELLITO/verbo-no-chao-privado"
PAT = {"video": re.compile(r"VNC_MASTER_B64 (\d+) (\S+)"), "folha": re.compile(r"VNC_MASTER_SHEETB64 (\d+) (\S+)"), "capa": re.compile(r"VNC_COVERB64 vertical (\d+) (\S+)"), "planos": re.compile(r"VNC_ARTEFOLHAB64 (\d+) (\S+)")}
PL = re.compile(r"VNC_PLACASB64 (\d+) (\d+) (\S+)")
LIN = re.compile(r"(VNC_AUDIO_QA\S*|VNC_PIPELINE_\w+|VNC_MASTER_VIDEO|VNC_COVER_GATE\S*|VNC_ALIGN\S*) ?(.*)")


def gh(*a):
    return subprocess.run(["gh", "api", *a], capture_output=True, text=True, errors="ignore")


ARQ = {"master.mp4": "video.mp4", "capa.jpg": "capa.jpg", "captions.srt": "legenda.srt", "arte_folha.jpg": "planos.jpg", "vertical.jpg": "capa.jpg"}


def do_zip(dados, out):
    """So os nomes conhecidos saem do pacote; qualquer outro caminho e ignorado."""
    feito = []
    with zipfile.ZipFile(io.BytesIO(dados)) as z:
        for n in z.namelist():
            d = ARQ.get(n.split("/")[-1])
            if d and ".." not in n: (Path(out) / d).write_bytes(z.read(n)); feito.append(d)
    return feito


def artefato(run_id, out):
    """Baixa os pacotes da execucao. Devolve os arquivos obtidos; [] = nao ha pacote valido (vencido, sem montagem ou rede)."""
    a = json.loads(gh(f"repos/{REPO}/actions/runs/{run_id}/artifacts?per_page=100").stdout or "{}").get("artifacts", []); feito = []
    for nome in ("vnc-build", "vnc-cover", "arte-build", "capa-nova"):
        x = next((x for x in sorted(a, key=lambda x: x["created_at"], reverse=True) if x["name"] == nome and not x["expired"]), None)
        if not x: continue
        r = subprocess.run(["gh", "api", f"repos/{REPO}/actions/artifacts/{x['id']}/zip"], capture_output=True)
        try: feito += do_zip(r.stdout, out)
        except zipfile.BadZipFile: print("AVISO artefato", nome, "nao baixou:", r.stderr.decode(errors="ignore")[:160])
    return feito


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
    veio = artefato(run_id, out)
    nome = {"video": "video.mp4", "folha": "folha.jpg", "capa": "capa.jpg", "planos": "planos.jpg"}
    for k, d in parts.items():
        if nome[k] in veio: print("OK", nome[k], (out / nome[k]).stat().st_size, "bytes (artefato)")
        elif d: (out / nome[k]).write_bytes(base64.b64decode("".join(d[i] for i in sorted(d)))); print("OK", nome[k], (out / nome[k]).stat().st_size, "bytes")
        else: print("AUSENTE", nome[k])
    for si, d in sorted(placas.items()):
        try: (out / f"placas_{si}.jpg").write_bytes(base64.b64decode("".join(d[i] for i in sorted(d)))); print("OK", f"placas_{si}.jpg")
        except ValueError: print("CORROMPIDO", f"placas_{si}.jpg: usar o artefato previa-quadros")
    print("\n".join(qa)); return out


if __name__ == "__main__":
    if len(sys.argv) < 2: sys.exit(__doc__)
    extrair(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else f"/tmp/vnc_{sys.argv[1]}")
