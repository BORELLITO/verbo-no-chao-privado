"""Pre-portao LOCAL da capa (0 min de CI). Simula, com as metricas do cache, os portoes que antes so apareciam no runflow:
  - clipes da capa pertencem a selecao (e sao diferentes);  - quadro de capa nao reutilizado (registro de capas);
  - DORES: topo mais escuro que a base (>= MIN_DELTA de brilho) e ambos nitidos;  - FORA (cover_style quadro): so o topo, nitido.
Nitidez: o portao real mede o gradiente do quadro renderizado; no cache m.sharp ~18 deu 1,46 (barra), ~20,2 deu 4,3 -> exige m.sharp >= MIN_SHARP_CACHE.
Uso: python tools/vnc_precapa.py E23          so confere (exit 0 ok / 5 reprovaria)
     python tools/vnc_precapa.py E23 --fix    escolhe o melhor par da selecao e grava em episodes/E23.json
"""
import json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
MIN_SHARP_CACHE = 20.0   # folga sobre o limiar real (~19)
MIN_DELTA = 25.0         # brilho: base - topo


def _load(ep):
    cfgp = ROOT / "episodes" / f"{ep}.json"; cfg = json.loads(cfgp.read_text(encoding="utf8"))
    sel = json.loads((ROOT / "contracts" / f"{ep.lower()}_scene_clip_selection.json").read_text(encoding="utf8"))
    cache = json.loads((ROOT / "data" / "curadoria_cache.json").read_text(encoding="utf8"))
    regp = ROOT / "contracts" / "vnc_cover_registry_v1.json"
    reg = json.loads(regp.read_text(encoding="utf8")) if regp.exists() else {"covers": {}}
    usados = {str(i) for e, c in reg.get("covers", {}).items() if e != ep for i in c.get("ids", [])}
    return cfgp, cfg, sel, cache, usados


def candidatos(sel, cache, usados):
    out = []
    for c in sel["clips"]:
        if c["source"] != "mixkit": continue
        a = cache["metrics"].get(str(c["id"]))
        if not a or str(c["id"]) in usados: continue
        m = a["m"]; out.append({"id": str(c["id"]), "b": m["brightness"], "s": m.get("sharp", 0), "mo": m.get("motion", 0)})
    return out


def conferir(ep):
    _, cfg, sel, cache, usados = _load(ep); cv = cfg.get("cover") or {}
    erros = []; ids = {str(c["id"]) for c in sel["clips"]}
    quadro = cfg.get("cover_style") == "quadro"
    top, bot = str(cv.get("top", [None])[0]), str(cv.get("bottom", [None])[0])
    need = [top] if quadro else [top, bot]
    if not quadro and top == bot: erros.append("topo e base iguais")
    met = {}
    for i in need:
        if i not in ids: erros.append(f"clipe de capa {i} nao esta na selecao")
        if i in usados: erros.append(f"clipe {i} ja usado em capa anterior")
        a = cache["metrics"].get(i)
        if not a: erros.append(f"clipe {i} sem metrica (incerto)"); continue
        met[i] = a["m"]
        if a["m"].get("sharp", 0) < MIN_SHARP_CACHE: erros.append(f"clipe {i} pouco nitido (sharp {a['m'].get('sharp')} < {MIN_SHARP_CACHE})")
    if not quadro and top in met and bot in met and met[bot]["brightness"] - met[top]["brightness"] < MIN_DELTA:
        erros.append(f"topo ({met[top]['brightness']}) nao e bem mais escuro que a base ({met[bot]['brightness']}); exige delta >= {MIN_DELTA}")
    return erros, quadro


def escolher(ep):
    cfgp, cfg, sel, cache, usados = _load(ep); quadro = cfg.get("cover_style") == "quadro"
    cs = [c for c in candidatos(sel, cache, usados) if c["s"] >= MIN_SHARP_CACHE]
    if quadro:
        if not cs: return None
        t = max(cs, key=lambda c: (c["s"] - 0.3 * c["mo"])); cfg["cover"] = {"top": [t["id"], 3.0], "bottom": cfg.get("cover", {}).get("bottom", [t["id"], 4.0])}; par = (t,)
    else:
        best = None
        for t in cs:
            for b in cs:
                d = b["b"] - t["b"]
                if t["id"] != b["id"] and d >= MIN_DELTA and (best is None or d > best[0]): best = (d, t, b)
        if not best: return None
        cfg["cover"] = {"top": [best[1]["id"], 3.0], "bottom": [best[2]["id"], 4.0]}; par = best[1:]
    cfgp.write_text(json.dumps(cfg, ensure_ascii=False, indent=1), encoding="utf8"); return par


if __name__ == "__main__":
    ep = sys.argv[1]
    if "--fix" in sys.argv:
        p = escolher(ep); print("VNC_PRECAPA_FIX", p if p else "SEM PAR VIAVEL NA SELECAO: troque 1 cena clara/nitida (select parcial)")
        if not p: sys.exit(5)
    e, q = conferir(ep)
    print("VNC_PRECAPA", "FORA" if q else "DORES", "OK" if not e else "REPROVARIA"); [print(" -", x) for x in e]
    sys.exit(5 if e else 0)
