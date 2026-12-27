"""Mesa de som: voz na frente, efeitos gravados pontuando, trilha sustentando. Aprovada pelo dono em 27/12/2026 17:26 (FORA 31) e valida para os tres quadros."""
import hashlib, json, os, subprocess, tempfile, urllib.request
from pathlib import Path
import numpy as np
from som.compositor import SR, R, rms, estilos, compor, sos
VOZ_EQ = "highpass=f=75,equalizer=f=135:t=q:w=1.0:g=-2.0,equalizer=f=280:t=q:w=1.0:g=-2.5,equalizer=f=3000:t=q:w=0.9:g=3.0,highshelf=f=8500:g=2.0,acompressor=threshold=-22dB:ratio=2.2:attack=12:release=160:makeup=1"
LUFS_FINAL, LUFS_VOZ = -16.0, -16.6
NIVEL = {"folha": -25, "tira_forte": -28, "tira": -31, "caneta": -28, "ar": -29, "sopro": -31, "fogo": -36, "terra": -27, "ambiente": -40}
FOLHAS = ("julgamento", "quebracabeca", "dossie")   # montagens em que a troca de cena e papel virando


def ff(exe, args):
    r = subprocess.run([exe, "-v", "error", *args], capture_output=True)
    if r.returncode: raise RuntimeError("ffmpeg: " + r.stderr[-400:].decode(errors="ignore"))
    return np.frombuffer(r.stdout, "<f4")


def lufs(x):
    """Volume integrado (ITU BS.1770) em 48 kHz."""
    from scipy.signal import lfilter
    x = np.asarray(x, dtype=float); x = x[:, None] if x.ndim == 1 else x
    x = lfilter([1.53512485958697, -2.69169618940638, 1.19839281085285], [1, -1.69065929318241, .73248077421585], x, axis=0); x = lfilter([1, -2, 1], [1, -1.99004745483398, .99007225036621], x, axis=0)
    n, h = int(.4 * SR), int(.1 * SR); p = np.array([(x[i:i + n] ** 2).mean(0).sum() for i in range(0, max(1, len(x) - n), h)]) + 1e-12; L = -.691 + 10 * np.log10(p); a = p[L > -70]
    if not len(a): return -70.0
    r = -.691 + 10 * np.log10(a.mean()) - 10; b = p[(L > -70) & (L > r)]; return float(-.691 + 10 * np.log10(b.mean()))


def envelope(x, a, r):
    h = 480; e = np.sqrt(np.convolve(x ** 2, np.ones(h) / h, "same"))[::h]; o = np.zeros_like(e); ca, cr = np.exp(-h / SR / a), np.exp(-h / SR / r); s = 0
    for i, z in enumerate(e): c = ca if z > s else cr; s = c * s + (1 - c) * z; o[i] = s
    return np.interp(np.arange(len(x)), np.arange(len(o)) * h + h / 2, o)


def banco_efeitos(): return json.loads((R / "contracts/vnc_efeitos_v1.json").read_text(encoding="utf8"))


def baixar(i, pasta):
    B = banco_efeitos(); reg = next((g[str(i)] for t in ("efeitos", "ambientes") for g in B[t].values() if str(i) in g), None); assert reg, f"efeito {i} fora do banco"
    p = Path(pasta) / f"{i}.mp3"
    if not p.exists(): p.write_bytes(urllib.request.urlopen(urllib.request.Request(B["url"] % (i, i), headers={"User-Agent": "Mozilla/5.0"}), timeout=60).read())
    if hashlib.sha256(p.read_bytes()).hexdigest()[:16] != reg["sha"]: raise RuntimeError(f"efeito {i} mudou na origem: medir e gravar de novo no banco")
    return p


class Efeitos:
    def __init__(s, exe, pasta, N): s.exe, s.pasta, s.N, s.E, s.log, s.c = exe, pasta, N, np.zeros((N, 2)), [], {}
    def som(s, i, hpf=120):
        if i not in s.c:
            y = ff(s.exe, ["-i", str(baixar(i, s.pasta)), "-f", "f32le", "-ac", "2", "-ar", str(SR), "-"]).reshape(-1, 2).copy(); y = sos(y, hpf, "high"); a = np.abs(y).max(1); y = y[max(0, int(np.argmax(a > .08 * a.max())) - 200):]; e = np.sqrt(np.convolve(y.mean(1) ** 2, np.ones(2400) / 2400, "same")); s.c[i] = (y / e.max(), int(np.argmax(e)))
        return s.c[i]
    def por(s, tipo, i, quando, nivel, pan=0., vel=1.0, dur=None, no_pico=True):
        y, p = s.som(i); y = y * 10 ** (nivel / 20)
        if vel != 1: y = y[np.arange(0, len(y) - 1, vel).astype(int)]; p = int(p / vel)
        if dur: y = y[:int(dur * SR)].copy(); k = min(len(y), int(.06 * SR)); y[-k:] *= np.linspace(1, 0, k)[:, None]
        a = int(quando * SR) - (p if no_pico and p < len(y) else 0); y = y[max(0, -a):]; a = max(0, a); n = min(len(y), s.N - a)
        if n > 0: s.E[a:a + n] += y[:n] * np.array([min(1, 1 - pan), min(1, 1 + pan)]); s.log.append((round(float(quando), 2), tipo, i))
    def fundo(s, i, a, b, nivel):
        y, _ = s.som(i, 90); y = np.tile(y, (1 + int((b - a) * SR) // len(y), 1))[:int((b - a) * SR)]; y = y / (np.sqrt((y ** 2).mean()) + 1e-9) * 10 ** (nivel / 20); k = min(len(y) // 2, int(.8 * SR)); y[:k] *= np.linspace(0, 1, k)[:, None]; y[-k:] *= np.linspace(1, 0, k)[:, None]; i0 = int(a * SR); n = min(len(y), s.N - i0); s.E[i0:i0 + n] += y[:n]; s.log.append((round(float(a), 2), "ambiente", i))


def tempo(ref, tempos):
    """'S06:escreveu+0.55' -> segundos"""
    import re, unicodedata
    n = lambda z: re.sub(r"\W", "", unicodedata.normalize("NFC", z).lower()); m = re.fullmatch(r"(S\d\d)(?::([^+-]+))?([+-][\d.]+)?", ref); assert m, f"tempo invalido: {ref}"
    b = next(w["ini"] for w in tempos["palavras"] if w["cena"] == m[1] and n(w["t"]) == n(m[2])) if m[2] else next(c["ini"] for c in tempos["cenas"] if c["id"] == m[1]); return b + float(m[3] or 0)


def efeitos(contrato, eventos, tempos, N, exe, pasta, montagem=None):
    X = Efeitos(exe, pasta, N); J = contrato["efeitos"]; r = np.random.default_rng(int(contrato["sorteio"]["semente"]) + 7); troca = "folha" if montagem in FOLHAS else "ar"; k = 0; pousos = []
    for e in sorted((e for e in eventos if e["s"] == "voo" and e["t"] > .2), key=lambda e: e["t"]):
        t = e["t"] + min(.44, .6 * (e.get("d") or .7))
        if pousos and t - pousos[-1] < .8: continue
        pousos.append(t); l = J[troca]; X.por(troca, l[k % len(l)], t - (.05 if troca == "folha" else 0), NIVEL[troca], pan=.12 * (-1) ** k, vel=1 + .05 * ((k * 7) % 3 - 1), dur=None if troca == "folha" else 1.6); k += 1
    ult = -9
    for j, e in enumerate(sorted((e for e in eventos if e["s"] == "papel" and e.get("g", 1) != .28 and e.get("g", 1) >= .12), key=lambda e: e["t"])):
        t = e["t"] + .12
        if t < .1 or t - ult < .3: continue
        ult = t; l = J["tira"]; X.por("tira", l[(j + 1) % len(l)], t, NIVEL["tira_forte" if e["g"] > .5 else "tira"], pan=(-.25, .2, .05)[j % 3], vel=1 + .04 * ((j * 5) % 3 - 1), dur=.45)
    for e in eventos:
        d = e.get("d") or .5
        if e["s"] == "caneta": X.por("caneta", J["caneta"][0], e["t"] + d * .5, NIVEL["caneta"], pan=.1, vel=min(1.6, max(.7, 1.28 / max(.45, d + .15))), dur=max(.6, d + .4))
        elif e["s"] == "fogo": X.fundo(J.get("fogo", [1330])[0], max(0, e["t"]), min(tempos["fim"], e["t"] + (e.get("d") or 5)), NIVEL["fogo"])
    ult = -9
    for j, e in enumerate(sorted((e for e in eventos if e["s"] == "sopro" and e["t"] > .2), key=lambda e: e["t"])):
        if e["t"] - ult < 1.2: continue
        ult = e["t"]; l = J["sopro"]; X.por("sopro", l[j % len(l)], e["t"] + .5 * (e.get("d") or .8), NIVEL["sopro"], pan=.1 * (-1) ** j, dur=2.2)
    for e in contrato.get("extras", []): X.por("extra", e["id"], tempo(e["em"], tempos), e.get("nivel", NIVEL["terra"]), pan=.15)
    for e in contrato.get("ambientes", []):
        c = {x["id"]: x for x in tempos["cenas"]}; X.fundo(e["id"], c[e["de"]]["ini"], c[e.get("ate", e["de"])]["fim"], e.get("nivel", NIVEL["ambiente"]))
    galo = [e for e in eventos if e["s"] == "galo"]
    if galo:
        from motores.nucleo import som as antigo
        for e in galo: y = antigo._som("galo", None, r); y = y / np.abs(y).max() * 10 ** (-16 / 20); i = int(e["t"] * SR); n = min(len(y), N - i); X.E[i:i + n] += y[:n, None]; X.log.append((round(e["t"], 2), "galo", 0))
    return X


def mixar(contrato, voz_arq, tempos, eventos, T, exe="ffmpeg", pasta=None, montagem=None, musica=None):
    N = int(T * SR); pasta = Path(pasta or tempfile.mkdtemp(prefix="som_")); pasta.mkdir(parents=True, exist_ok=True); q = estilos()[contrato["quadro"]]; fim = int(tempos["voz"] * SR)
    v = ff(exe, ["-i", str(voz_arq), "-af", VOZ_EQ, "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"]).copy(); v = np.pad(v, (0, max(0, N - len(v))))[:N]; v *= 10 ** ((LUFS_VOZ - lufs(v[:fim])) / 20)
    g = np.clip(envelope(np.roll(v, -int(.04 * SR)), .03, .18) / 10 ** (-24 / 20), 0, 1); fala = np.zeros(N, bool)
    for w in tempos["palavras"]: fala[int(w["ini"] * SR):int(w["fim"] * SR)] = True
    X = efeitos(contrato, eventos, tempos, N, exe, pasta, montagem); E = 1.35 * X.E * (1 - .3 * g)[:, None]
    if musica is None: musica, marcas, _ = compor(contrato, tempos, eventos, T)
    else: marcas = []
    M = np.pad(musica, ((0, max(0, N - len(musica))), (0, 0)))[:N].astype(float)
    from scipy.signal import butter, sosfiltfilt
    M -= sosfiltfilt(butter(2, [700, 4500], "band", fs=SR, output="sos"), M, axis=0) * (.45 * g)[:, None]; M *= 10 ** ((-4.5 * g) / 20)[:, None]   # abre espaco so na faixa da voz e so quando ele fala
    k = int(3.2 * SR); M[-k:] *= (np.linspace(1, 0, k) ** 1.4)[:, None]
    M *= 10 ** ((rms(v[fala]) - q["voz_menos_musica_db"] - rms(M.mean(1)[fala])) / 20); fecho = M[fim + SR:N - 3 * SR].mean(1); alto = rms(fecho) - (rms(v[fala]) - 4.5)
    if alto > 0: z = np.ones(N); z[fim:] = 10 ** (-alto / 20); z[fim - SR // 2:fim] = np.linspace(1, 10 ** (-alto / 20), SR // 2); M *= z[:, None]   # o fecho nunca passa da voz
    S = v[:, None] + E + M; S *= 10 ** ((LUFS_FINAL - lufs(S)) / 20); m = M.mean(1); p = ~fala; p[fim:] = False
    med = {"voz_menos_musica_db": round(float(rms(v[fala]) - rms(m[fala])), 1), "musica_nas_pausas_db": round(float(rms(m[p])), 1), "musica_0_2s_db": round(float(rms(m[:2 * SR])), 1), "efeitos_db": round(float(rms(E[:fim].mean(1))), 1), "efeitos": len(X.log), "secoes": len(marcas)}
    return S.astype("<f4"), med, X.log


def limites(med):
    """O que foi aprovado, em numeros: musica presente desde o comeco, voz sempre na frente, efeitos discretos."""
    e = []
    if not 9.5 <= med["voz_menos_musica_db"] <= 15: e.append(f"musica {med['voz_menos_musica_db']} dB abaixo da voz (aceito 9,5 a 15)")
    if med["musica_0_2s_db"] < -36: e.append(f"abertura quase muda ({med['musica_0_2s_db']} dB)")
    if med["musica_nas_pausas_db"] < -34: e.append(f"pausas vazias ({med['musica_nas_pausas_db']} dB)")
    if med["efeitos_db"] > -30: e.append(f"efeitos altos demais ({med['efeitos_db']} dB)")
    return e


def finalizar(video, saida, contrato, voz_arq, tempos, eventos, T, exe="ffmpeg", pasta=None, montagem=None, musica=None):
    """Troca o som do video pronto, sem tocar na imagem."""
    S, med, log = mixar(contrato, voz_arq, tempos, eventos, T, exe, pasta, montagem, musica); erros = limites(med)
    if erros: raise RuntimeError("mesa de som fora do aprovado: " + " | ".join(erros))
    f = Path(tempfile.mkstemp(suffix=".f32")[1]); S.tofile(f)
    subprocess.run([exe, "-v", "error", "-y", "-i", str(video), "-f", "f32le", "-ac", "2", "-ar", str(SR), "-i", str(f), "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-af", "alimiter=limit=0.84:level=0:attack=3:release=60", "-c:a", "aac", "-b:a", "192k", "-t", f"{T:.2f}", "-movflags", "+faststart", str(saida)], check=True); f.unlink(); return {**med, "log": log}
