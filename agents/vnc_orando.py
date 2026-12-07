"""VNC -> quadro ORANDO COM O VERBO (isolado dos motores DORES/FORA). Entrada: run/orando.json.
  {"mode": "check|upload|ig|fb|drive", "id": "O1", "nonce": "...", + conforme o modo}
  check   confere o mp4 (sha256 aprovado) clonando a branch publica do render; nao envia nada.
  upload  envia mp4 e capa ao Cloudinary (hospedagem; nao publica em rede). public_id estavel por sha.
  ig      publica 1 Reel COM CAPA e rotulo de IA. Exige liberado_pelo_dono=true. "publicar_em" (ISO UTC) como no motor; "dry_run": true so espera/valida.
  fb      agenda 1 Reel na Pagina (video_state SCHEDULED) e define a capa. Exige liberado_pelo_dono=true e "quando" (ISO com fuso).
Segredos: IG_TOKEN, CLOUDINARY_CLOUD_NAME/API_KEY/API_SECRET (so os de IG/Cloudinary; nunca impressos). Legenda = base + convite das outras redes + hashtags.
Reusa funcoes dos modulos existentes sem altera-los."""
import hashlib, json, os, subprocess, sys, tempfile, time, urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CFG_PACOTE = ROOT / "publicacao/orando.json"


class OrandoError(RuntimeError):
    pass


def pacote(i):
    d = json.load(open(CFG_PACOTE, encoding="utf8"))
    if i not in d:
        raise OrandoError(f"id desconhecido: {i}")
    return d[i]


def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def public_ids(i, p, capa_bytes):
    sv = p["video"]["sha256"]
    return f"orando/{i.lower()}-{sv[:10]}", f"orando/{i.lower()}-capa-{hashlib.sha256(capa_bytes).hexdigest()[:10]}"


def legenda(rede, p):
    from agents.vnc_pipeline_gate import convite_redes
    corpo = f"{p['base']}\n\n{convite_redes(rede)}\n\n{p['hashtags']}"
    return corpo if rede == "youtube" else f"{p['titulo']}\n\n{corpo}"


def baixar_video(p, destino):
    v = p["video"]
    subprocess.run(["git", "clone", "-q", "--depth", "1", "-b", v["branch"], f"https://github.com/{v['repo']}.git", destino], check=True)
    arq = Path(destino) / v["arquivo"]
    if sha256(arq) != v["sha256"]:
        raise OrandoError("sha256 do mp4 difere do aprovado; nada enviado")
    return arq


def urls(i, p):
    cloud = os.environ["CLOUDINARY_CLOUD_NAME"]
    capa_bytes = (ROOT / p["capa"]).read_bytes()
    vid, cap = public_ids(i, p, capa_bytes)
    return vid, cap, f"https://res.cloudinary.com/{cloud}/video/upload/{vid}.mp4", f"https://res.cloudinary.com/{cloud}/image/upload/{cap}.jpg"


def modo_check(i):
    p = pacote(i)
    with tempfile.TemporaryDirectory() as t:
        arq = baixar_video(p, t + "/r")
        return {"id": i, "mp4_bytes": arq.stat().st_size, "sha256_ok": True, "capa_bytes": (ROOT / p["capa"]).stat().st_size}


def modo_upload(i):
    from agents import vnc_media as m
    cloud = os.environ.get("CLOUDINARY_CLOUD_NAME", ""); key = os.environ.get("CLOUDINARY_API_KEY", ""); sec = os.environ.get("CLOUDINARY_API_SECRET", "")
    if not (cloud and key and sec):
        raise OrandoError("credenciais Cloudinary ausentes")
    p = pacote(i)
    vid, cap, vurl, curl = urls(i, p)
    with tempfile.TemporaryDirectory() as t:
        arq = baixar_video(p, t + "/r")
        if arq.stat().st_size > m.LIMITE_BYTES:
            raise OrandoError("mp4 acima do limite do plano gratis")
        m.enviar(arq, vid, cloud, key, sec)
        m.enviar_capa(ROOT / p["capa"], cap, cloud, key, sec)
        return {"id": i, "video": vurl, "capa": curl, "conf_video": m.conferir_url(vurl, arq.stat().st_size), "conf_capa": m.conferir_url(curl, (ROOT / p["capa"]).stat().st_size)}


def modo_ig(cfg):
    from agents import vnc_instagram as ig
    if cfg.get("liberado_pelo_dono") is not True:
        raise OrandoError("BLOQUEADO: falta liberado_pelo_dono=true")
    token = os.environ.get("IG_TOKEN", "")
    if not token:
        raise OrandoError("IG_TOKEN ausente")
    p = pacote(cfg["id"])
    _, _, video, capa = urls(cfg["id"], p)
    esp = ig.espera_s(cfg)
    if esp:
        print(f"VNC_ORANDO_IG_AGUARDANDO {esp}s ate {cfg['publicar_em']}", flush=True); time.sleep(esp)
    if cfg.get("dry_run") is True:
        return {"dry_run": True, "video": video, "capa": capa, "legenda": legenda("instagram", p)}
    _, _, ig_id, _ = ig.achar_conta(token)
    c = ig._call("POST", f"{ig_id}/media", token, {"media_type": "REELS", "video_url": video, "cover_url": capa, "caption": legenda("instagram", p), "share_to_feed": "true", "is_ai_generated": "true"})
    cid, estado = c["id"], None
    for _ in range(60):
        estado = ig._call("GET", cid, token, {"fields": "status_code,status"}).get("status_code"); print("container", cid, estado, flush=True)
        if estado in ("FINISHED", "ERROR", "EXPIRED"):
            break
        time.sleep(10)
    if estado != "FINISHED":
        raise OrandoError(f"container nao ficou pronto: {estado}")
    mid = ig._call("POST", f"{ig_id}/media_publish", token, {"creation_id": cid})["id"]
    info = ig._call("GET", mid, token, {"fields": "permalink,media_product_type"})
    return {"id": cfg["id"], "ig_media_id": mid, "permalink": info.get("permalink"), "tipo": info.get("media_product_type")}


def modo_fb(cfg):
    from agents import vnc_facebook as fb
    if cfg.get("liberado_pelo_dono") is not True:
        raise OrandoError("BLOQUEADO: falta liberado_pelo_dono=true")
    token = os.environ.get("IG_TOKEN", "")
    if not token:
        raise OrandoError("IG_TOKEN ausente")
    p = pacote(cfg["id"])
    _, _, video, capa = urls(cfg["id"], p)
    ts = fb.epoch(cfg["quando"])
    if not (time.time() + 600 <= ts <= time.time() + 29 * 86400):
        raise OrandoError("horario fora da janela da API (10 min a 29 dias)")
    _, _, ptoken, _ = fb.token_da_pagina(token)
    if not ptoken:
        raise OrandoError("sem token de Pagina")
    ini = fb._call("POST", f"{fb.PAGE_ID}/video_reels", ptoken, {"upload_phase": "start"})
    vid, up = ini["video_id"], ini["upload_url"]
    fb._call("POST", up, ptoken, {}, headers={"file_url": video, "Content-Type": "application/octet-stream"})
    fin = fb._call("POST", f"{fb.PAGE_ID}/video_reels", ptoken, {"upload_phase": "finish", "video_id": vid, "video_state": "SCHEDULED", "scheduled_publish_time": str(ts), "description": legenda("facebook", p), "title": p["titulo"]})
    out = {"id": cfg["id"], "quando": cfg["quando"], "video_id": vid, "resposta": fin}
    img = urllib.request.urlopen(urllib.request.Request(capa), timeout=60).read()
    corpo, ct = fb._multipart({"is_preferred": "true"}, "capa.jpg", img)
    req = urllib.request.Request(f"{fb.GRAPH}/{vid}/thumbnails", data=corpo, method="POST", headers={"Authorization": f"Bearer {ptoken}", "Content-Type": ct})
    try:
        out["capa"] = json.loads(urllib.request.urlopen(req, timeout=120).read().decode() or "{}")
    except Exception as e:  # capa e melhor esforco: o agendamento ja existe
        out["capa_erro"] = str(e)[:200]
    return out


def modo_drive(i, cfg):
    """Copia mp4, capa e legendas para Drive/VERBO NO CHAO/ESTOQUE/QUADRO - ORANDO COM O VERBO/<pasta> (episodio novo nasce em ESTOQUE; "destino":"POSTADOS" so depois de publicado nas 4 redes). "corrigir_postados": true move do POSTADOS para o ESTOQUE uma pasta gravada errada."""
    from agents import vnc_drive as d
    if cfg.get("liberado_pelo_dono") is not True:
        raise OrandoError("BLOQUEADO: falta liberado_pelo_dono=true")
    if not all(os.environ.get(k) for k in ("GDRIVE_CLIENT_ID", "GDRIVE_CLIENT_SECRET", "GDRIVE_REFRESH_TOKEN")):
        raise OrandoError("segredos GDRIVE_* ausentes")
    p = pacote(i)
    dest = "POSTADOS" if cfg.get("destino") == "POSTADOS" else d.ESTOQUE
    pasta = f"{d.ROOT_NAME}/{dest}/QUADRO - ORANDO COM O VERBO/{p['pasta']}"
    env = d.rclone_env()
    if cfg.get("corrigir_postados") and dest == d.ESTOQUE:
        d.rc(["mkdir", f"gd:{d.ROOT_NAME}/{d.ESTOQUE}/QUADRO - ORANDO COM O VERBO"], env)
        d.rc(["moveto", f"gd:{d.ROOT_NAME}/POSTADOS/QUADRO - ORANDO COM O VERBO/{p['pasta']}", f"gd:{pasta}"], env)
    texto = "\n\n".join(f"== {r.upper()} ==\n{p['titulo'] if r != 'tiktok' else ''}\n{legenda(r, p)}".replace("\n\n\n", "\n") for r in ("tiktok", "instagram", "youtube", "facebook"))
    with tempfile.TemporaryDirectory() as t:
        arq = baixar_video(p, t + "/r")
        d.rc(["mkdir", f"gd:{pasta}"], env)
        d.rc(["copyto", str(arq), f"gd:{pasta}/{p['pasta']}.mp4"], env)
        d.rc(["copyto", str(ROOT / p["capa"]), f"gd:{pasta}/{p['pasta']} - CAPA.jpg"], env)
        tx = Path(t) / "leg.txt"; tx.write_text(texto, encoding="utf8")
        d.rc(["copyto", str(tx), f"gd:{pasta}/{p['pasta']} - LEGENDAS DE POSTAGEM.txt"], env)
        ids = {x["Name"]: x["ID"] for x in json.loads(d.rc(["lsjson", "--dirs-only", f"gd:{d.ROOT_NAME}/{dest}/QUADRO - ORANDO COM O VERBO"], env) or "[]")}
    return {"id": i, "pasta": pasta, "arquivos": 3, "link": f"https://drive.google.com/drive/folders/{ids.get(p['pasta'])}" if ids.get(p["pasta"]) else "(id nao encontrado)"}


MODOS = ("check", "upload", "ig", "fb", "drive")


def main(argv=None):
    cfg = json.load(open(ROOT / "run/orando.json", encoding="utf8"))
    mode = (argv or [cfg.get("mode", "check")])[0]
    if mode not in MODOS:
        print("modo invalido"); return 2
    try:
        out = modo_check(cfg["id"]) if mode == "check" else modo_upload(cfg["id"]) if mode == "upload" else modo_ig(cfg) if mode == "ig" else modo_fb(cfg) if mode == "fb" else modo_drive(cfg["id"], cfg)
        print("VNC_ORANDO " + json.dumps(out, ensure_ascii=False, indent=1)); return 0
    except (OrandoError, KeyError, subprocess.CalledProcessError) as e:
        print("VNC_ORANDO_ERRO", repr(e)[:400]); return 1


if __name__ == "__main__":
    sys.exit(main())
