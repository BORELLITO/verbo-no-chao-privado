import base64, io, json, os, subprocess, sys
from pathlib import Path
sys.path.insert(0, "."); c = json.load(open("run/lab.json"))
def emitir(f, k):
    s = base64.b64encode(Path(f).read_bytes()).decode()
    for n in range(0, len(s), 1800): print("VNC_PLACASB64", k, n // 1800, s[n:n + 1800])
if c["tarefa"] == "prancha":
    subprocess.run([sys.executable, "-m", "agents.vnc_arte", "baixar", f"contracts/arte_{c['ep']}.json"], check=True)
    subprocess.run([sys.executable, "-u", "tools/vnc_cores_prancha.py", c["ep"], str(c["t"]), "engine_arte/quarentena", "/tmp/prancha.jpg"], check=False); emitir("/tmp/prancha.jpg", 0)
