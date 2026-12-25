"""Ficha tecnica por cena, gerada do plano que o motor consumiu e do tempo REAL das palavras (nunca escrita a mao).
  python tools/vnc_ficha.py <EP> <palavras.json> [pasta]     grava ficha.json e ficha.md
Liga cada decisao (o que esta no plano) ao instante e ao quadro em que ela acontece no video."""
import json, re, sys
from pathlib import Path
R = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(R)); FPS = 30
BLOCO = {"opening": "Abertura", "connection": "Conexão", "biblical_reference": "Texto bíblico", "reflection": "Desenvolvimento", "application": "Aplicação", "conclusion": "Encerramento"}


def instante(r, tp):
    """Mesma regra de tempo do nucleo.js: "S04", "S04:amor", "S04:#3", "@fim", "+0.2"."""
    from agents.e01_v2_caption_pipeline import norm
    if isinstance(r, (int, float)): return round(float(r), 2)
    s, p, f, d = re.fullmatch(r"(S\d\d)(?::(#?[^@+-]+?))?(@fim)?([+-][\d.]+)?", r.strip()).groups(); c = next(x for x in tp["cenas"] if x["id"] == s); b = c["fim"] if f else c["ini"]
    if p: ws = [w for w in tp["palavras"] if w["cena"] == s]; w = ws[int(p[1:])] if p[0] == "#" else next(w for w in ws if norm(w["t"]) == norm(p)); b = w["fim"] if f else w["ini"]
    return round(b + float(d or 0), 2)


def camera(m, c):
    if m == "fora_mesa": z = (c.get("camera") or {}).get("zoom", [1, 1.05]); return f"{'aproxima' if z[1] >= z[0] else 'afasta'} {z[0]} > {z[1]}" + (f", giro {c['camera']['giro']}" if (c.get("camera") or {}).get("giro") else ""), f"estação {c.get('estacao')}"
    if m == "dores_luz": a, b = c.get("z0", 1), c.get("z1", 1.08); l = abs(c.get("dx", 0)) + abs(c.get("dy", 0)) + abs(c.get("x1", c.get("x", 0)) - c.get("x", 0)); return f"{'aproxima' if b >= a else 'afasta'} {a} > {b}" + (f", desloca {l:.0f} px" if l else "") + (", camada da frente separada" if c.get("perto") else ""), c.get("entra", "fusao")
    k = c.get("pontos") or [[.5, .5, 1]]; return f"{len(k)} ponto(s), ampliação {k[0][2]} > {k[-1][2]}" + (", figura separada do fundo" if c.get("frente") else ""), c.get("saida", "fusao")


def ficha(ep, tp, root=R):
    p = json.loads((root / f"contracts/arte_{ep}.json").read_text(encoding="utf8")); e = json.loads((root / f"episodes/{ep}.json").read_text(encoding="utf8")); m = p["motor"]; tx = {s["id"]: s for s in e["scenes"]}; out = []
    for c in tp["cenas"]:
        q = p["cenas"][c["id"]]; mv, tr = camera(m, q); ev = []
        for x in q.get("elementos", []): ev.append({"t": instante(x.get("em", c["id"]), tp), "o_que": x["e"], "detalhe": x.get("texto") or x.get("forma") or x.get("obra") or x.get("ref") or "", **({"sai": instante(x["sai"], tp)} if x.get("sai") else {})})
        for k in ("verso", "foco", "galo"):
            if q.get(k): ev.append({"t": instante(q[k], tp), "o_que": k, "detalhe": {"verso": "a luz amanhece", "foco": "o foco troca de personagem", "galo": "canto do galo"}[k]})
        q2 = p["cenas"].get(c["id"] + "b")   # segunda imagem na mesma fala
        if q2: ev.append({"t": instante(q2["em"], tp), "o_que": "troca de imagem", "detalhe": q2["obra"]})
        obs = [o for o in [q.get("obra"), q2 and q2.get("obra")] + [x.get("obra") for x in q.get("elementos", [])] if o]
        out.append({"cena": c["id"], "bloco": BLOCO.get(tx[c["id"]].get("block"), tx[c["id"]].get("block")), "ini": c["ini"], "fim": c["fim"], "dur": round(c["fim"] - c["ini"], 2), "quadro_ini": round(c["ini"] * FPS), "quadro_fim": round(c["fim"] * FPS), "fala": tx[c["id"]]["text"], "camera": mv, "passagem": tr,
                    "obras": [{"id": o, **{k: p["obras"][o].get(k) for k in ("titulo", "autor", "lic", "url")}} for o in dict.fromkeys(obs)], "eventos": sorted(ev, key=lambda x: x["t"]), "legendas": sum(1 for l in tp["legendas"] if tp["palavras"][l["i0"]]["cena"] == c["id"])})
    return {"episodio": ep, "titulo": " ".join(e.get("title_lines", [])), "motor": m, "paleta": p.get("paleta"), "luz": p.get("luz"), "variacao": p["variacao"], "voz_s": tp.get("voz"), "fim_s": tp["fim"], "cenas": out}


def conferir(f):
    """Linha do tempo sem buraco, sem sobreposicao e com todo evento dentro da duracao."""
    e = []; cs = f["cenas"]
    for a, b in zip(cs, cs[1:]):
        if abs(a["fim"] - b["ini"]) > .02: e.append(f"{a['cena']} > {b['cena']}: {'buraco' if b['ini'] > a['fim'] else 'sobreposicao'} de {abs(b['ini'] - a['fim']):.2f} s")
    for c in cs:
        if c["dur"] <= 0: e.append(f"{c['cena']}: duracao invalida")
        e += [f"{c['cena']}: {x['o_que']} em {x['t']} s fora do video" for x in c["eventos"] if not -.5 <= x["t"] <= f["fim_s"]]
    return e


def md(f):
    L = [f"# Ficha técnica: {f['titulo']}", f"Motor `{f['motor']}`" + (f", cor `{f['paleta']}`" if f["paleta"] else "") + f". Voz {f['voz_s']} s, vídeo até {f['fim_s']} s (mais o final com a logo). 30 quadros por segundo.", "", "| Cena | Bloco | Tempo | Quadros | Fala | Câmera | Passagem | Eventos | Obras |", "|---|---|---|---|---|---|---|---|---|"]
    for c in f["cenas"]: L.append(f"| {c['cena']} | {c['bloco']} | {c['ini']:.2f}–{c['fim']:.2f} | {c['quadro_ini']}–{c['quadro_fim']} | {c['fala']} | {c['camera']} | {c['passagem']} | " + "; ".join(f"{x['t']:.2f} {x['o_que']} {x['detalhe']}".strip() for x in c["eventos"]) + " | " + "; ".join(f"{o['titulo'] or o['id']}, {o['autor'] or 'autor não informado'} ({o['lic']})" for o in c["obras"]) + " |")
    return "\n".join(L) + "\n"


if __name__ == "__main__":
    ep, tp = sys.argv[1], json.loads(Path(sys.argv[2]).read_text(encoding="utf8")); d = Path(sys.argv[3] if len(sys.argv) > 3 else "."); f = ficha(ep, tp); er = conferir(f)
    (d / "ficha.json").write_text(json.dumps(f, ensure_ascii=False, indent=1), encoding="utf8"); (d / "ficha.md").write_text(md(f), encoding="utf8"); print("VNC_FICHA", ep, len(f["cenas"]), "cenas,", sum(len(c["eventos"]) for c in f["cenas"]), "eventos"); [print("VNC_FICHA_ERRO", x) for x in er]; sys.exit(1 if er else 0)
