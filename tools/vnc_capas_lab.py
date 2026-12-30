"""Capas de varios episodios de uma vez, na composicao da montagem: tamanho final em /tmp/capas e folha no log (VNC_PLACASB64)."""
import json, sys, time
from pathlib import Path
from PIL import Image
R = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(R))
from agents.vnc_arte import fetch
from motores.nucleo import render as N
from tools.vnc_motor_previa import emitir
ler = lambda p: json.loads((R / p).read_text(encoding="utf8")); mp = ler("prototipos/capas_por_montagem.json"); q = Path("/tmp/obras"); q.mkdir(exist_ok=True); eps = sys.argv[2:] or list(mp)
S = Image.new("RGB", (8 * 270, -(-len(eps) // 8) * 480))
for i, ep in enumerate(eps):
    try:
        p = ler(f"contracts/arte_{ep}.json"); k = p.setdefault("capa_motor", {}); k["modelo"] = mp[ep]
        def obra(o):
            f = q / f"{o}.jpg"
            if not f.exists():
                for n in range(6):
                    try: fetch(p["obras"][o]["url"], f); break
                    except Exception as e: print("espera", o, str(e)[:80]); f.unlink(missing_ok=True); time.sleep(20 * (n + 1))
            return f
        im, e = N.capa(p, ler(f"episodes/{ep}.json"), obra); print("CAPA_LAB", ep, mp[ep], e or "OK", flush=True); Path("/tmp/capas").mkdir(exist_ok=True); im.convert("RGB").save(f"/tmp/capas/{ep}.jpg", "JPEG", quality=95, subsampling=0); S.paste(im.convert("RGB").resize((266, 473), Image.LANCZOS), (i % 8 * 270, i // 8 * 480))
    except BaseException as e: print("CAPA_LAB", ep, mp[ep], "FALHOU", repr(e)[:300], flush=True)
emitir(S, int(sys.argv[1]))
