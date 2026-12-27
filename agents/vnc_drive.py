"""VNC -> Google Drive (runner only). Envia os arquivos FINAIS de um episodio para a pasta certa do Drive do dono.
- Pastas (desde 25/11): VERBO NO CHÃO / ESTOQUE / (QUADRO - DORES DA VIDA | QUADRO - FORA DO CONTEXTO) / EPISÓDIO N - TITULO. Episodio novo nasce em ESTOQUE; vai para POSTADOS so pelo vnc_drive_organizar, depois de publicado nas 4 redes. Cria o que faltar; reenvio sobrescreve pelo nome (sem duplicar).
- Acesso OAuth escopo drive (desde 08/12/2026, cliente vnc-drive-2): o app enxerga o Drive inteiro; usar so VERBO NO CHAO. Nada e publicado; o link devolvido e privado (so o dono abre).
- Segredos (GitHub): GDRIVE_CLIENT_ID, GDRIVE_CLIENT_SECRET, GDRIVE_REFRESH_TOKEN. Sem eles: DRIVE_NAO_CONFIGURADO e sai sem erro.
- DRIVE_DRY_RUN=1: so imprime o plano (nenhuma chamada ao Drive)."""
import json, os, re, subprocess, sys
from pathlib import Path

ROOT_NAME = "VERBO NO CHÃO"
ESTOQUE = "ESTOQUE"


def pasta_episodio(p):
    """Pasta onde um episodio NOVO e gravado: ESTOQUE/<QUADRO>/<EPISODIO> (pura, testada)."""
    return f"{ROOT_NAME}/{ESTOQUE}/{p['quadro']}/{p['folder']}"


def _cap(t):
    t = t.strip()
    return t[:1].upper() + t[1:]


def plan(cfg):
    """Nomes de pasta/arquivos vindos do registro unico (contracts/vnc_numeracao_v1.json via agents.vnc_naming). Funcao pura, testada.
    Padrao do dono: QUADRO - <NOME> / EPISÓDIO <N> - <TITULO EM MAIUSCULAS> / <mesmo nome>.mp4|.srt| - CAPA.jpg| - LEGENDAS DE POSTAGEM.txt"""
    from agents import vnc_naming as N
    ep = cfg["id"]; e = N.entry(ep); b = N.base(ep)
    return {"quadro": N.quadro_nome(ep), "folder": b, "base": b, "label": f"EPISÓDIO {e['numero']}", "title": e["titulo"], "ref": cfg["reference"], "files": N.files(ep)}


def posting_text(cfg, p):
    """Fonte unica: o mesmo arquivo que o agente-mestre imprime no chat (vnc_pipeline_gate.render_posting_file)."""
    from agents.vnc_pipeline_gate import render_posting_file
    return render_posting_file(cfg["id"], cfg)


def rclone_env(env=None):
    e = dict(os.environ if env is None else env)
    e.update({"RCLONE_CONFIG_GD_TYPE": "drive", "RCLONE_CONFIG_GD_CLIENT_ID": e["GDRIVE_CLIENT_ID"], "RCLONE_CONFIG_GD_CLIENT_SECRET": e["GDRIVE_CLIENT_SECRET"],
              "RCLONE_CONFIG_GD_SCOPE": "drive",
              "RCLONE_CONFIG_GD_TOKEN": json.dumps({"access_token": "", "token_type": "Bearer", "refresh_token": e["GDRIVE_REFRESH_TOKEN"], "expiry": "2000-01-01T00:00:00Z"})})
    return e


def diag_token(env):
    """Diagnostico SEGURO do token (nao imprime segredo): formato, tamanho e o erro devolvido pelo Google ao trocar o refresh token."""
    import urllib.parse, urllib.request, urllib.error
    rt, cid, cs = env["GDRIVE_REFRESH_TOKEN"], env["GDRIVE_CLIENT_ID"], env["GDRIVE_CLIENT_SECRET"]
    info = {"client_id_inicio": cid[:12], "client_id_fim": cid[-28:], "refresh_len": len(rt), "refresh_comeca_1//": rt.startswith("1//"),
            "refresh_tem_espaco_ou_quebra": rt != rt.strip() or any(c.isspace() for c in rt), "secret_len": len(cs), "secret_tem_espaco": cs != cs.strip()}
    try:
        data = urllib.parse.urlencode({"client_id": cid.strip(), "client_secret": cs.strip(), "refresh_token": rt.strip(), "grant_type": "refresh_token"}).encode()
        with urllib.request.urlopen(urllib.request.Request("https://oauth2.googleapis.com/token", data=data), timeout=30) as r:
            info["http"] = r.status; info["resultado"] = "token_ok"
    except urllib.error.HTTPError as e:
        try: j = json.loads(e.read().decode("utf8"))
        except Exception: j = {}  # noqa
        info.update({"http": e.code, "error": j.get("error"), "error_description": j.get("error_description")})
    except Exception as e:  # noqa
        info["falha_rede"] = repr(e)[:120]
    print("VNC_DRIVE_TOKEN_DIAG", json.dumps(info, ensure_ascii=False))


def rc(args, env):
    r = subprocess.run(["rclone"] + args, env=env, capture_output=True, text=True)
    if r.returncode != 0:
        raise SystemExit(f"VNC_DRIVE_ERRO rclone {args[0]}: {r.stderr.strip()[:400]}")
    return r.stdout


def faltando(nomes, p):
    """Arquivos obrigatorios do episodio que NAO estao na pasta do Drive (video, srt, capa, legendas de postagem)."""
    return [p["files"][k] for k in ("video", "srt", "cover", "posting") if p["files"][k] not in set(nomes)]


def main(ep, build_dir, cover_dir):
    cfg = json.loads(Path(f"episodes/{ep}.json").read_text(encoding="utf8"))
    p = plan(cfg)
    src = {"video": Path(build_dir) / "master.mp4", "srt": Path(build_dir) / "captions.srt", "cover": Path(cover_dir) / "vertical.jpg"}
    path = pasta_episodio(p)
    print("VNC_DRIVE_PLANO", json.dumps({"pasta": path, "arquivos": p["files"], "presentes": {k: v.exists() for k, v in src.items()}}, ensure_ascii=False))
    if os.environ.get("DRIVE_DRY_RUN") == "1":
        print("VNC_DRIVE_DRY_RUN"); return 0
    if not all(os.environ.get(k) for k in ("GDRIVE_CLIENT_ID", "GDRIVE_CLIENT_SECRET", "GDRIVE_REFRESH_TOKEN")):
        print("VNC_DRIVE_NAO_CONFIGURADO: faltam os segredos GDRIVE_*; nada enviado"); return 0
    env = rclone_env(); sent = []
    diag_token(os.environ)
    rc(["mkdir", f"gd:{path}"], env)
    if os.environ.get("VNC_DRIVE_LEGENDAS") == "1":
        # so o arquivo de LEGENDAS DE POSTAGEM (texto regenerado do registro vigente); nao toca em video, capa nem .srt
        tmp = Path("/tmp/posting.txt"); tmp.write_text(posting_text(cfg, p), encoding="utf8")
        rc(["copyto", str(tmp), f"gd:{path}/{p['files']['posting']}"], env)
        print("VNC_DRIVE_LEGENDAS_OK", json.dumps({"enviado": p["files"]["posting"], "bytes": tmp.stat().st_size}, ensure_ascii=False)); return 0
    if os.environ.get("VNC_DRIVE_SEGURO") == "1":
        # so a copia de PUBLICACAO (audio estereo, pico limitado), mesma regra do upload_seguro do Cloudinary; nao toca nos demais arquivos
        from agents import vnc_media
        dst = Path("/tmp/seguro.mp4")
        import imageio_ffmpeg
        cmd = vnc_media.ffmpeg_seguro(src["video"], dst); cmd[0] = imageio_ffmpeg.get_ffmpeg_exe()
        subprocess.run(cmd, check=True)
        nome = p["files"]["video"].rsplit(".", 1)[0] + " - SEGURO.mp4"
        rc(["copyto", str(dst), f"gd:{path}/{nome}"], env)
        print("VNC_DRIVE_SEGURO_OK", json.dumps({"enviado": nome, "bytes": dst.stat().st_size}, ensure_ascii=False)); return 0
    for k, f in src.items():
        if f.exists() and f.stat().st_size > 0:
            rc(["copyto", str(f), f"gd:{path}/{p['files'][k]}"], env); sent.append(p["files"][k])
    tmp = Path("/tmp/posting.txt"); tmp.write_text(posting_text(cfg, p), encoding="utf8")
    rc(["copyto", str(tmp), f"gd:{path}/{p['files']['posting']}"], env); sent.append(p["files"]["posting"])
    parent = f"gd:{ROOT_NAME}/{ESTOQUE}/{p['quadro']}"
    ids = {d["Name"]: d["ID"] for d in json.loads(rc(["lsjson", "--dirs-only", parent], env) or "[]")}
    fid = ids.get(p["folder"])
    print("VNC_DRIVE_OK", json.dumps({"enviados": sent}, ensure_ascii=False))
    try:   # trava: a pasta so e entrega se tiver TUDO (aconteceu no DORES 12: Runflow so de capa enviou capa e legendas sem o video)
        nomes = [d["Name"] for d in json.loads(rc(["lsjson", f"gd:{path}"], env) or "[]")]
        falta = faltando(nomes, p)
        if falta:
            print("VNC_DRIVE_ALERTA_INCOMPLETO", json.dumps(falta, ensure_ascii=False), "- rode o Runflow com gates+build+cover juntos"); return 6
    except Exception as e:  # noqa
        print("VNC_DRIVE_AVISO nao consegui listar a pasta para conferir:", repr(e)[:120])
    print("VNC_DRIVE_LINK", f"https://drive.google.com/drive/folders/{fid}" if fid else "(pasta criada; id nao encontrado)")
    return 0


def nomes_arte(p):
    """Nomes dos arquivos da VERSAO ARTE na pasta do episodio: os da versao aprovada em 14/12 NAO sao tocados (nomes distintos, nunca sobrescreve)."""
    f = p["files"]; ad = lambda n, suf: n.rsplit(".", 1)[0] + suf + "." + n.rsplit(".", 1)[1]
    return {"video": ad(f["video"], " - ARTE"), "srt": ad(f["srt"], " - ARTE"), "cover": ad(f["cover"], " ARTE")}


def main_arte(ep, build_dir, cover_dir):
    """Envia a versao em gravuras/pinturas (aprovada pelo dono) para a pasta do episodio no ESTOQUE, com nomes proprios. Nao publica nada."""
    cfg = json.loads(Path(f"episodes/{ep}.json").read_text(encoding="utf8")); p = plan(cfg); path = pasta_episodio(p); nm = nomes_arte(p)
    src = {"video": Path(build_dir) / "master.mp4", "srt": Path(build_dir) / "captions.srt", "cover": Path(cover_dir) / "vertical.jpg"}
    print("VNC_DRIVE_ARTE_PLANO", json.dumps({"pasta": path, "arquivos": nm, "presentes": {k: v.exists() for k, v in src.items()}}, ensure_ascii=False))
    if os.environ.get("DRIVE_DRY_RUN") == "1" or not all(os.environ.get(k) for k in ("GDRIVE_CLIENT_ID", "GDRIVE_CLIENT_SECRET", "GDRIVE_REFRESH_TOKEN")):
        print("VNC_DRIVE_ARTE_SEM_ENVIO (dry-run ou sem segredos)"); return 0
    assert src["video"].exists() and src["video"].stat().st_size > 1_000_000, "master da versao arte ausente"
    env = rclone_env(); rc(["mkdir", f"gd:{path}"], env); sent = []
    for k, f in src.items():
        if f.exists() and f.stat().st_size > 0: rc(["copyto", str(f), f"gd:{path}/{nm[k]}"], env); sent.append(nm[k])
    nomes = [d["Name"] for d in json.loads(rc(["lsjson", f"gd:{path}"], env) or "[]")]
    if p["files"]["posting"] not in nomes:   # legendas de postagem acompanham o episodio no ESTOQUE; nunca sobrescreve a existente
        tmp = Path("/tmp/posting.txt"); tmp.write_text(posting_text(cfg, p), encoding="utf8")
        rc(["copyto", str(tmp), f"gd:{path}/{p['files']['posting']}"], env); sent.append(p["files"]["posting"]); nomes.append(p["files"]["posting"])
    print("VNC_DRIVE_ARTE_OK", json.dumps({"enviados": sent, "pasta_agora": nomes}, ensure_ascii=False))
    parent = f"gd:{ROOT_NAME}/{ESTOQUE}/{p['quadro']}"
    ids = {d["Name"]: d["ID"] for d in json.loads(rc(["lsjson", "--dirs-only", parent], env) or "[]")}
    print("VNC_DRIVE_LINK", f"https://drive.google.com/drive/folders/{ids[p['folder']]}" if ids.get(p["folder"]) else "(id nao encontrado)")
    return 0


def capa_liberada(ep, root=Path(".")):
    """So a capa que o dono aprovou: video aprovado, arquivo no repo e o MESMO arquivo ja na hospedagem (sha no nome). Devolve (caminho, erros)."""
    import hashlib
    f = root / f"publicacao/capas_arte/{ep}.jpg"; g = root / f"data/linha/{ep}.json"; m = json.loads((root / "publicacao/midia_v1.json").read_text(encoding="utf8"))["capas"].get(ep, "")
    if not f.exists(): return f, ["capa fora de publicacao/capas_arte"]
    e = [] if g.exists() and json.loads(g.read_text(encoding="utf8")).get("dono_aprovou") else ["video sem aprovacao do dono"]
    return f, e + ([] if m.endswith("-" + hashlib.sha256(f.read_bytes()).hexdigest()[:10]) else ["a capa do repo nao e a da hospedagem: rodar upload_capa antes"])


def main_capa(ep):
    """Troca SO a capa na pasta do episodio, sem tocar no video (vale mesmo com o artefato do video vencido). Confere o arquivo depois."""
    import hashlib
    cfg = json.loads(Path(f"episodes/{ep}.json").read_text(encoding="utf8")); p = plan(cfg); path = pasta_episodio(p); nm = nomes_arte(p); f, erros = capa_liberada(ep)
    if erros: print("VNC_DRIVE_CAPA_BLOQUEADA", "; ".join(erros)); return 7
    env = rclone_env(); nomes = [d["Name"] for d in json.loads(rc(["lsjson", f"gd:{path}"], env) or "[]")]
    if nm["video"] not in nomes: print("VNC_DRIVE_CAPA_BLOQUEADA video ausente em", path, nomes); return 7
    rc(["copyto", str(f), f"gd:{path}/{nm['cover']}"], env); la = (rc(["md5sum", f"gd:{path}/{nm['cover']}"], env) or "").split()[:1]; igual = la == [hashlib.md5(f.read_bytes()).hexdigest()]
    print("VNC_DRIVE_CAPA_OK" if igual else "VNC_DRIVE_CAPA_DIFERENTE", path, nm["cover"]); return 0 if igual else 7


if __name__ == "__main__":
    if sys.argv[1] == "capa": sys.exit(main_capa(sys.argv[2]))
    if sys.argv[1] == "arte": sys.exit(main_arte(sys.argv[2], sys.argv[3], sys.argv[4]))
    sys.exit(main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else "art/build", sys.argv[3] if len(sys.argv) > 3 else "art/cover"))
