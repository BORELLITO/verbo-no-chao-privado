#!/usr/bin/env python3
"""Trava: nenhuma obra (arte) repetida entre os episodios recentes. Uso: python tools/vnc_obras_repetidas.py [EP] [--janela 6]
Exit 1 se EP (ou qualquer par na janela) repetir obra."""
import collections, glob, json, pathlib, re, sys, urllib.parse as u
R = pathlib.Path(__file__).resolve().parent.parent

def chave(url):
    return u.unquote(url.split("/")[-1].split("?")[0]).replace("_", " ").lower()

def obras(path):
    d = json.loads(path.read_text(encoding="utf8")); ids = set()
    def walk(x):
        if isinstance(x, str) and x in d["obras"]: ids.add(x)
        elif isinstance(x, dict): [walk(v) for v in x.values()]
        elif isinstance(x, list): [walk(v) for v in x]
    walk(d.get("cenas", {})); walk(d.get("capa", {}))
    return {chave(d["obras"][i]["url"]) for i in ids if d["obras"][i].get("url")}

# par aprovado pelo dono em 23/12 antes desta trava existir (DORES 20 e FORA 17)
ACEITAS = {("jean-baptiste siméon chardin 003.jpg", "E36", "E37")}

def repetidas(root=R, janela=6):
    planos = sorted(glob.glob(str(root / "contracts/arte_E*.json")), key=lambda f: int(re.search(r"E(\d+)", pathlib.Path(f).name).group(1)))[-janela:]
    uso = collections.defaultdict(set)
    for f in planos:
        ep = pathlib.Path(f).stem.split("_")[1]
        for k in obras(pathlib.Path(f)): uso[k].add(ep)
    return {k: sorted(v) for k, v in uso.items() if len(v) > 1 and (k, *sorted(v)) not in ACEITAS}

if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    jan = int(sys.argv[sys.argv.index("--janela") + 1]) if "--janela" in sys.argv else 6
    ep = args[0] if args and args[0].startswith("E") else None
    rep = {k: v for k, v in repetidas(janela=jan).items() if not ep or ep in v}
    for k, v in rep.items(): print("OBRA_REPETIDA", ",".join(v), k)
    print("VNC_OBRAS", "REPETIDAS" if rep else "OK")
    sys.exit(1 if rep else 0)
