"""VNC -> Drive: arrumacao pontual (runner). run/drive.json {"mode":"arrumar","mover":[[de,para]],"enviar":["E34"],"liberado_pelo_dono":true}
mover: pasta ou arquivo dentro de VERBO NO CHAO; nunca apaga nem sobrescreve (destino existente = pula).
enviar: coloca no ESTOQUE video+capa (Cloudinary proprio), .srt (publicacao/srt) e legendas de postagem de um episodio; nao publica."""
import json, tempfile, urllib.request
from pathlib import Path

from agents import vnc_drive as D

ROOT = Path(__file__).resolve().parents[1]
CDN = "https://res.cloudinary.com/pyeqnvoh"


def _nomes(pasta, env):
    try:
        return {d["Name"] for d in json.loads(D.rc(["lsjson", f"gd:{pasta}"], env) or "[]")}
    except SystemExit:
        return set()


def _tem(path, env):
    pai, _, nome = path.rpartition("/")
    return nome in _nomes(pai, env)


def mover(pares, env):
    res = []
    for de, para in pares:
        for p in (de, para):
            if not p.startswith(D.ROOT_NAME + "/") or ".." in p:
                raise ValueError(f"caminho fora de {D.ROOT_NAME}: {p}")
        if _tem(para, env):
            r = "destino_ja_existe"
        elif not _tem(de, env):
            r = "origem_nao_encontrada"
        else:
            D.rc(["mkdir", f"gd:{para.rpartition('/')[0]}"], env)
            D.rc(["moveto", f"gd:{de}", f"gd:{para}"], env)
            r = "movido"
        res.append({"de": de, "para": para, "resultado": r})
    return res


def enviar(eps, env):
    midia = json.loads((ROOT / "publicacao/midia_v1.json").read_text(encoding="utf8"))
    ids = {}
    for bloco in midia.values():
        if isinstance(bloco, dict):
            for k, v in bloco.items():
                if isinstance(v, str):
                    ids.setdefault(k, []).append(v)
    res = []
    tmp = Path(tempfile.mkdtemp())
    for ep in eps:
        cfg = json.loads((ROOT / f"episodes/{ep}.json").read_text(encoding="utf8"))
        p = D.plan(cfg)
        pasta = D.pasta_episodio(p)
        video = next(i for i in ids[ep] if "-capa-" not in i)
        capa = next(i for i in ids[ep] if "-capa-" in i)
        urllib.request.urlretrieve(f"{CDN}/video/upload/{video}.mp4", tmp / "v.mp4")
        urllib.request.urlretrieve(f"{CDN}/image/upload/{capa}.jpg", tmp / "c.jpg")
        (tmp / "l.txt").write_text(D.posting_text(cfg, p), encoding="utf8")
        src = {"video": tmp / "v.mp4", "cover": tmp / "c.jpg", "posting": tmp / "l.txt", "srt": ROOT / f"publicacao/srt/{ep}.srt"}
        D.rc(["mkdir", f"gd:{pasta}"], env)
        ja = _nomes(pasta, env)
        for k, f in src.items():
            if p["files"][k] not in ja:
                D.rc(["copyto", str(f), f"gd:{pasta}/{p['files'][k]}"], env)
        res.append({"ep": ep, "pasta": pasta, "arquivos": sorted(_nomes(pasta, env))})
    return res


def main(cfg, env):
    if cfg.get("liberado_pelo_dono") is not True:
        print("ERRO: BLOQUEADO: falta liberado_pelo_dono=true"); return 1
    print("VNC_DRIVE_ARRUMAR_MOVER", json.dumps(mover(cfg.get("mover") or [], env), ensure_ascii=False, indent=1))
    print("VNC_DRIVE_ARRUMAR_ENVIAR", json.dumps(enviar(cfg.get("enviar") or [], env), ensure_ascii=False, indent=1))
    return 0
