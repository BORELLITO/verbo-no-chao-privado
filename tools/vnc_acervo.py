"""Busca de obras no Wikimedia Commons para o plano de montagem: so dominio publico/CC0, tamanho bom e nunca usada em outro episodio. So leitura.
  python tools/vnc_acervo.py run/qa.json      {"task":"acervo","buscas":{"golias":["David Goliath painting","cat:Paintings of David and Goliath"]},"por_tema":36,"nonce":".."}
Roda no GitHub (vnc-qa-lab): a sessao da IA nao alcanca o Commons. Imprime uma linha VNC_ACERVO por obra e pranchas numeradas (VNC_PLACASB64), lidas por tools/vnc_extrair_log.py.
A prancha serve para ESCOLHER; o plano ainda precisa conferir assunto, enquadramento e licenca de cada obra."""
import base64, io, json, re, sys, time, urllib.parse, urllib.request
from pathlib import Path
R = Path(__file__).resolve().parents[1]; UA = {"User-Agent": "VerboNoChao/1.0 (https://github.com/BORELLITO/verbo-no-chao-privado) acervo"}
LIVRE = re.compile(r"^(public domain|cc0|pd\b)", re.I)
RUIM = re.compile(r"statue|sculpture|stained|tapestr|relief|coin|stamp|mosaic|icon\b|photograph of|\.(svg|gif|pdf|djvu|tiff?)$", re.I)


def chave(s): return re.sub(r"[^a-z0-9]", "", urllib.parse.unquote(s).lower())
def limpo(s): return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", s or "")).strip()


def usadas(root=R):
    """Nomes de arquivo do Commons ja citados em qualquer plano."""
    return {chave(m) for f in (root / "contracts").glob("arte_E*.json") for m in re.findall(r"FilePath/([^\"?]+)", f.read_text(encoding="utf8"))}


def serve(p, ja, minimo=1000):
    """(serve?, motivo). p = pagina da API com imageinfo."""
    i = (p.get("imageinfo") or [{}])[0]; m = i.get("extmetadata") or {}; lic = limpo((m.get("LicenseShortName") or {}).get("value"))
    if chave(p["title"].split(":", 1)[-1]) in ja: return False, "ja usada"
    if not LIVRE.search(lic): return False, f"licenca {lic or 'ausente'}"
    if min(i.get("width", 0), i.get("height", 0)) < minimo: return False, "pequena"
    if RUIM.search(p["title"]): return False, "nao e pintura/gravura"
    return True, lic


class Ocupado(Exception): """O buscador do Commons recusou por excesso de uso: tentar depois, sem travar as outras buscas."""


def api(**k):
    u = "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode({"action": "query", "format": "json", "prop": "imageinfo", "iiprop": "url|size|extmetadata", "iiurlwidth": 480, "iiextmetadatafilter": "LicenseShortName|Artist|ObjectName", **k})
    for t in range(4):
        try:
            r = json.loads(urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=60).read())
            if "too-busy" in str((r.get("error") or {}).get("code")): raise Ocupado
            if "error" in r: raise RuntimeError("Commons recusou: " + str(r["error"].get("code") or r["error"]))   # antes virava "nada encontrado"
            time.sleep(.6); return list((r.get("query") or {}).get("pages", {}).values())
        except Ocupado: raise
        except Exception as e: print("VNC_ACERVO_ERRO", str(e)[:120]); time.sleep(6 * (t + 1))   # noqa
    return []


def buscar(termo):
    if termo.startswith("cat:"):   # a categoria e as filhas dela (as pinturas costumam estar um nivel abaixo)
        r = json.loads(urllib.request.urlopen(urllib.request.Request("https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode({"action": "query", "format": "json", "list": "categorymembers", "cmtitle": "Category:" + termo[4:], "cmtype": "subcat", "cmlimit": 40}), headers=UA), timeout=60).read())
        return [p for c in ["Category:" + termo[4:]] + [x["title"] for x in (r.get("query") or {}).get("categorymembers", []) if not RUIM.search(x["title"])][:25] for p in api(generator="categorymembers", gcmtitle=c, gcmtype="file", gcmlimit=50)]
    return sorted(api(generator="search", gsrsearch=f"filetype:bitmap {termo}", gsrnamespace=6, gsrlimit=40), key=lambda p: p.get("index", 99))


def todas(termos, esperas=(0, 5, 10, 15, 20, 30, 40, 50, 60), busca=buscar, dormir=time.sleep):
    """Todas as consultas em rodadas: a que achar o servidor ocupado espera a proxima rodada, as outras seguem. {termo: paginas}; so desiste no fim, e avisa."""
    r, falta = {}, list(dict.fromkeys(termos))
    for n, s in enumerate(esperas):
        if not falta: break
        dormir(s); sobra = []
        for t in falta:
            try: r[t] = busca(t)
            except Ocupado: sobra.append(t)
        print("VNC_ACERVO_RODADA", n + 1, f"{len(falta) - len(sobra)} ok, {len(sobra)} ocupadas"); falta = sobra
    for t in falta: r[t] = []; print("VNC_ACERVO_SEM_RESPOSTA", t, "(servidor ocupado: NAO quer dizer que nao existe)")
    return r


def baixar_mini(p):
    from PIL import Image
    try: return Image.open(io.BytesIO(urllib.request.urlopen(urllib.request.Request(p["imageinfo"][0]["thumburl"], headers=UA), timeout=60).read())).convert("RGB")
    except Exception as e: return str(e)[:80]


def main(cfg):
    from PIL import Image, ImageDraw
    from concurrent.futures import ThreadPoolExecutor
    ja = usadas(); si = 0; res = todas([t for ts in cfg["buscas"].values() for t in ts])
    for tema, termos in cfg["buscas"].items():
        vistos, ok = set(), []
        por = [res[t] for t in termos]; print("VNC_ACERVO_BUSCA", tema, [len(x) for x in por]); ordem = [l[i] for i in range(max(map(len, por), default=0)) for l in por if i < len(l)]   # intercala as buscas: nenhuma domina a prancha
        for p in ordem:
            if p["title"] in vistos: continue
            vistos.add(p["title"])
            s, por_que = serve(p, ja, cfg.get("minimo", 1000))
            if s: ok.append(p)
            else: print("VNC_ACERVO_FORA", tema, por_que, "|", p["title"][5:120])
            if len(ok) >= cfg.get("por_tema", 36): break
        tiles = []
        with ThreadPoolExecutor(3) as ex: minis = list(ex.map(baixar_mini, ok))
        for n, (p, im) in enumerate(zip(ok, minis), 1):
            i = p["imageinfo"][0]; nome = p["title"].split(":", 1)[-1]
            if isinstance(im, str): print("VNC_ACERVO_ERRO", nome, im); continue
            print("VNC_ACERVO", json.dumps({"tema": tema, "n": n, "arquivo": nome, "autor": limpo(i["extmetadata"].get("Artist", {}).get("value"))[:80], "lic": limpo(i["extmetadata"]["LicenseShortName"]["value"]), "w": i["width"], "h": i["height"]}, ensure_ascii=False))
            im.thumbnail((290, 270)); t = Image.new("RGB", (300, 300), (24, 24, 24)); t.paste(im, ((300 - im.width) // 2, 26)); ImageDraw.Draw(t).text((8, 6), f"{tema} {n}  {i['width']}x{i['height']}", fill=(255, 220, 60)); tiles.append(t)
        for a in range(0, len(tiles), 18):
            g = tiles[a:a + 18]; s = Image.new("RGB", (1800, 300 * ((len(g) + 5) // 6)), (24, 24, 24))
            for j, t in enumerate(g): s.paste(t, (300 * (j % 6), 300 * (j // 6)))
            b = io.BytesIO(); s.save(b, "JPEG", quality=80); bb = base64.b64encode(b.getvalue()).decode()
            for k in range(0, len(bb), 1800): print("VNC_PLACASB64", si, k // 1800, bb[k:k + 1800])
            print("VNC_ACERVO_PRANCHA", si, tema, a + 1); si += 1
    print("VNC_ACERVO_OK", si)


if __name__ == "__main__": main(json.loads(Path(sys.argv[1]).read_text(encoding="utf8")))
