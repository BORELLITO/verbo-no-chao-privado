"""Som dos tres quadros. Regras e raciocinio: som/INSTRUCOES.md
  python tools/vnc_som.py criar <EP> [--conjunto x] [--nonce x]   contrato novo com sorteio (depois: escrever ideia, funcao e porque de cada cena)
  python tools/vnc_som.py sortear <EP> [--nonce x]                sorteia de novo mantendo ideia, funcoes e porques
  python tools/vnc_som.py assinar <EP>                            fecha o contrato depois de editar
  python tools/vnc_som.py validar <EP>                            trava (tambem roda na pre-voz e na montagem)
  python tools/vnc_som.py estilo [FORA|DORES|HDB]                 conjuntos, funcoes e o que ja foi usado
  python tools/vnc_som.py ouvir <EP> <pasta arte-build> <saida.mp4> [--contrato x.json]   refaz so o som de um video pronto, para escutar (nao mexe na imagem)"""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from som import contrato as C, compositor as K


def main(a):
    if not a: print(__doc__); return 1
    op = lambda k: a[a.index(k) + 1] if k in a else None; ep = a[1] if len(a) > 1 else None
    if a[0] == "criar": c = C.criar(ep, conjunto=op("--conjunto"), nonce=op("--nonce") or ""); print("VNC_SOM_CRIADO", ep, c["quadro"], c["sorteio"]["conjunto"], c["sorteio"]["tom"], c["assinatura"])
    elif a[0] in ("sortear", "assinar"):
        c = C.ler(C.arq(ep)); assert not c.get("trilha_aprovada"), "trilha ja aprovada pelo dono"
        if a[0] == "sortear": c["sorteio"], c["efeitos"] = C.sortear(ep, c["quadro"], c["cenas"], nonce=op("--nonce") or "", conjunto=op("--conjunto"))
        else:
            for k, x in c["cenas"].items():
                l = K.estilos()["funcoes"][x["funcao"]]["h"]
                if c["sorteio"]["harmonia"].get(k) not in l: c["sorteio"]["harmonia"][k] = l[(c["sorteio"]["semente"] + int(k[1:])) % len(l)]
        c["assinatura"] = K.assinatura(c); C.arq(ep).write_text(json.dumps(c, ensure_ascii=False, indent=1) + "\n", encoding="utf8"); print("VNC_SOM_ASSINADO", ep, c["assinatura"])
    elif a[0] == "validar":
        f = C.R / f"episodes/{ep}.json"; e = C.validar(ep, C.ler(f) if f.exists() else None); print("\n".join(e) or f"SOM_OK {ep}"); return bool(e)
    elif a[0] == "estilo":
        E = K.estilos()
        for q in ([ep] if ep else ["FORA", "DORES", "HDB"]):
            ant = C.anteriores("", q); print(f"== {q}: {E[q]['nome']}. {E[q]['ideia']}\n   conjuntos:", ", ".join(f"{k} ({sum(c['sorteio']['conjunto'] == k for c in ant)}x)" for k in E[q]["conjuntos"]), "\n   ultimos:", ", ".join(f"{c['episodio']} {c['sorteio']['conjunto']}/{c['sorteio']['tom']}" for c in ant[-4:]) or "nenhum")
        print("funcoes:", "; ".join(f"{k} = {v['diz']}" for k, v in E["funcoes"].items()))
    elif a[0] == "ouvir": print(ouvir(ep, Path(a[2]), Path(a[3]), op("--contrato")))
    else: print(__doc__); return 1
    return 0


def eventos(ep, tempos, pasta):
    """Momentos dos efeitos, calculados pelo proprio motor com imagens neutras (nao renderiza video)."""
    import numpy as np
    from PIL import Image
    from motores.nucleo import render as M
    im = pasta / "neutra.jpg"; Image.fromarray(np.random.default_rng(1).integers(60, 200, (1500, 2000, 3), dtype=np.uint8)).save(im); d = pasta / "motor"; pg = M.Pagina(d, M.montar(C.ler(C.R / f"contracts/arte_{ep}.json"), lambda k: im, d), tempos); ev = pg.ev; pg.fim(); return ev


def ouvir(ep, art, saida, contrato=None):
    import tempfile
    import imageio_ffmpeg
    from agents.vnc_master_build import probe
    from som import mesa as M
    c = C.ler(contrato or C.arq(ep)); t = C.ler(art / "palavras.json"); w = Path(tempfile.mkdtemp(prefix="ouvir_")); ev = C.ler(art / "eventos.json") if (art / "eventos.json").exists() else eventos(ep, t, w); T = round(probe(art / "master.mp4")["dur"], 2)
    m = M.finalizar(art / "master.mp4", saida, c, C.R / f"assets/voice/{ep}.mp3", t, ev, T, imageio_ffmpeg.get_ffmpeg_exe(), Path(tempfile.gettempdir()) / "vnc_efeitos", C.ler(C.R / f"contracts/arte_{ep}.json").get("montagem"), C.musica_pronta(c)); m.pop("log"); return m


if __name__ == "__main__": sys.exit(main(sys.argv[1:]))
