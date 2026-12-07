"""Pre-voo local da curadoria (0 min de CI): oferta livre por cena no banco medido, colisoes query x avoid, capa automatica.
Uso: python tools/vnc_preflight.py E22            -> relatorio de viabilidade ANTES de rodar select
     python tools/vnc_preflight.py E22 --capa     -> depois do select: escolhe capa (topo = clipe mais escuro, base = mais claro) da selecao
"""
import json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from agents import vnc_bank as BK
from agents import vnc_plan as PLAN

MIN_LIVRES = 25   # ids livres (Mixkit, nas tags da cena) abaixo disso = cena de risco


def slug(q):
    return re.sub(r"[^a-z0-9]+", "-", q.lower()).strip("-")


def relatorio(ep):
    cfg = json.loads((ROOT / "episodes" / f"{ep}.json").read_text(encoding="utf8"))
    med = BK.carregar_medido().get("mixkit", {})
    reg = json.loads((ROOT / "contracts" / "vnc_clip_registry_v1.json").read_text(encoding="utf8"))
    usados = {str(x) for x in BK.usados(reg)[0]}
    out, risco = [], 0
    for sc in cfg["scenes"]:
        v = sc.get("visual") or {}
        qs = v.get("queries") or []
        livres, vazias = set(), []
        for q in qs:
            ent = med.get(slug(q))
            ids = [str(i) for i in (ent.get("ids", []) if isinstance(ent, dict) else (ent or []))]
            if not ids: vazias.append(q)
            livres |= {i for i in ids if i not in usados}
        col = sorted({w.lower() for w in qs} & {w.lower() for w in v.get("avoid", [])})
        flag = []
        if len(livres) < MIN_LIVRES: flag.append(f"oferta baixa ({len(livres)} livres)")
        if col: flag.append(f"query em avoid: {col} (o plano remove, mas confira o tema)")
        if vazias: flag.append(f"tags sem medicao: {vazias}")
        if v.get("mood") == "dark": flag.append("clima dark e escasso: prefira mid")
        if not qs: flag.append("sem queries proprias")
        risco += bool(flag)
        out.append((sc["id"], v.get("mood"), len(livres), flag))
    return out, risco


def capa(ep):
    sel = json.loads((ROOT / "contracts" / f"{ep.lower()}_scene_clip_selection.json").read_text(encoding="utf8"))
    cl = []
    for c in sel["clips"]:
        m = re.search(r"brilho ([0-9.]+)", c.get("note_pt", ""))
        if m and c["source"] == "mixkit": cl.append((float(m.group(1)), c["id"]))
    cl.sort()
    top, bot = cl[0], cl[-1]
    if bot[0] - top[0] < 15: print("AVISO: contraste da selecao baixo (", top, bot, ") - o portao da capa pode barrar")
    p = ROOT / "episodes" / f"{ep}.json"; d = json.loads(p.read_text(encoding="utf8"))
    d["cover"] = {"top": [top[1], 3.0], "bottom": [bot[1], 4.0]}
    p.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf8")
    print("CAPA topo", top, "base", bot)


if __name__ == "__main__":
    ep = sys.argv[1]
    if "--capa" in sys.argv: capa(ep)
    else:
        rows, risco = relatorio(ep)
        for sid, mood, n, fl in rows: print(sid, mood, "livres", n, "|", "; ".join(fl) or "ok")
        print("VNC_PREFLIGHT", "OK" if not risco else f"{risco} cena(s) de risco")
