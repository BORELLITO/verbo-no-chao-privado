"""Curadoria automatica de clipes (runner). Gratuita, sem chave de API, so fontes com licenca livre e listagem publica (Mixkit).

Fluxo por episodio (episodes/<ID>.json -> "curation" opcional; senao arco padrao contracts/vnc_arc_template_v1.json):
  listagens Mixkit por palavra-chave -> descarta ja usados/descartados (registro), pessoas/cidade/etc., duplicatas
  -> baixa previa 360p -> mede (duracao, orientacao, movimento, cortes, brilho, saturacao, nitidez, hash perceptual)
  -> rejeita automaticamente (estatico, cortes, escuro/claro demais para o clima da cena, curto demais, quase-duplicata)
  -> ranqueia e imprime JSON + planilha de contato (VNC_CURATE_JSON / VNC_CURATE_SHEETB64) para aprovacao.
Nada e escolhido sozinho: o Claude revisa a planilha, grava a selecao e registra no registro (travas em vnc_gates).
Funcoes puras (parse/score/filtros) testadas offline em tests/test_vnc_curate.py.
"""
import base64, hashlib, io, json, os, re, subprocess, sys, time, urllib.error, urllib.request
from concurrent.futures import ThreadPoolExecutor
from html.parser import HTMLParser
from pathlib import Path
from agents import vnc_vision as VIS, vnc_memory as MEM, vnc_plan as PLAN, vnc_select as SEL, vnc_sources as SRC

ROOT = Path(__file__).resolve().parents[1]
UA = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64; rv:120.0) Gecko/20100101 Firefox/120.0"}
PEOPLE = {"woman", "women", "man", "men", "girl", "boy", "people", "person", "child", "children", "kid", "kids", "couple", "family", "baby", "crowd",
          "selfie", "portrait", "face", "dancing", "dance", "walking", "running", "friends", "student", "worker", "businessman", "businesswoman", "tourist"}
URBAN = {"car", "cars", "traffic", "city", "building", "buildings", "street", "phone", "computer", "laptop", "office", "restaurant", "food", "drink", "beer", "party",
         "club", "shop", "mall", "airport", "train", "bus", "road", "highway", "skyscraper", "times", "square", "neon", "screen", "tv", "machine", "factory", "drone", "smartphone", "texting", "mobile", "cellphone", "tablet", "keyboard", "typing", "money", "cash"}
GLOBAL_EXCLUDE = {"scrabble", "reading", "book", "writing", "handwriting", "note", "notebook", "desk", "kitchen", "bedroom", "board", "game", "incense", "ritual", "shrine", "houston", "downtown", "skyline", "urban", "cityscape", "suburb", "neighborhood", "altar", "priest", "nun", "saint", "jesus", "mary", "idol", "buddha", "buddhist", "temple", "mosque", "pilgrim", "lady", "gentleman", "elderly", "grandmother", "grandfather", "mother", "father", "green", "chroma", "greenscreen", "cross", "rosary", "church", "bikini", "wine", "alcohol", "cocktail", "latte", "coffee", "cartoon", "animation", "logo", "pumpkin", "halloween", "birthday", "cake", "wedding", "romantic", "petals", "resort", "hotel", "statue", "contract", "document", "signing", "paper", "celebration", "christmas", "festive", "tarot", "creature", "eerie", "occult", "witch", "magic", "spell", "zombie", "demon", "skull", "ghost", "horror", "money", "dollar", "dollars", "cash", "coin", "coins", "banknote", "banknotes", "currency", "bill", "bills", "bitcoin", "casino", "gambling", "lottery"}   # dinheiro/prosperidade: nunca (E05: "tower of 100 dollars burned" passou ao S04)
HAND_OK = {"hand", "hands"}
MOODS = {"dark": (35, 105), "mid": (70, 150), "bright": (115, 210)}  # faixa de brilho medio (0-255) aceita por clima


def _espera(e, i):
    """Espera antes de repetir apos 429/503: respeita Retry-After; senao backoff exponencial com jitter (8, 16, 32, 64 s)."""
    import random
    try:
        ra = float((e.headers or {}).get("Retry-After", ""))
    except (TypeError, ValueError):
        ra = 0.0
    return min(max(ra, 8 * (2 ** i)) + random.uniform(0, 3), 90)


UA_WIKI = {"User-Agent": "VerboNoChaoBot/1.0 (https://github.com/BORELLITO/verbo-no-chao-privado; curadoria de paisagens CC0)"}


def get(url, binary=True, timeout=60, limit=25_000_000, retries=4):
    hdr = UA_WIKI if "wikimedia.org" in url else UA   # etiqueta da Wikimedia exige User-Agent identificado
    for i in range(retries + 1):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=hdr), timeout=timeout) as r:
                data = r.read(limit + 1)
            break
        except urllib.error.HTTPError as e:
            if e.code not in (429, 503) or i == retries:
                raise
            time.sleep(_espera(e, i))
    if len(data) > limit:
        raise RuntimeError("too_large")
    return data if binary else data.decode("utf8", "ignore")


# ---------- funcoes puras ----------
def parse_listing(html):
    """Entradas da listagem Mixkit: [{id, slug, title, page, preview}] (ids com URL padrao; os de URL opaca sao ignorados)."""
    out, seen = [], set()
    for m in re.finditer(r'/free-stock-video/([a-z0-9][a-z0-9\-]*?)-(\d{1,7})/', html):
        slug, vid = m.group(1), m.group(2)
        if vid in seen:
            continue
        seen.add(vid)
        if f"assets.mixkit.co/videos/{vid}/{vid}-" not in html:
            continue  # sem URL de previa padrao
        out.append({"id": vid, "slug": slug, "title": slug.replace("-", " "), "page": f"https://mixkit.co/free-stock-video/{slug}-{vid}/",
                    "preview": f"https://assets.mixkit.co/videos/{vid}/{vid}-360.mp4"})
    return out


def narrative_ok(title_th, unit_themes):
    """Trava eliminatoria: o titulo precisa ter ao menos um TEMA do vocabulario de paisagem/elemento que pertenca a esta unidade (padrao visual do projeto: paisagem; maos so onde o plano pede).
    So coincidir com uma palavra-chave solta (ex.: 'fire' em 'scrabble by fire') nao basta."""
    if not unit_themes:
        return True
    t = set(title_th)
    return bool(t) and bool(t & unit_themes or (t & {"cloud", "sky"} and unit_themes & {"sky", "cloud"}))


def title_ok(title, allow=(), extra_exclude=()):
    """Titulo sem pessoas/cidade/maquinas (e sem maos, salvo cena que as permite via allow=['hands'])."""
    words = set(re.findall(r"[a-z]+", title.lower()))
    words |= {w[:-1] for w in words if len(w) > 4 and w.endswith("s")} | {w[:-2] for w in words if len(w) > 5 and w.endswith("es")}   # plural: skyscrapers -> skyscraper
    ok_words = set(allow) | {a[:-1] for a in allow if a.endswith('s')}
    hit = words & ((PEOPLE | URBAN | HAND_OK | set(extra_exclude)) - ok_words) | (words & GLOBAL_EXCLUDE)
    return (not hit), sorted(hit)


def used_ids(reg, episode):
    """ids Mixkit ja usados/descartados em QUALQUER episodio (inclusive o atual: nao reaproveitar dentro do mesmo)."""
    out = set()
    for ep, d in reg.get("episodes", {}).items():
        for c in d.get("used", []):
            if str(c.get("source")).lower() == "mixkit":
                out.add(str(c["id"]))
        for lst in d.get("discarded_versions", {}).values():
            out |= {str(c["id"]) for c in lst if str(c.get("source")).lower() == "mixkit"}
    return out


def dhash(gray, n=8):
    """Hash perceptual (dHash) de um quadro em tons de cinza (numpy 2D)."""
    import numpy as np
    from PIL import Image
    im = Image.fromarray(gray.astype("uint8")).resize((n + 1, n))
    a = np.asarray(im, dtype=float)
    return int("".join("1" if x else "0" for x in (a[:, 1:] > a[:, :-1]).flatten()), 2)


def hamming(a, b):
    return bin(a ^ b).count("1")


def metrics_from_frames(frames):
    """frames: lista de arrays RGB (h,w,3) uint8 amostrados a cada 0,5 s."""
    import numpy as np
    g = [f.mean(axis=2) for f in frames]
    diffs = [float(np.abs(g[i + 1] - g[i]).mean()) for i in range(len(g) - 1)] or [0.0]
    med = float(np.median(diffs)); mx = max(diffs)
    mx_rgb = np.stack(frames).astype(float)
    sat = float(((mx_rgb.max(axis=3) - mx_rgb.min(axis=3)) / (mx_rgb.max(axis=3) + 1)).mean() * 255)
    lap = [float(np.abs(np.diff(x, axis=0)).mean() + np.abs(np.diff(x, axis=1)).mean()) for x in g]
    return {"brightness": round(float(np.mean([x.mean() for x in g])), 1), "saturation": round(sat, 1), "motion": round(med, 2),
            "cut_ratio": round(mx / (med + 0.5), 2), "sharp": round(float(np.mean(lap)), 2)}


def reject_reason(m, mood, need_s, dur, w, h):
    lo, hi = MOODS[mood]
    if w < h: return "vertical (padrao e paisagem)"
    if dur < need_s: return f"curto ({dur:.1f}s < {need_s:.1f}s)"
    if m["motion"] < 0.35: return "estatico (parece foto)"
    if m["motion"] > 22: return "movimento frenetico"
    if m["cut_ratio"] > 9 and m["motion"] > 1.5: return "tem cortes/saltos"
    if not (lo - 12 <= m["brightness"] <= hi + 12): return f"brilho {m['brightness']} fora do clima {mood}"
    return None


def score(m, mood, kw_hit):
    lo, hi = MOODS[mood]; mid = (lo + hi) / 2
    s = 1.0 - abs(m["brightness"] - mid) / (hi - lo + 40)
    s += 0.5 * (1.0 - min(abs(m["motion"] - 5.0) / 8.0, 1.0))      # movimento suave e perceptivel
    s += min(m["sharp"], 12) / 40.0
    s += 0.25 * kw_hit
    s -= 0.25 * max(0, m["cut_ratio"] - 4) / 5
    s -= 0.4 * max(0.0, m["saturation"] - 110) / 80          # tom sobrio: penaliza cor saturada demais
    return round(s, 3)


def pick_top(cands, k=4, min_hamming=7):
    """Ranqueia e remove quase-duplicatas (hash perceptual) entre os candidatos da mesma cena."""
    out = []
    for c in sorted(cands, key=lambda x: -x["score"]):
        if all(hamming(c["phash"], o["phash"]) >= min_hamming for o in out):
            out.append(c)
        if len(out) == k:
            break
    return out


# ---------- runner ----------
def _ffmpeg():
    import imageio_ffmpeg
    return imageio_ffmpeg.get_ffmpeg_exe()


def probe(path):
    e = subprocess.run([_ffmpeg(), "-hide_banner", "-i", str(path)], capture_output=True, text=True).stderr
    d = re.search(r"Duration:\s*(\d+):(\d+):(\d+\.\d+)", e); v = re.search(r"Video:.*?,\s*(\d{2,5})x(\d{2,5})", e)
    return (int(d[1]) * 3600 + int(d[2]) * 60 + float(d[3]) if d else 0.0), (int(v[1]) if v else 0), (int(v[2]) if v else 0)


def sample_frames(path, w=160, h=90, max_frames=24):
    import numpy as np
    raw = subprocess.run([_ffmpeg(), "-v", "error", "-i", str(path), "-vf", f"fps=2,scale={w}:{h}", "-frames:v", str(max_frames), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
    n = len(raw) // (w * h * 3)
    return [np.frombuffer(raw[i * w * h * 3:(i + 1) * w * h * 3], dtype="uint8").reshape(h, w, 3) for i in range(n)]


def thumb(path, dur):
    from PIL import Image
    png = subprocess.run([_ffmpeg(), "-v", "error", "-ss", f"{dur / 2:.2f}", "-i", str(path), "-frames:v", "1", "-vf", "scale=400:225", "-f", "image2pipe", "-vcodec", "png", "-"], capture_output=True).stdout
    return Image.open(io.BytesIO(png)).convert("RGB")


def analyse(entry, work):
    """Baixa a previa 360p (so se nao ha cache) e extrai metricas + sha256 + dHash de 3 quadros. Sem opiniao estetica: so medidas."""
    f = work / f"{entry.get('source', 'mixkit')}_{entry['id']}.mp4"
    try:
        if not f.exists():
            f.write_bytes(get(entry["preview"]))
        dur, w, h = probe(f); fr = sample_frames(f)
        if len(fr) < 3:
            return {"error": "poucos_quadros"}
        n = len(fr)
        return {"dur": dur, "w": w, "h": h, "m": metrics_from_frames(fr), "sha256": hashlib.sha256(f.read_bytes()).hexdigest(),
                "phashes": [dhash(fr[int(n * q)].mean(axis=2)) for q in (0.25, 0.5, 0.75)], "phash": dhash(fr[n // 2].mean(axis=2))}
    except Exception as e:  # noqa
        return {"error": repr(e)[:80]}


# ---------- cache persistente (so medidas; sem midia) ----------
CACHE = ROOT / "data" / "curadoria_cache.json"
LIST_TTL = 14 * 86400
POOL_SECS = int(os.environ.get("VNC_POOL_SECS", "1500"))  # teto de tempo para listar queries (era 900 fixo)


def cache_load():
    return json.loads(CACHE.read_text(encoding="utf8")) if CACHE.exists() else {"listing": {}, "metrics": {}}


def cache_save(c):
    CACHE.parent.mkdir(exist_ok=True); CACHE.write_text(json.dumps(c, ensure_ascii=False, sort_keys=True) + "\n", encoding="utf8")


class _MixkitDownloadRights(HTMLParser):
    """Somente texto e marcadores da licença dentro do download do item."""
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.blocks = []
        self.active = None

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "p" and "download-video-options__download-copy" in (attrs.get("class") or "").split():
            self.active = {"text": [], "licenses": set()}
        if self.active is not None and tag == "a":
            marker = (attrs.get("data-license") or "").lower()
            if marker == "videofree" and (attrs.get("href") or "").lower().endswith("/license/#videofree"):
                self.active["licenses"].add("free")
            if marker == "videorestricted":
                self.active["licenses"].add("restricted")

    def handle_data(self, data):
        if self.active is not None:
            self.active["text"].append(data)

    def handle_endtag(self, tag):
        if tag == "p" and self.active is not None:
            self.blocks.append(self.active)
            self.active = None


def license_check(page_html):
    """Exige licença comercial do próprio download e reprova evidência conflitante."""
    parser = _MixkitDownloadRights()
    parser.feed(page_html)
    free = False
    for block in parser.blocks:
        txt = " ".join(" ".join(block["text"]).lower().split())
        if "restricted" in block["licenses"] or "personal use only" in txt or "mixkit restricted license" in txt:
            return False, "download do item restrito a uso pessoal ou evidência conflitante"
        if "free" in block["licenses"] and "commercial or personal use" in txt and "mixkit stock video free license" in txt:
            free = True
    if not free:
        return False, "bloco do download sem prova comercial explícita"
    return True, "download do item confirma Mixkit Stock Video Free License comercial"

def hd_url(vid):
    """URL HD do Mixkit (1080, senao 720). Repete com backoff em 429/503 (antes um 429 virava 'HD inacessivel')."""
    for q in ("1080", "720"):
        u = f"https://assets.mixkit.co/videos/{vid}/{vid}-{q}.mp4"
        for i in range(5):
            try:
                req = urllib.request.Request(u, headers=dict(UA, Range="bytes=0-1")); urllib.request.urlopen(req, timeout=30).close(); return u
            except urllib.error.HTTPError as e:
                if e.code in (429, 503) and i < 4:
                    time.sleep(_espera(e, i)); continue
                break
            except Exception:  # noqa
                break
    return None


def validate_manifest(m):
    """Contrato explicito do manifesto de curadoria (para o pipeline). Retorna lista de erros."""
    e = []
    for k in ("episode", "run_id", "engine_version", "status", "segments", "clips", "reservation_state", "qa"):
        if k not in m:
            e.append(f"falta {k}")
    if m.get("status") == "OK":
        cl = m.get("clips", [])
        if len(cl) < PLAN.MIN_CLIPS: e.append("menos de 12 clipes")
        if len({(c["source"], c["id"]) for c in cl}) != len(cl): e.append("clipe repetido")
        for c in cl:
            for k in ("scene", "source", "id", "page", "license", "license_evidence", "interval", "sha256", "phashes", "justification", "scores", "segment"):
                if k not in c: e.append(f"{c.get('scene')}: falta {k}")
            if not c.get("license_ok"): e.append(f"{c.get('scene')}: licenca nao comprovada")
    return e


ENGINE_VERSION = "vnc-curadoria-2.0"


def backfill(led, reg, cache, work, dry):
    """Impressao digital (sha256 + dHash) dos clipes LEGADOS do registro (Coverr/Mixkit com previa acessivel) para o ledger: protege contra o mesmo material em outra fonte/URL."""
    todo = []
    for ep, d in reg.get("episodes", {}).items():
        for c in d.get("used", []) + [x for l in d.get("discarded_versions", {}).values() for x in l]:
            k = MEM.key(c["source"], c["id"])
            if k in led["entries"] or any(t[0] == k for t in todo):
                continue
            src, cid = str(c["source"]).lower(), str(c["id"])
            if src == "coverr":
                prev, title = f"https://cdn.coverr.co/videos/{cid}/360p.mp4", " ".join(re.sub(r"^coverr-|-\d+$", "", cid).split("-"))
            elif src == "mixkit" and cid.isdigit():
                prev, title = f"https://assets.mixkit.co/videos/{cid}/{cid}-360.mp4", ""
            else:
                continue
            todo.append((k, ep, src, cid, prev, title))
    done = skipped = 0
    for k, ep, src, cid, prev, title in todo:
        a = analyse({"source": src, "id": cid, "preview": prev}, work)
        if "error" in a:
            skipped += 1; continue
        led["entries"][k] = {"source": src, "id": cid, "episode": ep, "scene": None, "interval": None, "title": title, "page": "", "license": None, "sha256": a["sha256"], "phashes": a["phashes"],
                             "origin_id": None, "dur": round(a["dur"], 1), "state": "legacy", "run_id": "backfill", "reserved_at": MEM.now(), "updated_at": MEM.now()}
        done += 1
    print("VNC_CURATE_BACKFILL legados impressos", done, "sem previa acessivel", skipped)
    if done:  # impressoes legadas sao fatos (nao reservas): gravadas tambem em dry-run
        with MEM.transaction() as L:
            for k, e in led["entries"].items():
                if e["state"] == "legacy":
                    L["entries"].setdefault(k, e)



def commons_scene_constraint(run, cfg, pins, scene_ids, mode, episode):
    """Opt-in explícito a um clipe em uma cena; não reativa a busca ampla."""
    if "commons_exato" not in run:
        return {}
    bound = run["commons_exato"]
    if (run.get("episode") != episode or mode != "select" or cfg.get("sem_wikimedia") is not True
            or not isinstance(bound, dict) or len(bound) != 1):
        raise ValueError("commons_exato exige um único pin na curadoria do episódio")
    scene, clip = next(iter(bound.items()))
    if (scene not in scene_ids or not isinstance(clip, str)
            or not re.fullmatch(r"commons-[1-9][0-9]{0,11}", clip)
            or pins.get(scene) != "wikimedia:" + clip):
        raise ValueError("commons_exato não corresponde à cena e ao pin explícito")
    return bound


def commons_scene_pool(unit, bound, cfg, get):
    """None indica fluxo normal; vazio bloqueia a cena, sem fallback."""
    clip = bound.get(unit["scene"])
    if clip is None:
        return None
    if cfg.get("sem_wikimedia") is not True:
        return {}
    try:
        e = SRC.commons_exact(clip, get)
    except (OSError, ValueError, KeyError, TypeError):
        return {}
    if not e or not title_ok(e["title"], unit.get("allow", ()), unit.get("avoid", ()))[0]:
        return {}
    return {"wikimedia:" + clip: dict(e, kw_hit=0)}


def run(ep, mode=None):
    mode = mode or os.environ.get("VNC_CURATE_MODE", "select")
    dry = os.environ.get("VNC_CURATE_DRY") == "1"
    as_ep = os.environ.get("VNC_CURATE_AS") or ep   # simulacao: roteiro de `ep` tratado como outro episodio (prova antirrepeticao real)
    run_id = os.environ.get("GITHUB_RUN_ID", "local")
    if mode == "probe":
        from agents import vnc_probe_sources as PR
        return PR.main()
    if mode == "probe_coverr":
        from agents import vnc_probe_sources as PR
        return PR.coverr_deep()
    if mode == "bank":   # mede o banco: livres por tag do Mixkit e por termo da Wikimedia (so leitura; grava data/vnc_banco_medido.json)
        from agents import vnc_bank as BK
        return BK.main()
    if mode == "visualqa":   # calibracao/QA: mede o detector de pessoas em clipes do episodio (e fixtures de controle) sem selecionar nem reservar nada
        return visualqa(ep)
    if mode == "music":   # resolve o id da trilha da pagina Mixkit do episodio e a registra (antirrepeticao de trilha); nao baixa nem gasta
        cfg = json.loads((ROOT / "episodes" / f"{ep}.json").read_text(encoding="utf8"))
        page = get(cfg["music_page"], binary=False)
        m = re.search(r"assets\.mixkit\.co/music/(?:preview/)?mixkit-[a-z0-9-]*?-(\d+)\.mp3", page) or re.search(r"assets\.mixkit\.co/music/(\d+)/\d+\.mp3", page)
        if not m:
            print("VNC_MUSIC_ERRO id_nao_encontrado"); return 4
        mid = m.group(1)
        title = (re.search(r"<h1[^>]*>(.*?)</h1>", page, re.S) or re.search(r"<title>(.*?)</title>", page, re.S)).group(1).strip()[:80]
        regp = ROOT / "contracts" / "vnc_clip_registry_v1.json"; reg = json.loads(regp.read_text(encoding="utf8"))
        for u in reg.get("music_used", []):
            if str(u.get("mixkit_id") or u.get("id")) == mid and u.get("episode") != ep:
                print("VNC_MUSIC_ERRO ja_usada_em", u.get("episode")); return 3
        if not any(str(u.get("mixkit_id") or u.get("id")) == mid for u in reg.get("music_used", [])):
            reg.setdefault("music_used", []).append({"episode": ep, "title": title, "provider": "mixkit", "mixkit_id": mid, "page": cfg["music_page"], "license": "Mixkit Music Free License", "content_id_checked": False, "rule_pt": "não repetir a mesma trilha em outro episódio"})
            regp.write_text(json.dumps(reg, ensure_ascii=False, indent=1) + "\n", encoding="utf8")
        print("VNC_MUSIC_OK", ep, mid, title); return 0
    if mode == "music_list":   # lista paginas de trilhas do Mixkit por clima (so leitura): imprime slug, ids e se ja foi usada
        reg = json.loads((ROOT / "contracts" / "vnc_clip_registry_v1.json").read_text(encoding="utf8"))
        usadas = {str(u.get("mixkit_id") or u.get("id")) for u in reg.get("music_used", [])}
        vistos = set()
        for clima in ("sad", "relaxing", "cinematic", "piano", "sleepy", "ambient", "reflective"):
            for pg in ("", "page/2/"):
                try:
                    h = get(f"https://mixkit.co/free-stock-music/mood/{clima}/{pg}" if clima in ("sad", "relaxing", "cinematic", "sleepy", "reflective") else f"https://mixkit.co/free-stock-music/{clima}/{pg}", binary=False)
                except Exception as e:
                    print("VNC_MUSIC_LIST_ERRO", clima, pg, str(e)[:80]); continue
                for nome, gen, dur, mid in re.findall(r'"name":"([^"]+)","genre":"([^"]*)","byArtist":"[^"]*","duration":"([^"]+)","url":"https://assets\.mixkit\.co/music/(\d+)/', h):
                    if mid in vistos: continue
                    vistos.add(mid)
                    slug = re.sub(r"[^a-z0-9]+", "-", nome.lower()).strip("-")
                    print("VNC_MUSIC_CAND", clima, mid, nome, "|", gen, dur, "USADA" if mid in usadas else "livre", f"https://mixkit.co/free-stock-music/{slug}/")
        print("VNC_MUSIC_USADAS", sorted(usadas))
        return 0
    if mode == "review":
        from agents import vnc_script_review as RV
        return RV.main(ep)
    if mode == "probe_coverr_api":
        from agents import vnc_probe_sources as PR
        return PR.coverr_api()
    if mode == "confirm":
        print("VNC_MEMORY_CONFIRMED", MEM.confirm(ep)); return 0
    if mode == "release":
        print("VNC_MEMORY_RELEASED", MEM.release(ep, os.environ.get("VNC_RELEASE_RUN", ""))); return 0
    cfg, tpl = PLAN.load_episode(ep)
    try:   # veto manual por QA visual da folha da curadoria: run/curate.json {"veto": ["mixkit:123", "wikimedia:commons-456"]} (forca nova selecao sem esses clipes)
        veto = {str(x) for x in json.loads((ROOT / "run" / "curate.json").read_text(encoding="utf8")).get("veto", [])}
    except Exception:  # noqa
        veto = set()
    try:   # select parcial: run/curate.json {"scenes": ["S01","S04"]} refaz SO essas cenas (+ as que tiverem clipe vetado) e mantem as demais do manifesto anterior (iteracao de ~1-3 min em vez de ~10)
        only_scenes = set(json.loads((ROOT / "run" / "curate.json").read_text(encoding="utf8")).get("scenes", []))
    except Exception:  # noqa
        only_scenes = set()
    try:   # PIN: run/curate.json {"pin": {"S02": "mixkit:123"}} fixa um clipe JA medido (viavel no preflight) na cena, mantendo todos os portoes; usado para garantir o par da capa (nitido, topo escuro/base clara)
        pins = {str(k): str(v) for k, v in json.loads((ROOT / "run" / "curate.json").read_text(encoding="utf8")).get("pin", {}).items()}
    except Exception:  # noqa
        pins = {}
    only_scenes |= set(pins)
    try:
        controls_path = ROOT / "run" / "curate.json"
        controls = json.loads(controls_path.read_text(encoding="utf8")) if controls_path.exists() else {}
        exact_commons = commons_scene_constraint(controls, cfg, pins, {s["id"] for s in cfg["scenes"]}, mode, ep)
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print("VNC_CURATE_CONFIG_INVALIDA", str(exc))
        return 3
    led, reg = MEM.load(), json.loads((ROOT / "contracts" / "vnc_clip_registry_v1.json").read_text(encoding="utf8"))
    mf_path = ROOT / "episodes" / f"{as_ep}_curadoria_manifest.json"
    # idempotencia: mesma selecao ja reservada/confirmada para este episodio -> reutiliza
    own = [e for e in led["entries"].values() if e["episode"] == as_ep and e["state"] in MEM.ACTIVE]
    if not dry and mf_path.exists() and len(own) >= PLAN.MIN_CLIPS and os.environ.get("VNC_FORCE_RESELECT") != "1" and not veto and not only_scenes:
        m = json.loads(mf_path.read_text(encoding="utf8"))
        if m.get("status") == "OK" and {(c["source"], str(c["id"])) for c in m["clips"]} <= {(e["source"], e["id"]) for e in own}:
            print("VNC_CURATE_IDEMPOTENT reutilizando selecao reservada", as_ep); return 0
    scene_seconds = None
    from agents import vnc_script_review as RV   # trava automatica: roteiro reprovado nao chega aos clipes
    rrep = RV.review(ep, cfg)
    print("VNC_ROTEIRO_STATUS", rrep["status"], "issues", len(rrep["issues"]), [f"{x['cena']}:{x['code']}" for x in rrep["issues"]][:8])
    (ROOT / "episodes" / f"{ep}_roteiro_review.json").write_text(json.dumps(rrep, ensure_ascii=False, indent=1), encoding="utf8")
    plan, diag = PLAN.build_plan(cfg, tpl, scene_seconds)
    manifest = {"episode": as_ep, "run_id": run_id, "engine_version": ENGINE_VERSION, "dry_run": dry, "status": "BLOQUEADO", "segments": plan, "clips": [],
                "reservation_state": "none", "qa": {"diagnostico": diag, "limitacoes_pt": [
                    "sem analise visual multimodal: so metricas objetivas (movimento, brilho, saturacao, nitidez, cortes) + titulo/tags; compreensao do roteiro = plano `visual` escrito pelo Claude",
                    "fonte automatica unica: Mixkit (Coverr bloqueia busca por robots; Pexels exige chave)",
                    "ids legados Coverr/Pexels do E01 sem impressao digital: protegidos so por ID e titulo"]}}
    manifest["qa"]["roteiro_review"] = {"status": rrep["status"], "issues": rrep["issues"], "checks": rrep["checks"]}
    if rrep["status"] == "REPROVADO":
        manifest["qa"]["bloqueio"] = "roteiro reprovado pelo agente de validacao: " + "; ".join(f"{x['cena']}:{x['code']}" for x in rrep["issues"][:6])
        return _finish(manifest, mf_path, None, dry, 3)
    if diag:
        return _finish(manifest, mf_path, None, dry, 3)
    work = Path("/tmp/curate"); work.mkdir(exist_ok=True)
    cache = cache_load(); t0 = time.time()
    ann = VIS.Annotator(cache) if VIS.backend() else None
    vision_state = "clip-vit-base-patch32 (local, CPU)" if ann else "indisponivel: " + str(VIS.unavailable_reason())
    print("VNC_CURATE_VISAO", vision_state)
    sources = SRC.enabled()
    print("VNC_CURATE_FONTES", sources, "(pexels/pixabay so com segredo; ausentes = desativadas)")
    ctx = {"get": get, "cache": cache, "env": os.environ, "ua": UA, "sleep": time.sleep, "budget": {"coverr": 160, "pexels": 60, "pixabay": 40}}
    try:
        from agents import vnc_bank as BK
        vazias = BK.tags_vazias(BK.carregar_medido())
    except Exception:  # noqa
        vazias = set()
    if vazias:
        print("VNC_CURATE_TAGS_VAZIAS (medidas, puladas no Mixkit)", len(vazias))
    def list_kw(src, kw):
        if src == "mixkit" and re.sub(r"[^a-z0-9]+", "-", kw.lower()).strip("-") in vazias:
            return []   # tag sem clipes na ultima medicao (modo bank): mesmo resultado da listagem, sem rede nem pausa
        key = f"{src}:{re.sub(r'[^a-z0-9]+', '-', kw.lower()).strip('-')}"
        hit = cache["listing"].get(key) or (cache["listing"].get(key.split(":", 1)[1]) if src == "mixkit" else None)  # compat com cache antigo (so mixkit)
        if hit and time.time() - hit["ts"] < LIST_TTL:
            return [dict(e, source=src, license=SRC.LICENSES[src]) for e in hit["entries"]]
        out = SRC.discover(src, kw, ctx)
        if out:
            cache["listing"][key] = {"ts": time.time(), "entries": out}
        time.sleep(1.0 if src != "mixkit" else 2.0)
        return out
    commons_pools = {}
    def pool_for(unit, extra_q=()):
        sid = unit["scene"]
        if sid in exact_commons:
            if sid not in commons_pools:
                commons_pools[sid] = commons_scene_pool(unit, exact_commons, cfg, get)
            return commons_pools[sid]
        pool = {}
        for k in list(unit["queries"]) + list(extra_q):
            if time.time() - t0 > POOL_SECS:
                print("VNC_CURATE_WARN pool cortado por tempo", POOL_SECS, "s")
                break
            for src in sources:
                if src == "wikimedia" and cfg.get("sem_wikimedia"): continue   # episodio pede so Mixkit (Wikimedia traz satelite/animacao, nao paisagem filmada)
                for e in list_kw(src, k):
                    ok, hit = title_ok(e["title"], unit.get("allow", ()), unit.get("avoid", ()))
                    pk = f"{e['source']}:{e['id']}"
                    if pk in veto: continue
                    if ok and pk not in pool:
                        pool[pk] = dict(e, kw_hit=sum(w in e["title"] for w in unit["prefer"]))
        return pool
    CAP = {"mixkit": 30, "coverr": 24, "wikimedia": 6, "nasa": 8, "pexels": 24, "pixabay": 24}
    def mkey(e):
        return e["id"] if e["source"] == "mixkit" else f"{e['source']}:{e['id']}"
    def evaluate(unit, pool, n):
        ranked = sorted(pool.values(), key=lambda e: -e["kw_hit"]); cnt, top = {}, []
        pre_rej = []   # pre-filtro GRATIS: clipes ja medidos (cache) e reprovados pelas mesmas regras nao ocupam as vagas do top-N (antes, 30 vagas por cena iam para clipes sabidamente ruins)
        _th = SEL.themes_of(list(unit["queries"]) + list(unit["prefer"])); keep = []
        for e in ranked:
            a0 = cache["metrics"].get(mkey(e))
            if a0 and "phashes" in a0 and "m" in a0:
                w0 = reject_reason(a0["m"], unit["mood"], unit["min_seconds"], a0["dur"], a0["w"], a0["h"])
                if not w0 and not unit.get("_pinned") and not narrative_ok(SEL.title_themes(e["title"]), _th):
                    w0 = "sem correspondencia narrativa minima"
                if not w0:
                    w0 = "; ".join(MEM.conflicts({"source": e["source"], "id": e["id"], "title": e["title"], "sha256": a0["sha256"], "phashes": a0["phashes"]}, as_ep, led, reg)) or None
                    if w0: w0 = "antirrepeticao: " + w0
                if w0:
                    pre_rej.append([f"{e['source']}:{e['id']}", w0]); continue
            keep.append(e)
        ranked = keep
        for e in ranked:  # cota por fonte: nenhuma fonte monopoliza nem sobrecarrega o runner
            if cnt.get(e["source"], 0) < CAP[e["source"]] * n // 30 and len(top) < n * 2:
                top.append(e); cnt[e["source"]] = cnt.get(e["source"], 0) + 1
        need = unit["min_seconds"]; mood = unit["mood"]
        rejected, cands = list(pre_rej), []
        unit_themes = SEL.themes_of(list(unit['queries']) + list(unit['prefer']))
        with ThreadPoolExecutor(4) as ex:
            res = list(ex.map(lambda e: (cache["metrics"].get(mkey(e)) if "phashes" in (cache["metrics"].get(mkey(e)) or {}) else None) or analyse(e, work), top))
        for e, a in zip(top, res):
            tag = f"{e['source']}:{e['id']}"
            if not a or "error" in a:
                rejected.append([tag, "erro/inacessivel"]); continue
            cache["metrics"][mkey(e)] = a
            why = reject_reason(a["m"], mood, need, a["dur"], a["w"], a["h"])
            th = SEL.theme(e["title"])
            if not why and not unit.get("_pinned") and not narrative_ok(SEL.title_themes(e["title"]), unit_themes):
                why = f"sem correspondencia narrativa minima (tema '{th}' fora de {sorted(unit_themes)})"
            if not why:
                why = "; ".join(MEM.conflicts({"source": e["source"], "id": e["id"], "title": e["title"], "sha256": a["sha256"], "phashes": a["phashes"]}, as_ep, led, reg)) or None
                if why: why = "antirrepeticao: " + why
            if why:
                rejected.append([tag, why]); continue
            cands.append({"id": e["id"], "source": e["source"], "title": e["title"], "page": e["page"], "dur": round(a["dur"], 1), "m": a["m"], "phash": a["phash"], "phashes": a["phashes"], "entry": e,
                          "sha256": a["sha256"], "kw_hit": e["kw_hit"], "mood_range": MOODS[mood], "mood_ok": True, "preview": e["preview"]})
        if ann:  # analise visual real (CLIP) so nos melhores pre-ranqueados; embeddings em cache
            cands.sort(key=lambda c: -SEL.unary(c, unit, SEL.weights())); kept = []
            for i, c in enumerate(cands):
                if i >= 14:
                    break
                f = work / f"{c['source']}_{c['id']}.mp4"; c["key"] = mkey(c["entry"])
                def fr(c=c, f=f):
                    if not f.exists():
                        f.write_bytes(get(c["preview"]))
                    return VIS.clip_frames(f, _ffmpeg(), c["dur"])
                try:
                    res = ann.annotate(c, unit, fr)
                except Exception as e:  # noqa
                    res = None; print("VNC_CURATE_WARN visao", c["id"], repr(e)[:60])
                if res:
                    why = VIS.verdict(res, allow=(("people",) if "hands" in unit.get("allow", []) else ()) + (("indoor",) if unit.get("_pinned") else ()))   # pin: dispensa so a classe "indoor" (falso positivo comum em cachoeira/neblina); pessoas/CGI continuam vetados
                    if why:
                        rejected.append([f"{c['source']}:{c['id']}", why]); continue
                    c["clip_sem"] = res["sem"]; c["vision"] = res
                    c["clip_sem"] = max(0.0, c["clip_sem"] - 0.5 * max(0.0, res["neg"].get("cgi", 0) - VIS.SOFT["cgi"]))
                kept.append(c)
            print("VNC_CURATE_VISREJ", unit["scene"], "avaliados", min(len(cands), 14), "vetados", len([r for r in rejected if str(r[1]).startswith("visual:")]), [r for r in rejected if str(r[1]).startswith("visual:")][:4])
            cands = kept
        return pick_top([dict(c, score=SEL.unary(c, unit, SEL.weights())) for c in cands], 8), rejected
    backfill(led, reg, cache, work, dry)
    with ThreadPoolExecutor(3) as ex:   # listagens (rede + pausas de cortesia) em paralelo: enche o cache; a avaliacao segue sequencial (memoria/ledger)
        list(ex.map(lambda u: pool_for(u), plan))
    print("VNC_TIME listagens", round(time.time() - t0), "s", flush=True)
    by_scene, rej_all, extra = {}, {}, {}
    prev_clips = {}
    if only_scenes and mf_path.exists():
        try:
            pm = json.loads(mf_path.read_text(encoding="utf8"))
            if pm.get("status") == "OK":
                prev_clips = {c["scene"]: c for c in pm["clips"]}
                only_scenes |= {sc for sc, c in prev_clips.items() if f"{c['source']}:{c['id']}" in veto}
        except Exception:  # noqa
            prev_clips = {}
    for unit in plan:
        sid = unit["scene"]
        if only_scenes and prev_clips.get(sid) and sid not in only_scenes:   # cena mantida: o clipe anterior vira o unico candidato (mesma selecao, sem custo)
            pc = prev_clips[sid]
            by_scene[sid] = [{"id": pc["id"], "source": pc["source"], "title": pc["title"], "page": pc["page"], "dur": pc["clip_seconds"], "m": pc["metrics"], "phash": pc["phashes"][0] if pc.get("phashes") else 0,
                              "phashes": pc["phashes"], "sha256": pc["sha256"], "kw_hit": 1, "mood_range": MOODS[unit["mood"]], "mood_ok": True, "preview": pc["preview_url"], "vision": pc.get("vision"),
                              "entry": {"source": pc["source"], "id": pc["id"], "title": pc["title"], "page": pc["page"], "preview": pc["preview_url"]}, "score": (pc.get("scores") or {}).get("unary", 1.0)}]
            rej_all[sid] = []; print("VNC_CURATE_MANTIDA", sid, pc["source"], pc["id"], flush=True); continue
        pool = pool_for(unit)
        if sid in pins:
            unit["_pinned"] = sid not in exact_commons   # pin tradicional: exceções históricas; Commons exato mantém título/tema e visão completos
            pool = {k: v for k, v in pool.items() if k == pins[sid]}; print("VNC_CURATE_PIN", sid, pins[sid], "no pool" if pool else "FORA DO POOL (confira o preflight)", flush=True)
        cands, rej = evaluate(unit, pool, 30)
        if len(cands) < 3 and sid not in pins:  # reformulacao automatica: consultas do arco padrao + clima, mais candidatos (1 rodada)
            fb = [q for s in tpl if s["id"] == sid for q in s["queries"]] + [q for t in PLAN.LEX if True for q in t[1] if t[3] == unit["mood"]]
            try:   # tags reais do Mixkit JA MEDIDAS (modo bank) com clipes livres, antes das consultas genericas do clima; sem medicao nao muda nada
                from agents import vnc_bank as BK
                _sg = BK.sugestoes(list(unit["queries"]) + list(unit["prefer"]), BK.carregar_medido(), json.loads(BK.FONTES.read_text(encoding="utf8")).get("mapa_temas"), ja={BK.slug(q) for q in unit["queries"]}, usados_mk=BK.usados(reg)[0])
                if _sg:
                    print("VNC_CURATE_SUGESTAO_BANCO", sid, _sg); fb = _sg + fb
            except Exception as _e:  # noqa
                print("VNC_CURATE_WARN sugestao_banco", repr(_e)[:60])
            pool2 = pool_for(unit, fb[:10]); c2, r2 = evaluate(unit, pool2, 45); cands = c2; rej += r2
            print("VNC_CURATE_REFORMULA", sid, "candidatos agora", len(cands))
            if not cands and len(fb) > 10:   # 2a rodada so se ainda ZERO: consultas mais amplas do clima, em vez de bloquear e custar outra rodada de CI (~15 min)
                pool3 = pool_for(unit, fb[10:26]); c3, r3 = evaluate(unit, pool3, 45); cands = c3; rej += r3
                print("VNC_CURATE_REFORMULA2", sid, "candidatos agora", len(cands))
        by_scene[sid] = cands; rej_all[sid] = rej
        print("VNC_TIME cena", sid, round(time.time() - t0), "s", flush=True)
        print("VNC_CURATE_SCENE", sid, unit["mood"], unit["interpretation"], "pool", len(pool), "candidatos", len(cands), [c["id"] for c in cands[:6]], "rej", rej[:3], flush=True)
    cache_save(cache)  # so medidas (sem midia): util tambem em dry-run
    # selecao global + direitos + reserva (com recuperacao: remove so o invalido e reseleciona)
    chosen, util, trace, license_info = None, 0, {}, {}
    for attempt in range(1, 7):
        chosen, util, trace = SEL.select_sequence(plan, by_scene)
        if not chosen:
            manifest["qa"]["bloqueio"] = trace.get("bloqueio"); manifest["qa"]["rejeicoes"] = rej_all
            return _finish(manifest, mf_path, None, dry, 4)
        bad = {}
        for c in chosen:
            u = f"{c['source']}:{c['id']}"
            if u in license_info and license_info[u][0]:
                continue
            license_info[u] = SRC.rights(c["entry"], ctx)
            if not license_info[u][0]:
                bad[u] = license_info[u][1]
        if os.environ.get("VNC_PEOPLE_SCAN", "1") != "0":   # QA visual: pessoas nos clipes escolhidos (detector real); reprovado entra na recuperacao abaixo
            for c, u in zip(chosen, plan):
                k = f"{c['source']}:{c['id']}"
                if k in bad or "hands" in u.get("allow", []): continue
                why = people_check(c["source"], c["id"], c["preview"], c["dur"], cache, work)
                if why: bad[k] = why
            cache_save(cache)
        if not bad and not dry:
            ok, blocked = MEM.try_reserve(as_ep, run_id, [{"source": c["source"], "id": c["id"], "scene": u["scene"], "interval": [0, round(min(c["dur"], u["min_seconds"]), 2)], "title": c["title"],
                                                           "page": c["page"], "license": SRC.LICENSES[c["source"]], "sha256": c["sha256"], "phashes": c["phashes"], "dur": c["dur"]}
                                                          for c, u in zip(chosen, plan)], reg=reg)
            bad = {k: "reserva recusada: " + "; ".join(v) for k, v in blocked.items()}
            manifest["reservation_state"] = "reserved" if ok else "recusada"
        if not bad:
            break
        print("VNC_CURATE_RECUPERA", attempt, "removendo", bad)
        for sid in by_scene:
            by_scene[sid] = [c for c in by_scene[sid] if f"{c['source']}:{c['id']}" not in bad]
    else:
        manifest["qa"]["bloqueio"] = "limite de tentativas de recuperacao"; return _finish(manifest, mf_path, None, dry, 4)
    clips = []
    for c, u in zip(chosen, plan):
        ok, ev, hd = license_info[f"{c['source']}:{c['id']}"]
        clips.append({"scene": u["scene"], "source": c["source"], "id": c["id"], "title": c["title"], "page": c["page"], "preview_url": c["preview"], "hd_url": hd,
                      "license": SRC.LICENSES[c["source"]], "license_ok": ok, "license_evidence": ev, "interval": [0, round(min(c["dur"], u["min_seconds"]), 2)], "clip_seconds": c["dur"],
                      "sha256": c["sha256"], "phashes": c["phashes"], "segment": {"start": u["start"], "end": u["end"], "emotion": u["emotion"], "interpretation": u["interpretation"]},
                      "justification": f"clima {u['mood']} (brilho {c['m']['brightness']}), movimento {c['m']['motion']}, palavras-chave {c['kw_hit']}, interpretacao={u['interpretation']}",
                      "scores": {"unary": round(c["score"], 3), "clip_sem": c.get("clip_sem")}, "vision": c.get("vision"), "metrics": c["m"], "alternatives": [f"{a['source']}:{a['id']}" for a in by_scene[u["scene"]] if a["id"] != c["id"] or a["source"] != c["source"]][:4]})
    manifest.update({"status": "OK", "clips": clips, "sequence_utility": util, "trace": trace})
    manifest["qa"].update({"vision": vision_state, "fontes_ativas": sources, "fontes_com_chave_ausente": [x for x in ("pexels", "pixabay") if x not in sources], "clips": len(clips), "distinct": len({(c["source"], c["id"]) for c in clips}), "sources": sorted({c["source"] for c in clips}), "license_all_ok": all(c["license_ok"] for c in clips),
                           "duracao_total_estimada": plan[-1]["end"], "aprovacao_estetica_humana": "NAO_VERIFICADA"})
    errs = validate_manifest(manifest); manifest["qa"]["manifest_errors"] = errs
    if errs:
        manifest["status"] = "BLOQUEADO"
    return _finish(manifest, mf_path, chosen, dry, 0 if not errs else 5)


def people_check(source, cid, preview, dur, cache, work):
    """Detector de pessoas (torchvision) num clipe escolhido; resultado em cache['peoplescan']. Retorna motivo de veto ou None. Falha do detector => None + aviso (nao trava a curadoria)."""
    store = cache.setdefault("peoplescan", {}); key = f"{source}:{cid}"
    try:
        if key not in store:
            f = work / f"{source}_{cid}.mp4"
            if not f.exists():
                f.write_bytes(get(preview))
            store[key] = VIS.detect_people(VIS.person_frames(f, _ffmpeg(), dur))
        return VIS.people_verdict(store[key])
    except Exception as e:  # noqa
        print("VNC_CURATE_WARN people_check", key, repr(e)[:80]); return None


def visualqa(ep):
    cfgc = json.loads((ROOT / "run" / "curate.json").read_text(encoding="utf8"))
    items = [(f.get("id"), f["preview_url"]) for f in cfgc.get("fixtures", [])]
    mp = ROOT / "episodes" / f"{ep}_curadoria_manifest.json"
    if mp.exists() and not cfgc.get("so_fixtures"):
        items += [(f"{c['source']}:{c['id']}", c["preview_url"]) for c in json.loads(mp.read_text(encoding="utf8")).get("clips", [])]
    cache = cache_load()
    work = Path("/tmp/curate"); work.mkdir(exist_ok=True); bad = 0
    for cid, url in items:
        try:
            f = work / ("vqa_" + re.sub(r"[^A-Za-z0-9]+", "_", str(cid)) + ".mp4"); f.write_bytes(get(url))
            e = subprocess.run([_ffmpeg(), "-hide_banner", "-i", str(f)], capture_output=True, text=True).stderr
            m = re.search(r"Duration: (\d+):(\d+):([\d.]+)", e); dur = int(m.group(1)) * 3600 + int(m.group(2)) * 60 + float(m.group(3)) if m else 8.0
            ds = VIS.detect_people(VIS.person_frames(f, _ffmpeg(), dur))
            why = VIS.people_verdict(ds); bad += bool(why)
            print("VNC_VQA", cid, "dur", round(dur, 1), "deteccoes_por_quadro", ds, "VETO" if why else "ok", flush=True)
        except Exception as e:  # noqa
            print("VNC_VQA_ERRO", cid, repr(e)[:100])
    print("VNC_VQA_RESUMO", len(items), "clipes", bad, "vetados (provavel", VIS.PS_SCORE, "forte", VIS.PS_STRONG, "quadros", VIS.PS_FRAMES, ")")
    cache_save(cache); return 0


def _finish(manifest, mf_path, chosen, dry, code):
    out = Path("/tmp/curate_out"); out.mkdir(exist_ok=True)
    (out / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=1), encoding="utf8")
    if not dry:
        mf_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=1) + "\n", encoding="utf8")
        if manifest["status"] == "OK":  # selecao no formato do gate/pipeline + registro (reservado conta como usado)
            sel = {"schema_version": "1.0.0", "project": "verbo-no-chao", "episode_id": manifest["episode"], "kind": "SCENE_CLIP_SELECTION_CURADORIA_AUTOMATICA", "engine_version": ENGINE_VERSION,
                   "run_id": manifest["run_id"], "publication_authorized": False, "master_approved": False, "scope": "DIRECAO_VISUAL_NAO_MASTER_NAO_PUBLICACAO",
                   "clips": [{k: c[k] for k in ("scene", "source", "id", "license", "page", "interval")} | {"preview_seconds": c["clip_seconds"], "note_pt": c["justification"]} for c in manifest["clips"]]}
            (ROOT / "contracts" / f"{manifest['episode'].lower()}_scene_clip_selection.json").write_text(json.dumps(sel, ensure_ascii=False, indent=1) + "\n", encoding="utf8")
            from agents import vnc_gates as G
            reg = G.load_registry(); G.REGISTRY.write_text(json.dumps(G.register(manifest["episode"], sel, reg), ensure_ascii=False, indent=1) + "\n", encoding="utf8")
    print("VNC_CURATE_STATUS", manifest["status"], "clips", len(manifest["clips"]), "dry" if dry else "persistido", "bloqueio:", manifest["qa"].get("bloqueio") or manifest["qa"]["diagnostico"])
    if chosen:
        from PIL import Image, ImageDraw
        tw, th = 400, 225; cols = 4   # folha 4x3 em 400x225: pessoas pequenas (turistas) ficam visiveis; VER ANTES de musica/voz/build
        sheet = Image.new("RGB", (cols * tw, 3 * th), (12, 12, 14)); d = ImageDraw.Draw(sheet)
        for i, c in enumerate(chosen):
            try:
                f = Path("/tmp/curate") / f"{c['source']}_{c['id']}.mp4"
                if not f.exists(): f.write_bytes(get(c["preview"]))
                sheet.paste(thumb(f, c["dur"]), ((i % cols) * tw, (i // cols) * th)); d.text(((i % cols) * tw + 4, (i // cols) * th + 4), f"S{i + 1:02d} {c['id']}", fill=(255, 220, 90))
            except Exception:  # noqa
                pass
        b = io.BytesIO(); sheet.save(b, "JPEG", quality=82); (out / "selecao.jpg").write_bytes(b.getvalue()); sb = base64.b64encode(b.getvalue()).decode()
        for n in range(0, len(sb), 1800):
            print("VNC_CURATE_SHEETB64", n // 1800, sb[n:n + 1800])
    print("VNC_CURATE_JSON", json.dumps({k: manifest[k] for k in ("episode", "status", "reservation_state")} | {"clips": [(c["scene"], c["id"], c["title"]) for c in manifest["clips"]]}, ensure_ascii=False))
    return code


if __name__ == "__main__":
    sys.exit(run(sys.argv[1]))
