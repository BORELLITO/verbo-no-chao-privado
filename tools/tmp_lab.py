import base64, io, json, os, subprocess, sys
from pathlib import Path
sys.path.insert(0, "."); c = json.load(open("run/lab.json"))
def emitir(f, k):
    s = base64.b64encode(Path(f).read_bytes()).decode()
    for n in range(0, len(s), 1800): print("VNC_PLACASB64", k, n // 1800, s[n:n + 1800])
if c["tarefa"] == "prancha":
    subprocess.run([sys.executable, "-m", "agents.vnc_arte", "baixar", f"contracts/arte_{c['ep']}.json"], check=True)
    subprocess.run([sys.executable, "-u", "tools/vnc_cores_prancha.py", c["ep"], str(c["t"]), "engine_arte/quarentena", "/tmp/prancha.jpg"], check=False); emitir("/tmp/prancha.jpg", 0)

if c["tarefa"] == "defeitos":
    import re, imageio_ffmpeg
    F = imageio_ffmpeg.get_ffmpeg_exe(); r = lambda *a: subprocess.run(a, capture_output=True, text=True)
    subprocess.run(["gh", "run", "download", c["run"], "-R", os.environ["GITHUB_REPOSITORY"], "-n", "arte-build", "-D", "a"], check=True)
    srt = Path("a/captions.srt").read_text(encoding="utf8")
    def soma(m):
        h, mi, s = m[0].replace(",", ".").split(":"); t = int(h) * 3600 + int(mi) * 60 + float(s) + 1.2; return f"{int(t // 3600):02d}:{int(t % 3600 // 60):02d}:{t % 60:06.3f}".replace(".", ",")
    Path("a/atrasada.srt").write_text(re.sub(r"\d\d:\d\d:\d\d,\d{3}", soma, srt), encoding="utf8")
    subprocess.run([F, "-v", "error", "-y", "-i", "a/master.mp4", "-af", "volume=0:enable='between(t,24,30)'", "-c:v", "copy", "a/muda.mp4"], check=True)
    Path("a/cortado.mp4").write_bytes(Path("a/master.mp4").read_bytes()[:900000])
    for nome, v, s in (("original", "a/master.mp4", "a/captions.srt"), ("legenda 1,2 s atrasada", "a/master.mp4", "a/atrasada.srt"), ("6 s de fala omitidos", "a/muda.mp4", "a/captions.srt")):
        x = r(sys.executable, "tools/vnc_ouvir.py", c["ep"], v, s); print("LAB", nome, "| saida", x.returncode, "|", " ; ".join(l for l in x.stdout.splitlines() if l.startswith("VNC_ESCUTA")), flush=True)
    for nome, v in (("arquivo cortado", "a/cortado.mp4"), ("arquivo ausente", "a/nao_existe.mp4")):
        x = r(sys.executable, "tools/vnc_conferir.py", v, "a/captions.srt"); print("LAB", nome, "| saida", x.returncode, "|", (x.stdout + x.stderr)[-300:].replace("\n", " ; "), flush=True)
