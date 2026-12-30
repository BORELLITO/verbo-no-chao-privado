"""LAB: quadros parados em tamanho grande nos instantes pedidos (cenas e passagens)."""
import json, sys
from pathlib import Path
R = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(R))
from agents.vnc_arte import fetch
from agents.e01_v2_caption_pipeline import make_cues
from motores.nucleo import render as M
ep = sys.argv[1]; p = json.loads((R / f"contracts/arte_{ep}.json").read_text()); wf = R / f"run/lab_words_{ep}.json"; W = json.loads(wf.read_text()) if wf.exists() else []; q = Path("/tmp/obras"); q.mkdir(exist_ok=True); o = Path("/tmp/capas"); o.mkdir(exist_ok=True)
def ob(i):
    f = q / f"{i}.jpg"
    if not f.exists(): fetch(p["obras"][i]["url"], f)
    return f
if W:
    ws, sc, i = [], [], 0; C = json.loads((R / f"episodes/{ep}.json").read_text())["scenes"]
    for s in C:
        n = len(s["text"].split()); w = W[i:i + n]; i += n; ws += [{"text": a, "start": b, "end": c, "block": s["id"], "scene": s["id"]} for a, b, c in w]; sc.append({"id": s["id"], "start_seconds": w[0][1]})
    for a, b in zip(sc, sc[1:]): a["end_seconds"] = b["start_seconds"]
    v = W[-1][2]; sc[-1]["end_seconds"] = v; tp = M.tempos_de(ws, sc, make_cues(ws, v), v)
else:
    from tools.vnc_motor_previa import tempos; tp = tempos(ep)
d = Path("/tmp/lab_d"); d.mkdir(exist_ok=True)
pl = M.montar(p, ob, d); pg = M.Pagina(d, pl, tp); print("LIMITES", pg.limites(tp))
ce = pg.g.evaluate("CE.map(o=>[o.s,o.a,o.b])"); print("CE", ce)
for s, a, b in ce:
    for n, t in [("m1", a + (b - a) * .3), ("m2", a + (b - a) * .7)] + ([(f"t{k}", a + x) for k, x in enumerate((-.3, -.15, 0, .15, .3))] if a else []): (o / f"{s}_{n}.jpg").write_bytes(pg.foto(t, 90, True))
if "antes" in sys.argv:   # a mesma cena como esta hoje
    pg.g.evaluate("CHEIA=0;document.getElementById('somb').classList.remove('alto')")
    for s, a, b in ce: (o / f"{s}_antes.jpg").write_bytes(pg.foto(a + (b - a) * .7, 90, True))
pg.fim(); print("LAB_OK")
