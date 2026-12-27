"""Trilha por quadro (dono, 25/12/2026): cada quadro tem o seu som, sorteado entre as faixas que passaram na medicao, e nenhuma se repete.
  python tools/vnc_trilha.py medir run/qa.json     {"task":"trilha","quadro":"FORA","max":8,"acento_s":2.0,"segundos":72}   (GitHub, vnc-qa-lab: baixa SO as finalistas e imprime VNC_TRILHA)
  python tools/vnc_trilha.py gravar <log.txt>      guarda as medidas no banco contracts/vnc_trilhas_v1.json
  python tools/vnc_trilha.py sortear <EP> [--nonce x] [--seco]   sorteia, grava music_page e music_inicio no episodio (depois: run/curate.json mode music registra)
  python tools/vnc_trilha.py banco                 quantas restam por quadro
A maquina mede (pulso, ataques, percussao, modo, espaco para a voz, arco), nao sente: quem aprova o tom e o dono, ouvindo."""
import json, random, re, sys
from pathlib import Path
R = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(R))
BANCO, REG, PAG = "contracts/vnc_trilhas_v1.json", "contracts/vnc_clip_registry_v1.json", "https://mixkit.co/free-stock-music/%s/"
BURACO = -14   # queda maxima (dB) no meio da faixa
ler = lambda p: json.loads(Path(p).read_text(encoding="utf8"))
slug_de = lambda u: str(u or "").rstrip("/").split("/")[-1]


def usadas(root=R):
    m = ler(root / REG)["music_used"]
    return {str(x.get("mixkit_id") or x.get("id")) for x in m}, {slug_de(x.get("page")) for x in m if x.get("page")}


def livres(quadro, root=R, episodio=None):
    """Faixas do quadro que nenhum OUTRO episodio usou. A do proprio episodio tambem sai: trocar de trilha nunca devolve a antiga."""
    ids, sl = usadas(root)
    return {s: f for s, f in ler(root / BANCO)["faixas"].items() if f["quadro"] == quadro and s not in sl and str((f.get("medida") or {}).get("id")) not in ids}


def nota(m, p):
    """0 a 100 contra o perfil do quadro, e o que saiu do perfil."""
    n, fora = 100.0, []
    for k in ("bpm", "ataques_s", "percussao", "arco_db"):
        a, b = p[k]; v = m[k] / 2 if k == "bpm" and m[k] > 130 else m[k]   # em musica lenta o medidor conta o pulso em dobro
        v = round(v, 3); d = max(a - v, v - b, 0)
        if d: n -= min(35, 12 + 60 * d / (b - a)); fora.append(f"{k} {v} fora de {a}-{b}")
    if m["voz"] > p["voz_max"]: n -= min(30, 200 * (m["voz"] - p["voz_max"])); fora.append(f"ocupa a faixa da voz ({m['voz']})")
    if p["menor"] and not m["menor"]: n -= 15; fora.append("tom maior")
    if m["buraco_db"] < BURACO: n -= 15; fora.append(f"some no meio ({m['buraco_db']} dB)")
    return round(max(0, n)), fora


def serve(f, minimo=70): m = f.get("medida") or {}; return m.get("nota", 0) >= minimo and m.get("buraco_db", 0) >= BURACO


def medir_faixa(arq, seg=72.0, acento=None):
    import librosa, numpy as np
    y, sr = librosa.load(str(arq), sr=22050, mono=True); hop = 512; q = sr / hop
    on = librosa.onset.onset_strength(y=y, sr=sr, hop_length=hop); rms = librosa.feature.rms(y=y, hop_length=hop)[0]; db = 20 * np.log10(rms + 1e-6)
    s1 = np.array([10 * np.log10(np.mean(10 ** (db[int(i * q):int((i + 1) * q)] / 10)) + 1e-12) for i in range(int(len(y) / sr))])   # nivel por segundo
    lim = len(y) / sr - seg
    if lim < 0: return {"erro": f"curta: {len(y) / sr:.1f} s"}
    pico = np.percentile(on, 99) + 1e-9; melhor = None
    for i in range(int(lim) + 1):   # trecho: ja entra com corpo, nao some no meio, e nao termina mais fraco do que comecou
        w = s1[i:i + int(seg)]; med = np.median(w); ini = w[:3].mean() - med; arco = w[-24:-6].mean() - w[2:20].mean(); bur = w[2:-4].min() - med
        p = -abs(min(0, ini + 2)) * 1.5 - max(0, -8 - bur) + min(5, max(-6, arco)) * .8
        if melhor is None or p > melhor[0]: melhor = (p, i, arco, bur, ini)
    _, i, arco, bur, ini = melhor; t = float(i)
    if acento:   # encosta um ataque da musica no acento do video (ex.: a queda aos 2,0 s)
        a = max(0, i + acento - .7); b = min(len(y) / sr - .1, i + acento + .7); k = int(a * q) + int(np.argmax(on[int(a * q):int(b * q)])); t = min(lim, max(0.0, k / q - acento))
    z = y[int(t * sr):int((t + seg) * sr)]; S = np.abs(librosa.stft(z)) ** 2; fr = librosa.fft_frequencies(sr=sr); H, Pp = librosa.decompose.hpss(S ** .5)
    voz = float(S[(fr >= 300) & (fr <= 3000)].sum() / S.sum()); ch = librosa.feature.chroma_stft(S=S, sr=sr).mean(1)
    mai = np.array([6.35, 2.23, 3.48, 2.33, 4.38, 4.09, 2.52, 5.19, 2.39, 3.66, 2.29, 2.88]); men = np.array([6.33, 2.68, 3.52, 5.38, 2.60, 3.53, 2.54, 4.75, 3.98, 2.69, 3.34, 3.17])
    c = lambda P: max(float(np.corrcoef(np.roll(P, r), ch)[0, 1]) for r in range(12)); oz = librosa.onset.onset_strength(y=z, sr=sr)
    return {"inicio": round(t, 2), "dur_total": round(len(y) / sr, 1), "bpm": round(float(np.atleast_1d(librosa.feature.tempo(onset_envelope=oz, sr=sr))[0]), 1), "ataques_s": round(len(librosa.onset.onset_detect(onset_envelope=oz, sr=sr)) / seg, 2),
            "percussao": round(float((Pp ** 2).sum() / ((Pp ** 2).sum() + (H ** 2).sum())), 3), "menor": bool(c(men) > c(mai)), "voz": round(voz, 3), "brilho_hz": round(float(librosa.feature.spectral_centroid(S=S ** .5, sr=sr).mean())),
            "arco_db": round(float(arco), 1), "buraco_db": round(float(bur), 1), "entrada_db": round(float(ini), 1), "acento": round(float(on[int((t + (acento or 0)) * q)] / pico), 2) if acento else None,
            "curva": [round(float(x - np.median(s1)), 1) for x in s1[int(t):int(t + seg)][::6]]}


def medir(cfg, root=R):
    from agents.vnc_master_build import fetch_music
    b = ler(root / BANCO); p = b["perfis"][cfg["quadro"]]["medida"]; fila = [(s, f) for s, f in livres(cfg["quadro"], root).items() if not f.get("medida")][:min(8, cfg.get("max", 6))]   # teto de 8: nada de baixar o acervo
    for s, f in fila:
        try:
            d = Path("/tmp") / f"{s}.mp3"; x = fetch_music(d, PAG % s); m = medir_faixa(d, cfg.get("segundos", 72), cfg.get("acento_s"))
            if "erro" in m: print("VNC_TRILHA_FORA", s, m["erro"]); continue
            mi, se = f["dur"].split(":")
            if abs(m["dur_total"] - int(mi) * 60 - int(se)) > 4: print("VNC_TRILHA_FORA", s, f"duracao {m['dur_total']} s nao bate com a ficha {f['dur']}: e outra faixa"); continue
            m["id"] = x["mixkit_id"]; m["sha256"] = x["sha256"][:16]; m["nota"], m["fora"] = nota(m, p); print("VNC_TRILHA", json.dumps({"slug": s, "medida": m}, ensure_ascii=False))
        except Exception as e: print("VNC_TRILHA_FORA", s, repr(e)[:160])   # noqa
    print("VNC_TRILHA_FIM", cfg["quadro"], len(fila))


def gravar(log, root=R):
    b = ler(root / BANCO); n = 0
    for l in Path(log).read_text(encoding="utf8", errors="ignore").splitlines():
        m = re.search(r"VNC_TRILHA (\{.*\})", l)
        if not m: continue
        d = json.loads(m[1]); m = d["medida"]; f = b["faixas"].get(d["slug"]); n += 1
        if m and f: f["medida"] = d["medida"]
    for f in b["faixas"].values():   # nota sempre recalculada com o perfil vigente
        if f.get("medida"): f["medida"]["nota"], f["medida"]["fora"] = nota(f["medida"], b["perfis"][f["quadro"]]["medida"])
    (root / BANCO).write_text(json.dumps(b, ensure_ascii=False, indent=1) + "\n", encoding="utf8"); return n


def sortear(ep, root=R, nonce="", minimo=70):
    """Sorteio com peso pela nota. Faixa que some no meio nao entra, por melhor que seja o resto (auditoria 27/12/2026: FORA 29 saiu com buraco de -15,9 dB). O mesmo episodio com o mesmo nonce da sempre o mesmo resultado (auditavel)."""
    from agents import vnc_naming as N
    e = N.entry(ep, root); q = e["quadro"]; b = ler(root / BANCO); ok = {s: f for s, f in livres(q, root).items() if serve(f, minimo)}
    if not ok: raise SystemExit(f"VNC_TRILHA_VAZIO {q}: nenhuma faixa livre com nota {minimo}+; medir mais finalistas ou ampliar o banco")
    ant = [x["episode"] for x in ler(root / REG)["music_used"] if x.get("episode") != ep and re.fullmatch(r"E\d+", x.get("episode") or "") and (N.entry(x["episode"], root) or {}).get("quadro") == q]
    ult = next((b["faixas"].get(slug_de(x.get("page")), {}).get("autor") for x in reversed(ler(root / REG)["music_used"]) if ant and x.get("episode") == ant[-1]), None)
    alt = {s: f for s, f in ok.items() if not ult or f.get("autor") != ult} or ok; k = sorted(alt)
    s = random.Random(f"{ep}|{nonce}").choices(k, [(alt[x]["medida"]["nota"] - minimo + 5) ** 2 for x in k])[0]
    return {"slug": s, **alt[s], "entre": k}


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["medir"]: medir(ler(a[1]))
    elif a[:1] == ["gravar"]: print("VNC_TRILHA_GRAVADAS", gravar(a[1]))
    elif a[:1] == ["sortear"]:
        x = sortear(a[1], nonce=a[a.index("--nonce") + 1] if "--nonce" in a else ""); print("VNC_TRILHA_SORTEADA", json.dumps(x, ensure_ascii=False))
        if "--seco" not in a:
            f = R / f"episodes/{a[1]}.json"; d = ler(f); d["music_page"] = PAG % x["slug"]; d["music_inicio"] = x["medida"]["inicio"]; f.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf8")
    elif a[:1] == ["banco"]:
        for q, p in ler(R / BANCO)["perfis"].items(): l = livres(q); print(q, "livres", len(l), "| medidas", sum(1 for f in l.values() if f.get("medida")), "| aprovadas no perfil", sum(serve(f) for f in l.values()))
    else: sys.exit(__doc__)
