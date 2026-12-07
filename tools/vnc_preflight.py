"""Pre-voo da curadoria, 100% local (0 min de CI). Usa o cache persistido (data/curadoria_cache.json: listagens + metricas de ~1800 clipes)
e as MESMAS regras do motor (titulo/avoid, duracao, vertical, brilho do clima, antirrepeticao) para dizer, ANTES do select:
  - quantos clipes viaveis cada cena tem; quais ids nao tem metrica (incerteza);
  - se existe atribuicao distinta (1 clipe por cena) para as 12 cenas (casamento bipartido): onde o select vai travar;
  - melhores tags alternativas do banco para cada cena de risco.
Uso:  python tools/vnc_preflight.py E22            relatorio
      python tools/vnc_preflight.py E22 --capa     depois do select: capa por contraste medido
Codigo de saida 0 = viavel; 4 = ha cena sem atribuicao possivel (nao rode o select assim).
"""
import json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from agents import vnc_curate as C, vnc_memory as MEM, vnc_plan as PLAN, vnc_bank as BK

MIN_VIAVEIS = 4   # abaixo disso a cena e de risco (o motor ainda perde candidatos no veto visual CLIP)


def slug(q):
    return re.sub(r"[^a-z0-9]+", "-", q.lower()).strip("-")


def entradas(cache, tag):
    h = cache["listing"].get(f"mixkit:{tag}") or cache["listing"].get(tag)
    return (h or {}).get("entries", [])


def viaveis(unit, entries, cache, ep, led, reg):
    ok, sem_metrica, rej = {}, 0, {}
    allow, avoid = unit.get("allow", ()), unit.get("avoid", ())
    for e in entries:
        t_ok, _ = C.title_ok(e["title"], allow, avoid)
        if not t_ok: rej["titulo/avoid"] = rej.get("titulo/avoid", 0) + 1; continue
        a = cache["metrics"].get(str(e["id"]))
        if not a or "phashes" not in a: sem_metrica += 1; continue
        why = C.reject_reason(a["m"], unit["mood"], unit["min_seconds"], a["dur"], a["w"], a["h"])
        if not why:
            why = "; ".join(MEM.conflicts({"source": "mixkit", "id": str(e["id"]), "title": e["title"], "sha256": a["sha256"], "phashes": a["phashes"]}, ep, led, reg)) or None
            why = "antirrepeticao" if why else None
        if why: k = why.split(" (")[0].split(";")[0][:22]; rej[k] = rej.get(k, 0) + 1; continue
        ok[str(e["id"])] = e["title"]
    return ok, sem_metrica, rej


def casar(viab):
    """Casamento bipartido maximo cena->clipe distinto."""
    dono = {}
    def tenta(s, vis):
        for c in viab[s]:
            if c in vis: continue
            vis.add(c)
            if c not in dono or tenta(dono[c], vis): dono[c] = s; return True
        return False
    ok = {s for s in viab if tenta(s, set())}
    return ok


def relatorio(ep, sugerir=True):
    cfg, tpl = PLAN.load_episode(ep)
    plan, diag = PLAN.build_plan(cfg, tpl, None)
    cache = C.cache_load(); led = MEM.load()
    reg = json.loads((ROOT / "contracts" / "vnc_clip_registry_v1.json").read_text(encoding="utf8"))
    viab, linhas = {}, []
    for u in plan:
        entries, vistos = [], set()
        for q in u["queries"]:
            for e in entradas(cache, slug(q)):
                if e["id"] not in vistos: vistos.add(e["id"]); entries.append(e)
        ok, sm, rej = viaveis(u, entries, cache, ep, led, reg)
        viab[u["scene"]] = set(ok); linhas.append((u, len(entries), ok, sm, rej))
    casados = casar(viab)
    falta = [u["scene"] for u, *_ in linhas if u["scene"] not in casados]
    for u, n, ok, sm, rej in linhas:
        flag = []
        if len(ok) < MIN_VIAVEIS: flag.append("RISCO")
        if u["scene"] in falta: flag.append("SEM ATRIBUICAO DISTINTA")
        print(f"{u['scene']} {u['mood']:6} pool {n:3} viaveis {len(ok):3} sem_metrica {sm:3} rej {dict(sorted(rej.items(), key=lambda x:-x[1])[:3])} {' '.join(flag)}")
        if flag and sugerir:
            best = []
            for tag in BK.carregar_medido().get("mixkit", {}):
                o2, _, _ = viaveis(u, entradas(cache, tag), cache, ep, led, reg)
                if o2: best.append((len(o2), tag))
            print("    tags com mais viaveis (confira o tema!):", [t for _, t in sorted(best, reverse=True)[:6]])
    print("VNC_PREFLIGHT", "OK" if not falta else f"BLOQUEARIA: {falta}", "| cenas atribuiveis", len(casados), "/", len(plan))
    return 0 if not falta else 4


def capa(ep):
    sel = json.loads((ROOT / "contracts" / f"{ep.lower()}_scene_clip_selection.json").read_text(encoding="utf8"))
    cache = C.cache_load(); cl = []
    for c in sel["clips"]:
        a = cache["metrics"].get(str(c["id"]))
        if a and c["source"] == "mixkit": cl.append((a["m"]["brightness"], str(c["id"])))
    cl.sort(); top, bot = cl[0], cl[-1]
    if bot[0] - top[0] < 25: print("AVISO: contraste da selecao baixo", top, bot, "- o portao tristeza->luz pode barrar; se barrar, troque a cena de topo/base na selecao")
    p = ROOT / "episodes" / f"{ep}.json"; d = json.loads(p.read_text(encoding="utf8"))
    d["cover"] = {"top": [top[1], 3.0], "bottom": [bot[1], 4.0]}
    p.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf8"); print("CAPA topo", top, "base", bot)


if __name__ == "__main__":
    ep = sys.argv[1]
    if "--capa" in sys.argv: capa(ep)
    else: sys.exit(relatorio(ep))
