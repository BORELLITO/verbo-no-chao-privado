"""Medicao do banco de clipes (so LEITURA publica; nada e baixado alem das paginas de listagem; nao reserva nada no ledger).

Uso (CI): run/curate.json {"episode":"E21","mode":"bank","dry_run":true,"nonce":"x"} -> imprime VNC_BANK_* e grava data/vnc_banco_medido.json.
Para cada tag do Mixkit: total de clipes, quantos ainda LIVRES (nao usados/descartados em nenhum episodio) e se a tag existe (404 = falha cedo, sem pagina 2).
Para a Wikimedia: quantos videos CC0/PD >= 1280 px por termo.
`sugestoes()` devolve so tags JA MEDIDAS com clipes livres (usadas na reformulacao automatica da curadoria: nunca uma tag no escuro).
`candidata_liberada()` e a trava de fonte nova: sem licenca lida na pagina oficial + atribuicao nao exigida + rendimento medido + trava por clipe, a fonte NAO entra."""
import json, re, sys, time, urllib.error, urllib.parse
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FONTES = ROOT / "contracts" / "vnc_fontes_clipes.json"
SAIDA = ROOT / "data" / "vnc_banco_medido.json"
MIN_LIVRES_SUGESTAO = 3
MAX_SUGESTOES = 6
VALIDADE_S = 7 * 86400   # medida ok/vazia reaproveitada por 7 dias; erro/429/tempo/inexistente e medido de novo


def recalcular(m, usados_mk):
    """Atualiza total/livres/usados de uma medida a partir dos ids guardados e do registro ATUAL (sem rede)."""
    ids = set(m.get("ids") or [])
    if not ids:
        return m
    return dict(m, total=len(ids), livres=len(ids - usados_mk), usados=len(ids & usados_mk))


def reaproveitar(prev, usados_mk, agora=None, validade=VALIDADE_S):
    """Medidas anteriores ainda validas (status ok/vazia, com data recente), com livres recalculados."""
    agora = agora or time.time()
    try:
        t = time.mktime(time.strptime(prev.get("gerado_em", ""), "%Y-%m-%dT%H:%M:%SZ")) - time.timezone
    except Exception:  # noqa
        return {}
    if agora - t > validade:
        return {}
    return {tag: recalcular(m, usados_mk) for tag, m in (prev.get("mixkit") or {}).items() if m.get("status") in ("ok", "vazia") and (m.get("ids") or m.get("status") == "vazia")}


def slug(kw):
    return re.sub(r"[^a-z0-9]+", "-", str(kw).lower()).strip("-")


def termos_dos_episodios(root=ROOT):
    """Contador {slug: vezes} das consultas ('queries') ja usadas nos episodios."""
    c = Counter()

    def walk(o):
        if isinstance(o, dict):
            for k, v in o.items():
                if k == "queries" and isinstance(v, list):
                    for q in v:
                        if isinstance(q, str) and slug(q):
                            c[slug(q)] += 1
                walk(v)
        elif isinstance(o, list):
            for x in o:
                walk(x)
    for f in sorted((Path(root) / "episodes").glob("E*.json")):
        if "revisao" in f.name:
            continue
        try:
            walk(json.loads(f.read_text(encoding="utf8")))
        except Exception:  # noqa
            continue
    return c


def usados(reg):
    """(ids Mixkit, ids Wikimedia) ja usados/descartados em qualquer episodio."""
    mk, wm = set(), set()
    for d in reg.get("episodes", {}).values():
        lst = list(d.get("used", [])) + [x for l in d.get("discarded_versions", {}).values() for x in l]
        for c in lst:
            s, i = str(c.get("source")).lower(), str(c.get("id"))
            (mk if s == "mixkit" else wm if s == "wikimedia" else set()).add(i)
    return mk, wm


def medir_mixkit(tags, get, usados_mk, sleep=time.sleep, max_paginas=3, pausa=1.0, limite_s=None):
    """{tag: {status: ok|vazia|inexistente|erro:<cod>, total, livres, usados}}. 404 na pagina 1 = tag inexistente (para na hora)."""
    from agents.vnc_curate import parse_listing
    t0, out = time.time(), {}
    for tag in tags:
        if limite_s and time.time() - t0 > limite_s:
            out[tag] = {"status": "nao_medida_tempo", "total": 0, "livres": 0, "usados": 0}
            continue
        ids, status = set(), "ok"
        for p in range(1, max_paginas + 1):
            url = f"https://mixkit.co/free-stock-video/{tag}/" + (f"?page={p}" if p > 1 else "")
            try:
                novos = {e["id"] for e in parse_listing(get(url, False))} - ids
            except urllib.error.HTTPError as e:
                status = "inexistente" if e.code == 404 and p == 1 else (f"erro:{e.code}" if p == 1 else status)
                break
            except Exception as e:  # noqa
                status = f"erro:{type(e).__name__}"
                break
            if not novos:
                break
            ids |= novos
            sleep(pausa)
        if status == "ok" and not ids:
            status = "vazia"
        out[tag] = {"status": status, "total": len(ids), "livres": len(ids - usados_mk), "usados": len(ids & usados_mk)}
        if ids:
            out[tag]["ids"] = sorted(ids, key=int)   # permite recalcular os livres sem nova rede quando um episodio novo usar clipes
        sleep(pausa)
    return out


def medir_wikimedia(termos, get, usados_wm, sleep=time.sleep, pausa=1.0):
    """{termo: {status, total, livres}} so videos CC0/PD >= 1280 px e <= 24 MB (mesmo filtro da curadoria)."""
    from agents.vnc_sources import commons_entries
    out = {}
    for t in termos:
        q = urllib.parse.quote(f"{t} filetype:video")
        try:
            j = json.loads(get("https://commons.wikimedia.org/w/api.php?action=query&format=json&generator=search&gsrnamespace=6&gsrlimit=30&prop=imageinfo&iiprop=url|size|extmetadata&iiextmetadatafilter=LicenseShortName&gsrsearch=" + q, False))
            es = [e for e in commons_entries(j) if (e.get("size") or 0) <= 24_000_000]
            out[t] = {"status": "ok" if es else "vazia", "total": len(es), "livres": len([e for e in es if e["id"] not in usados_wm])}
        except Exception as e:  # noqa
            out[t] = {"status": f"erro:{type(e).__name__}", "total": 0, "livres": 0}
        sleep(pausa)
    return out


def resumo(mixkit, wiki, uso):
    """Onde esta o buraco: tags JA usadas nos episodios com poucos livres, e tags novas com bom estoque."""
    buracos = sorted([(t, m["livres"]) for t, m in mixkit.items() if t in uso and m["status"] in ("ok", "vazia") and m["livres"] < MIN_LIVRES_SUGESTAO], key=lambda x: x[1])
    ricas = sorted([(t, m["livres"]) for t, m in mixkit.items() if m["status"] == "ok" and m["livres"] >= 5], key=lambda x: -x[1])
    return {"buracos": buracos, "tags_com_estoque": ricas, "inexistentes": sorted(t for t, m in mixkit.items() if m["status"] == "inexistente"),
            "wikimedia_com_estoque": sorted([(t, m["livres"]) for t, m in wiki.items() if m["livres"] > 0], key=lambda x: -x[1])}


def tags_vazias(medido, agora=None, validade=14 * 86400):
    """Slugs que a medicao recente mostrou SEM nenhum clipe parseavel (mesmo parser da curadoria): listar de novo so gasta ~4 s de pausa/rede por consulta."""
    agora = agora or time.time()
    try:
        t = time.mktime(time.strptime((medido or {}).get("gerado_em", ""), "%Y-%m-%dT%H:%M:%SZ")) - time.timezone
    except Exception:  # noqa
        return set()
    if agora - t > validade:
        return set()
    return {t for t, m in ((medido or {}).get("mixkit") or {}).items() if m.get("status") == "vazia"}


def carregar_medido(path=SAIDA):
    try:
        return json.loads(Path(path).read_text(encoding="utf8"))
    except Exception:  # noqa
        return {}


def sugestoes(palavras, medido, mapa, ja=(), usados_mk=None):
    """Tags reais do Mixkit para as palavras da cena: so as MEDIDAS (status ok) com >= MIN_LIVRES_SUGESTAO livres, ordenadas por estoque. Sem medicao -> []."""
    mk = (medido or {}).get("mixkit") or {}
    if usados_mk is not None:
        mk = {t: recalcular(m, usados_mk) for t, m in mk.items()}   # estoque de HOJE, nao o do dia da medicao
    ws = {w for p in palavras for w in re.findall(r"[a-z]+", str(p).lower())}
    cand = []
    for chave, tags in (mapa or {}).items():
        if chave in ws:
            cand += tags
    vistos, out = set(ja), []
    for t in sorted(dict.fromkeys(cand), key=lambda t: -(mk.get(t) or {}).get("livres", 0)):
        m = mk.get(t) or {}
        if t not in vistos and m.get("status") == "ok" and m.get("livres", 0) >= MIN_LIVRES_SUGESTAO:
            out.append(t); vistos.add(t)
        if len(out) >= MAX_SUGESTOES:
            break
    return out


def candidata_liberada(entry):
    """Trava de FONTE NOVA. Retorna (ok, motivos). Exige prova da pagina OFICIAL, nao blog de terceiros."""
    p = (entry or {}).get("prova") or {}
    m = []
    dom = entry.get("dominio", "") if entry else ""
    host = urllib.parse.urlparse(str(p.get("licenca_url", ""))).netloc.lower()
    if not dom or not (host == dom or host.endswith("." + dom)):
        m.append("licenca_url nao e pagina oficial do dominio da fonte")
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", str(p.get("lida_em", ""))):
        m.append("falta data da leitura (lida_em)")
    if p.get("uso_comercial") is not True:
        m.append("uso comercial nao comprovado")
    if p.get("atribuicao_exigida") is not False:
        m.append("atribuicao exigida ou nao comprovada (padrao igual nas 4 redes: sem credito)")
    if not isinstance(p.get("rendimento_livres"), int) or p["rendimento_livres"] < 30:
        m.append("rendimento medido < 30 clipes livres de paisagem")
    if p.get("trava_por_clipe") is not True:
        m.append("falta trava de licenca por clipe (com teste)")
    if p.get("liberado_pelo_dono") is not True:
        m.append("falta liberacao do dono")
    return (not m), m


def candidatas_ativas(fontes=None):
    f = fontes if fontes is not None else json.loads(FONTES.read_text(encoding="utf8"))
    return [n for n, e in (f.get("candidatas") or {}).items() if candidata_liberada(e)[0]]


def main(root=ROOT, get=None, sleep=time.sleep, limite_s=None):
    import os
    from agents import vnc_curate as C
    get = get or C.get
    limite_s = limite_s or int(os.environ.get("VNC_BANK_SECS", "1700"))
    f = json.loads(FONTES.read_text(encoding="utf8"))
    reg = json.loads((Path(root) / "contracts" / "vnc_clip_registry_v1.json").read_text(encoding="utf8"))
    umk, uwm = usados(reg)
    uso = termos_dos_episodios(root)
    oficiais = list(dict.fromkeys(f["mixkit_tags_oficiais"] + f["mixkit_tags_candidatas"]))
    # tags ja usadas nos episodios (mais frequentes primeiro) entram depois das oficiais; o tempo total e limitado
    extras = [t for t, _ in uso.most_common() if t not in oficiais][: int(f.get("max_tags_dos_episodios", 80))]
    t0 = time.time()
    antes = reaproveitar(carregar_medido(), umk)
    falta_of = [t for t in oficiais if t not in antes]; falta_ex = [t for t in extras if t not in antes]
    print("VNC_BANK_INCREMENTAL reaproveitadas", len(antes), "a medir", len(falta_of) + len(falta_ex))
    mk = {t: m for t, m in antes.items() if t in oficiais or t in extras}
    mk.update(medir_mixkit(falta_of, get, umk, sleep, 3, 1.5, limite_s))
    mk.update(medir_mixkit(falta_ex, get, umk, sleep, 2, 1.5, max(0, limite_s - (time.time() - t0))))
    wk = medir_wikimedia(f["wikimedia_termos"], get, uwm, sleep)
    r = resumo(mk, wk, uso)
    med = {"gerado_em": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "usados_mixkit": len(umk), "usados_wikimedia": len(uwm), "mixkit": mk, "wikimedia": wk, "resumo": r}
    SAIDA.parent.mkdir(parents=True, exist_ok=True)
    SAIDA.write_text(json.dumps(med, ensure_ascii=False, indent=1) + "\n", encoding="utf8")
    for t, m in sorted(mk.items(), key=lambda x: -x[1]["livres"]):
        print("VNC_BANK mixkit", t, m["status"], "total", m["total"], "livres", m["livres"], "usados", m["usados"])
    for t, m in wk.items():
        print("VNC_BANK wikimedia", t, m["status"], "total", m["total"], "livres", m["livres"])
    print("VNC_BANK_RESUMO buracos", r["buracos"][:15]); print("VNC_BANK_RESUMO inexistentes", r["inexistentes"][:25])
    print("VNC_BANK_RESUMO tags_com_estoque", r["tags_com_estoque"][:25]); print("VNC_BANK_RESUMO wikimedia", r["wikimedia_com_estoque"])
    print("VNC_BANK_RESUMO candidatas_ativas", candidatas_ativas(f), "segundos", round(time.time() - t0))
    print("VNC_BANK_OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
