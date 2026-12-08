"""VNC -> Drive: PADRONIZAR a arvore VERBO NO CHAO (runner only, API do Drive por ID; rclone nao serve por haver pastas de mesmo nome).
Regras (dono, 08/12/2026): pasta de episodio e todo arquivo comecam com o numero: 'DORES 11 - TITULO', 'FORA 3 - TITULO', 'ORANDO 2 - TITULO';
sem duplicatas; publicado em POSTADOS, nao publicado em ESTOQUE; HISTORIA NO CHAO dentro de ESTOQUE/POSTADOS.
Entrada run/drive.json {"mode":"padronizar","nonce":"...","liberado_pelo_dono":true,"postados":["DORES 8","DORES 9","DORES 10"],"dry_run":true|false}
Nada e apagado de forma permanente: duplicata vazia vai para a LIXEIRA do Drive. Idempotente.
"""
import json, os, re, sys, urllib.parse, urllib.request, urllib.error

RAIZ = "VERBO NO CHÃO"
PASTA = "application/vnd.google-apps.folder"
PREFIXOS = [(re.compile(r"^DORES DA VIDA (\d+)\b"), r"DORES \1"), (re.compile(r"^FORA DO CONTEXTO (\d+)\b"), r"FORA \1"),
            (re.compile(r"^ORANDO COM O VERBO (\d+)\b"), r"ORANDO \1")]
QUADROS = ("QUADRO - DORES DA VIDA", "QUADRO - FORA DO CONTEXTO", "QUADRO - ORANDO COM O VERBO")


class PadErro(RuntimeError):
    pass


def novo_nome(nome):
    """Funcao pura: nome antigo -> nome com o numero nas primeiras palavras (ou o mesmo nome)."""
    for rx, rep in PREFIXOS:
        if rx.match(nome):
            return rx.sub(rep, nome, count=1)
    return nome


def chave_ep(nome):
    m = re.match(r"^(DORES|FORA|ORANDO) (\d+)\b", novo_nome(nome))
    return f"{m.group(1)} {m.group(2)}" if m else None


class Drive:
    def __init__(self, env):
        data = urllib.parse.urlencode({"client_id": env["GDRIVE_CLIENT_ID"].strip(), "client_secret": env["GDRIVE_CLIENT_SECRET"].strip(),
                                       "refresh_token": env["GDRIVE_REFRESH_TOKEN"].strip(), "grant_type": "refresh_token"}).encode()
        with urllib.request.urlopen(urllib.request.Request("https://oauth2.googleapis.com/token", data=data), timeout=30) as r:
            self.tok = json.loads(r.read())["access_token"]

    def _c(self, metodo, caminho, params=None, corpo=None):
        url = "https://www.googleapis.com/drive/v3/" + caminho + ("?" + urllib.parse.urlencode(params) if params else "")
        req = urllib.request.Request(url, method=metodo, data=json.dumps(corpo).encode() if corpo is not None else None,
                                     headers={"Authorization": "Bearer " + self.tok, "Content-Type": "application/json"})
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                t = r.read(); return json.loads(t) if t else {}
        except urllib.error.HTTPError as e:
            raise PadErro(f"Drive HTTP {e.code} {metodo} {caminho}: {e.read().decode('utf8')[:200]}") from None

    def filhos(self, pid):
        out, tok = [], None
        while True:
            p = {"q": f"'{pid}' in parents and trashed = false", "fields": "nextPageToken,files(id,name,mimeType,parents)", "pageSize": 200}
            if tok: p["pageToken"] = tok
            r = self._c("GET", "files", p); out += r.get("files", []); tok = r.get("nextPageToken")
            if not tok: return out

    def achar(self, nome, pai=None):
        q = f"name = '{nome}' and mimeType = '{PASTA}' and trashed = false" + (f" and '{pai}' in parents" if pai else "")
        return self._c("GET", "files", {"q": q.replace("'", "\\'") if False else q, "fields": "files(id,name,parents)"}).get("files", [])

    def criar_pasta(self, nome, pai):
        return self._c("POST", "files", None, {"name": nome, "mimeType": PASTA, "parents": [pai]})["id"]

    def renomear(self, fid, nome):
        self._c("PATCH", f"files/{fid}", None, {"name": nome})

    def mover(self, fid, de, para):
        self._c("PATCH", f"files/{fid}", {"addParents": para, "removeParents": de})

    def lixeira(self, fid):
        self._c("PATCH", f"files/{fid}", None, {"trashed": True})


def planejar_nomes(nome_pasta, arquivos):
    """Funcao pura: renomeacoes de uma pasta de episodio e dos arquivos dentro dela. [(kind, de, para)]"""
    out = []
    np = novo_nome(nome_pasta)
    if np != nome_pasta: out.append(("pasta", nome_pasta, np))
    for a in arquivos:
        na = novo_nome(a)
        if na != a: out.append(("arquivo", a, na))
    return out


def padronizar(d, cfg, log):
    dry = bool(cfg.get("dry_run"))
    if cfg.get("liberado_pelo_dono") is not True and not dry:
        raise PadErro("BLOQUEADO: falta liberado_pelo_dono=true")
    raizes = d.achar(RAIZ)
    if len(raizes) != 1: raise PadErro(f"esperava 1 pasta '{RAIZ}', achei {len(raizes)}")
    raiz = raizes[0]["id"]
    topo = {f["name"]: f for f in d.filhos(raiz) if f["mimeType"] == PASTA}
    def acao(txt, fn=None):
        log.append(("[ENSAIO] " if dry else "") + txt)
        if fn and not dry: fn()
    dest = {}
    for nome in ("ESTOQUE", "POSTADOS"):
        if nome not in topo: raise PadErro(f"falta {nome}")
        dest[nome] = topo[nome]["id"]
    # 1) HISTORIA NO CHAO (raiz) -> ESTOQUE
    if "HISTÓRIA NO CHÃO" in topo:
        h = topo["HISTÓRIA NO CHÃO"]["id"]
        acao("mover pasta HISTÓRIA NO CHÃO para ESTOQUE", lambda: d.mover(h, raiz, dest["ESTOQUE"]))
    # 2) por destino: dedupe de pastas de mesmo nome (mescla no que tem mais filhos; vazia vai para a lixeira) + renomear + postados
    for nome_dest, did in dest.items():
        for _ in range(3):  # reexecuta ate nao haver duplicata (niveis aninhados)
            mudou = False
            nivel = [(did, d.filhos(did))]
            fila = list(nivel)
            while fila:
                pid, fs = fila.pop(0)
                pastas = [f for f in fs if f["mimeType"] == PASTA]
                grupos = {}
                for f in pastas: grupos.setdefault(novo_nome(f["name"]), []).append(f)
                for nm, g in grupos.items():
                    if len(g) > 1:
                        cont = [(len(d.filhos(x["id"])), x) for x in g]
                        cont.sort(key=lambda t: -t[0]); keep = cont[0][1]
                        for n, x in cont[1:]:
                            for fi in d.filhos(x["id"]):
                                acao(f"{nome_dest}: mover '{fi['name']}' de duplicata para a pasta principal '{nm}'", lambda fi=fi, x=x: d.mover(fi["id"], x["id"], keep["id"]))
                            acao(f"{nome_dest}: duplicata '{x['name']}' ({n} itens) para a LIXEIRA", lambda x=x: d.lixeira(x["id"]))
                            mudou = True
                for f in pastas: fila.append((f["id"], d.filhos(f["id"])))
            if not mudou: break
        # renomear (pasta de episodio e arquivos)
        for q in d.filhos(did):
            if q["mimeType"] != PASTA: continue
            for ep in d.filhos(q["id"]):
                if ep["mimeType"] != PASTA: continue
                arqs = [a for a in d.filhos(ep["id"]) if a["mimeType"] != PASTA]
                for kind, de, para in planejar_nomes(ep["name"], [a["name"] for a in arqs]):
                    if kind == "pasta": acao(f"{nome_dest}/{q['name']}: pasta '{de}' -> '{para}'", lambda ep=ep, para=para: d.renomear(ep["id"], para))
                    else:
                        a = next(x for x in arqs if x["name"] == de)
                        acao(f"{nome_dest}/{ep['name']}: arquivo '{de}' -> '{para}'", lambda a=a, para=para: d.renomear(a["id"], para))
    # 3) postados: mover de ESTOQUE para POSTADOS (quadro igual)
    alvo = set(cfg.get("postados") or [])
    for q in d.filhos(dest["ESTOQUE"]):
        if q["mimeType"] != PASTA: continue
        for ep in d.filhos(q["id"]):
            if ep["mimeType"] == PASTA and chave_ep(ep["name"]) in alvo:
                pq = next((x for x in d.filhos(dest["POSTADOS"]) if x["name"] == q["name"] and x["mimeType"] == PASTA), None)
                pq_id = pq["id"] if pq else (None if dry else d.criar_pasta(q["name"], dest["POSTADOS"]))
                acao(f"ESTOQUE -> POSTADOS: '{novo_nome(ep['name'])}'", (lambda ep=ep, q=q, pq_id=pq_id: d.mover(ep["id"], q["id"], pq_id)) if pq_id else None)
    return log


def main():
    cfg = json.load(open("run/drive.json", encoding="utf8"))
    if not all(os.environ.get(k) for k in ("GDRIVE_CLIENT_ID", "GDRIVE_CLIENT_SECRET", "GDRIVE_REFRESH_TOKEN")):
        print("VNC_DRIVE_NAO_CONFIGURADO"); return 0
    log = []
    try:
        padronizar(Drive(os.environ), cfg, log)
    except PadErro as e:
        print("VNC_DRIVE_PAD_LOG", json.dumps(log, ensure_ascii=False, indent=1)); print("ERRO:", e); return 1
    print("VNC_DRIVE_PAD_LOG", json.dumps(log, ensure_ascii=False, indent=1)); print("VNC_DRIVE_PAD_OK"); return 0


if __name__ == "__main__":
    sys.exit(main())
