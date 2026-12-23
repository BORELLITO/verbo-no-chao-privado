"""Travas dos motores. (1) validar(plano): plano errado nao renderiza. (2) selo por motor: mudar o codigo de um motor exige selar de novo, com motivo.
  python -m motores.travas check                      confere os selos (exit 1 se algo mudou sem selar)
  python -m motores.travas selar <motor|nucleo> "motivo"   sobe a versao e registra na MEMORIA do motor
  python -m motores.travas plano <plano.json>        valida um plano"""
import datetime, hashlib, json, re, sys
from pathlib import Path
R = Path(__file__).resolve().parent
MOTORES = {"fora_mesa": "FORA DO CONTEXTO", "dores_luz": "DORES DA VIDA", "historias_pintura": "HISTÓRIAS DA BÍBLIA"}
ARQ = {"nucleo": ("nucleo.js", "nucleo.css", "arte.py", "som.py", "render.py")}
ZONA_BAIXA, LOGO_BAIXO = 1540, 315      # 380 px de baixo sao das redes; logo ocupa y 105 a 315


def hash_de(m):
    h = hashlib.sha256()
    for f in ARQ.get(m, ("motor.js", "motor.css", "preparo.py", "capa.py")):
        if (R / m / f).exists(): h.update((R / m / f).read_bytes().replace(b"\r\n", b"\n"))
    return h.hexdigest()


def selos(): return {m: json.loads((R / m / "trava.json").read_text(encoding="utf8")) for m in ("nucleo", *MOTORES)}
def conferir(): return [f"{m}: codigo mudou sem selar (python -m motores.travas selar {m} \"motivo\")" for m, s in selos().items() if s["sha256"] != hash_de(m)]


def selar(m, motivo):
    assert len(motivo.strip()) > 8, "explique o motivo"; p = R / m / "trava.json"; s = json.loads(p.read_text(encoding="utf8")) if p.exists() else {"versao": 0}
    s.update(versao=s["versao"] + 1, sha256=hash_de(m), motivo=motivo, data=datetime.date.today().isoformat()); p.write_text(json.dumps(s, ensure_ascii=False, indent=1) + "\n", encoding="utf8")
    mem = R / m / "MEMORIA.md"; mem.write_text((mem.read_text(encoding="utf8") if mem.exists() else f"# Memória: {m}\n\n## Versões\n").rstrip("\n") + f"\n- v{s['versao']} ({s['data']}): {motivo}\n", encoding="utf8"); return s


def _n(s): return re.sub(r"[^A-ZÀ-Ú0-9]", "", s.upper())


def validar(p):
    e = []; m = p.get("motor"); q = p.get("quadro")
    if m not in MOTORES: return [f"motor desconhecido: {m}"]
    if q != MOTORES[m]: e.append(f"motor {m} so serve ao quadro {MOTORES[m]} (plano diz {q})")
    for k in ("objeto_simbolo", "abertura", "transicao", "virada"):
        if not str((p.get("variacao") or {}).get(k, "")).strip(): e.append(f"variacao.{k} vazio (cada episodio precisa ser diferente)")
    ob = p.get("obras", {})
    for k, v in ob.items():
        if not v.get("url") or not v.get("lic"): e.append(f"obra sem url/licenca: {k}")
    us = {}
    for s, c in p.get("cenas", {}).items():
        for o in [c.get("obra")] + [x.get("obra") for x in c.get("elementos", [])]:
            if o:
                if o not in ob: e.append(f"{s}: obra sem cadastro: {o}")
                us.setdefault(o, set()).add(c.get("estacao") or c.get("grupo") or s)
    e += [f"obra repetida em lugares diferentes: {o}" for o, v in us.items() if len(v) > 1]
    if m == "fora_mesa": e += _fora(p)
    if m == "dores_luz":
        if not p.get("luz") or len(p["luz"]) != 2: e.append("luz [x,y] obrigatoria: o ponto dourado tem posicao fixa")
        if not any(c.get("verso") for c in p["cenas"].values()): e.append("falta cena com verso: o amanhecer acontece no versiculo")
    if m == "historias_pintura":
        t = [c.get("tipo") for c in p["cenas"].values()]
        if t[:1] != ["revelar"]: e.append("a primeira cena deve ser 'revelar' (rosto visivel desde o primeiro quadro)")
        if not p.get("passagem"): e.append("passagem biblica obrigatoria")
    return e


def _fora(p):
    e = []; vivos = []; verso = _n(p.get("versiculo", ""))
    if not verso: e.append("versiculo obrigatorio")
    cs = list(p["cenas"].values())
    if len({tuple(v) for v in p.get("estacoes", {}).values()}) < 5: e.append("menos de 5 estacoes na mesa: fica parado")
    if not any(x["e"] == "pagina" for c in cs for x in c.get("elementos", [])): e.append("falta a pagina com o texto biblico")
    for s, c in p["cenas"].items():
        if c.get("estacao") not in p.get("estacoes", {}): e.append(f"{s}: estacao inexistente")
        for x in c.get("elementos", []):
            if x["e"] in ("recorte", "foto", "tira", "pagina", "etiqueta") and x.get("y", 0) < LOGO_BAIXO: e.append(f"{s}: {x['e']} em y={x.get('y')} invade a logo (minimo {LOGO_BAIXO})")
            if x["e"] == "tira":
                if x["y"] > 1290: e.append(f"{s}: tira {x['texto']!r} invade a legenda")
                if x["texto"] != x["texto"].upper(): e.append(f"{s}: tira em maiusculas")
                vivos.append(x)
    fim = p.get("frase_final")   # o que fica escrito na virada tem de estar no versiculo
    if fim is None: e.append("frase_final obrigatoria (texto que sobra na virada)")
    elif verso and _n(fim) not in verso: e.append(f"frase_final difere do versiculo: {fim!r}")
    return e


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["check"]: x = conferir(); print("\n".join(x) or "MOTORES_SELO_OK " + ", ".join(f"{m} v{s['versao']}" for m, s in selos().items())); sys.exit(bool(x))
    elif a[:1] == ["selar"] and len(a) == 3: print(selar(a[1], a[2]))
    elif a[:1] == ["plano"]: x = validar(json.loads(Path(a[1]).read_text(encoding="utf8"))); print("\n".join(x) or "PLANO_OK"); sys.exit(bool(x))
    else: sys.exit(__doc__)
