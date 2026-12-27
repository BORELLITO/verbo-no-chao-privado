#!/usr/bin/env python3
"""Trava: 1 obra = 1 vez, em TODOS os episodios dos tres quadros. Uso: python tools/vnc_obras_repetidas.py [EP]    (exit 1 se repetir)
Auditoria de 27/12/2026: a versao antiga comparava so o nome do arquivo e so os 6 ultimos planos; 9 obras voltaram com outro arquivo da mesma pintura.
Agora compara arquivo, codigo do museu (SK-A-1802, RP-P-OB-...) e autor + titulo (ou autor + nome do arquivo).
E uma peneira pela ficha: outra foto da mesma pintura, com autor e titulo cadastrados de outro jeito, ainda pede olho.
Mesmo tema do mesmo autor, mas pintura diferente: registrar o par em contracts/vnc_obras_aceitas_v1.json com o motivo, depois de olhar as duas."""
import difflib, json, pathlib, re, sys, unicodedata, urllib.parse as u
R = pathlib.Path(__file__).resolve().parent.parent
ACEITAS = "contracts/vnc_obras_aceitas_v1.json"
COMUNS = set("jpg jpeg png tif file wikimedia commons project google art museum rijksmuseum the and with from after circa van der den het een titel object serietitel gravura detalhe cerca para com dos das uma cropped harmensz rijn museo prado old print national gallery".split())
MUSEU = {"rijksmuseum", "anonimo", "desconhecido", "escola"}   # quem guarda ou generico: nao identifica a obra


def _n(s): return re.sub(r"[^a-z0-9 ]", " ", unicodedata.normalize("NFD", s or "").encode("ascii", "ignore").decode().lower())
def _p(s): return {w for w in _n(s).split() if len(w) > 2 and w not in COMUNS and not w.isdigit()}
def chave(url): return u.unquote(url.split("/")[-1].split("?")[0]).replace("_", " ").lower()


def codigos(nome): return set(re.findall(r"\b(?:rp-[a-z]-[a-z0-9.-]*\d|sk-[a-z]-\d+|dp-?\d{5,}|ng\.[a-z]\.\d+)", nome))


def ficha(o):
    f = chave(o["url"]); a = {w for w in _p(o.get("autor")) if len(w) > 3} - MUSEU; t = _n(re.sub(r"\(.*?\)", " ", o.get("titulo") or "")).split()
    return {"arquivo": f, "codigos": codigos(f), "autor": a, "titulo": " ".join(t), "palavras": _p(o.get("titulo")), "nome": _p(f) - a}


def mesma(a, b):
    """Motivo pelo qual as duas fichas parecem a mesma obra, ou None."""
    if a["arquivo"] == b["arquivo"]: return "mesmo arquivo"
    if a["codigos"] & b["codigos"]: return "mesmo codigo do museu: " + ", ".join(sorted(a["codigos"] & b["codigos"]))
    igual = difflib.SequenceMatcher(None, a["titulo"], b["titulo"]).ratio() if a["titulo"] else 0
    if a["codigos"] and b["codigos"]:   # codigos diferentes = pecas diferentes, salvo outra impressao da mesma gravura
        return "mesmo titulo com outro codigo (outra impressao da mesma gravura?)" if igual >= .92 and (a["autor"] & b["autor"] or not a["autor"] and not b["autor"]) else None
    if not a["autor"] & b["autor"]: return None
    if igual >= .75: return "mesmo autor e titulo"
    c = a["nome"] & b["nome"]; m = min(len(a["nome"]), len(b["nome"]))
    if len(c) >= 2 and len(c) >= .6 * m: return "mesmo autor e nome de arquivo: " + ", ".join(sorted(c))
    c = {w for w in a["palavras"] & b["palavras"] if len(w) >= 9}
    return "mesmo autor e palavra do titulo: " + ", ".join(sorted(c)) if c else None


def obras(d):
    """Obras realmente usadas no plano (cenas, capa e pessoa)."""
    ids = set()
    def ver(x):
        if isinstance(x, str) and x in d["obras"]: ids.add(x)
        elif isinstance(x, dict): [ver(v) for v in x.values()]
        elif isinstance(x, list): [ver(v) for v in x]
    for k in ("cenas", "capa", "pessoa"): ver(d.get(k) or {})
    return {i: ficha(d["obras"][i]) for i in sorted(ids) if d["obras"][i].get("url")}


def aceitos(root=R):
    f = root / ACEITAS; return {frozenset(x["obras"]) for x in json.loads(f.read_text(encoding="utf8"))["pares"]} if f.exists() else set()


def conferir(p, root=R, planos=None):
    """[(obra anterior, obra deste plano, motivo)]. So olha os episodios ANTERIORES: um novo nunca reprova um antigo."""
    num = lambda e: int(re.search(r"\d+", str(e or "E9999")).group()); ok = aceitos(root); n = num(p.get("episode")); r = []
    planos = planos or [json.loads(f.read_text(encoding="utf8")) for f in (root / "contracts").glob("arte_E*.json")]; meu = obras(p) if p.get("obras") else {}
    for d in sorted((d for d in planos if num(d["episode"]) < n), key=lambda d: num(d["episode"])):
        for j, y in obras(d).items(): r += [(j, i, m) for i, x in meu.items() if frozenset((i, j)) not in ok for m in [mesma(x, y)] if m]
    return r


def repetidas(root=R, ep=None):
    ps = [json.loads(f.read_text(encoding="utf8")) for f in (root / "contracts").glob("arte_E*.json")]
    return [x for p in sorted(ps, key=lambda p: int(p["episode"][1:])) if ep in (None, p["episode"]) for x in conferir(p, root, ps)]


if __name__ == "__main__":
    a = [x for x in sys.argv[1:] if re.fullmatch(r"E\d+", x)]; rep = repetidas(ep=a[0] if a else None)
    for i, j, m in rep: print("OBRA_REPETIDA", i, j, "-", m)
    if rep: print(f"Trocar a obra. Se forem pinturas DIFERENTES (olhar as duas), registrar o par em {ACEITAS} com o motivo.")
    print("VNC_OBRAS", "REPETIDAS" if rep else "OK"); sys.exit(1 if rep else 0)
