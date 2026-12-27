"""Compoe a trilha de um video a partir do contrato contracts/som_<EP>.json e dos tempos da narracao. Mesmo contrato + mesma voz = mesma musica."""
import json, re, hashlib
from pathlib import Path
try: import numpy as np
except ImportError: np = None   # validar o contrato nao precisa de numpy (pre-voz roda sem ele)
SR = 48000; R = Path(__file__).resolve().parents[1]; BANCO = R / "assets/instrumentos"
PC = {"C": 0, "C#": 1, "D": 2, "D#": 3, "E": 4, "F": 5, "F#": 6, "G": 7, "G#": 8, "A": 9, "A#": 10, "B": 11}
GRAU = {"i": (0, 3, 7), "I": (0, 4, 7), "III": (3, 7, 10), "iv": (5, 8, 12), "IV": (5, 9, 12), "v": (7, 10, 14), "V": (7, 11, 14), "VI": (8, 12, 15), "VII": (10, 14, 17), "bII": (1, 5, 8)}
MENOR = (0, 2, 3, 5, 7, 8, 10)
DESENHOS = [[0, 0, 2, 0, 1, 0, 2, 0], [0, 0, 2, 0, 1, 0, 2], [0, 2, 0, 1, 0, 2, 3, 2], [0, 0, 0, 2, 0, 0, 1, 2], [0, 1, 2, 1, 3, 1, 2, 1], [0, 2, 1, 2, 0, 2, 3, 1], [0, 0, 3, 0, 2, 0, 1, 0], [0, 1, 0, 2, 0, 1, 3], [0, 3, 2, 3, 1, 3, 2, 0], [0, 0, 1, 2, 0, 0, 2, 1]]
ARPEJOS = [[0, 2, 3, 4, 3, 2], [0, 1, 2, 3, 2, 1], [0, 2, 1, 3, 2, 4, 3, 2], [0, 3, 2, 4], [0, 2, 4, 3], [0, 1, 3, 2, 4, 2], [0, 2, 3, 5, 4, 2], [0, 4, 2, 3]]
estilos = lambda: json.loads((R / "som/estilos.json").read_text(encoding="utf8"))
rms = lambda x: 20 * np.log10(np.sqrt(np.mean(np.asarray(x, dtype=float) ** 2)) + 1e-9)


def sos(x, f, tipo, n=2):
    from scipy.signal import butter, sosfilt
    return sosfilt(butter(n, f, tipo, fs=SR, output="sos"), x, axis=0)


class Banco:
    """Instrumentos gravados (CC0): arquivos <midi>_v<forca>_r<repeticao>.ogg, com a nota pedida tirada da gravacao mais proxima."""
    def __init__(s): s.c, s.z, s.k = {}, {}, {}
    def abrir(s, p):
        if p not in s.c:
            import soundfile as sf
            from scipy.signal import resample_poly
            y, sr = sf.read(str(p), always_2d=True, dtype="float32"); y = y if y.shape[1] == 2 else np.repeat(y, 2, 1); s.c[p] = resample_poly(y, 160, 147, axis=0).astype("f4") if sr == 44100 else y
        return s.c[p]
    def nota(s, inst, n, forte=False):
        if inst not in s.z:
            z = {}
            for p in sorted((BANCO / inst).glob("*_v*_r*.ogg")): m = re.match(r"(\d+)_v(\d)_r", p.name); z.setdefault(int(m[1]), {}).setdefault(int(m[2]), []).append(p)
            assert z, f"instrumento ausente no banco: {inst}"; s.z[inst] = z
        z = s.z[inst]; lo, hi = min(z), max(z)
        while n < lo - 3: n += 12
        while n > hi + 3: n -= 12
        b = min(z, key=lambda x: abs(x - n)); v = z[b]; l = v[max(v) if forte else min(v)]; s.k[inst] = s.k.get(inst, 0) + 1; y = s.abrir(l[s.k[inst] % len(l)]); r = 2 ** ((n - b) / 12)
        if abs(r - 1) < 1e-6: return y
        x = np.arange(0, len(y) - 1, r); i = x.astype(int); f = (x - i)[:, None].astype("f4"); return y[i] * (1 - f) + y[i + 1] * f
    def batida(s, inst, qual): l = sorted((BANCO / inst).glob(qual)); assert l, f"batida ausente: {inst}/{qual}"; s.k[inst] = s.k.get(inst, 0) + 1; return s.abrir(l[s.k[inst] % len(l)])


TIMP = {1: 87.3, 2: 123.5, 3: 138.6, 4: 164.8, 5: 185.0}   # afinacao medida das gravacoes


def secoes(contrato, tempos, eventos=()):
    """Comeco de cada secao: o corte real na tela quando ele existe perto do inicio da cena, senao a propria cena. A abertura tambem quebra na troca de imagem."""
    c = tempos["cenas"]; pousos = sorted(e["t"] + min(.44, .6 * (e.get("d") or .7)) for e in eventos if e["s"] in ("voo", "sopro") and e["t"] > .2); s = []
    for k, x in enumerate(c):
        a = 0.0 if not k else min((p for p in pousos if -.55 < p - x["ini"] < .45), key=lambda p: abs(p - x["ini"]), default=x["ini"]); s.append([x["id"], a])
    fim = tempos["voz"] + .1; o = []
    for k, (i, a) in enumerate(s):
        b = s[k + 1][1] if k + 1 < len(s) else fim; f = contrato["cenas"][i]["funcao"]; dentro = [p for p in pousos if a + 1.3 < p < b - 1.0]; dentro = dentro[:1] if k in (0, len(s) - 1) else []
        lim = [a, *dentro, b]; seg = contrato["cenas"][i].get("depois")
        for j, (u, v) in enumerate(zip(lim, lim[1:])): o.append({"cena": i, "a": u, "b": v, "funcao": (seg or f) if j else f, "sub": j})
    return o


def grade(a, b, passo): n = max(1, round((b - a) / passo)); return np.linspace(a, b, n + 1)[:-1]


def compor(contrato, tempos, eventos=(), total=None):
    from scipy.signal import fftconvolve
    E = estilos(); q = E[contrato["quadro"]]; s = contrato["sorteio"]; K = q["conjuntos"][s["conjunto"]]; T = total or tempos["fim"] + 6.3; N = int((T + 4) * SR); rg = np.random.default_rng(int(s["semente"])); bc = Banco()
    tom = 48 + PC[s["tom"]]; tom -= 12 if tom > 53 else 0; passo = s["passo_s"]; colo = contrato["quadro"] == "DORES"
    B = {k: np.zeros((N, 2), "f4") for k in ("pulso", "leito", "notas", "solo", "perc")}; marcas = []
    def por(b, t, y, g, dur=None, pan=0., ata=0., sol=.15):
        y = y.copy(); g = float(g)
        if dur: n = min(len(y), int((dur + sol) * SR)); y = y[:n]; k = min(n, int(sol * SR)); y[-k:] *= np.linspace(1, 0, k, dtype="f4")[:, None] ** 1.5
        if ata: k = min(len(y), int(ata * SR)); y[:k] *= (np.sin(np.linspace(0, np.pi / 2, k)) ** 2).astype("f4")[:, None]
        i = int(round(max(0, t) * SR)); n = min(len(y), N - i)
        if n > 0: B[b][i:i + n] += y[:n] * g * np.array([min(1, 1 - pan), min(1, 1 + pan)], "f4")
    antes = {}
    def vozes(cam, notas, centro, n=3):   # conducao de vozes: cada nota anda o minimo
        ant = antes.get(cam) or [centro - 5, centro, centro + 5, centro + 9][:n]; pcs = [x % 12 for x in notas]; o = []
        for i in range(n): p = pcs[i % len(pcs)]; c = [m for m in range(centro - 11, centro + 13) if m % 12 == p and m not in o]; o.append(min(c, key=lambda m: abs(m - ant[i]) + .4 * abs(m - centro)))
        antes[cam] = sorted(o); return antes[cam]
    def bate(t, raiz, g):   # percussao do conjunto, com o timpano afinado na nota do acorde
        for p in K["perc"]:
            if p == "timpano":
                alvo = 440 * 2 ** ((raiz - 69) / 12)
                while alvo < 62: alvo *= 2
                while alvo > 150: alvo /= 2
                i = min(TIMP, key=lambda k: abs(np.log2(TIMP[k] / alvo))); y = bc.batida("timpano", f"*Timpani{i}_Hit_v{3 if g > .45 else 1}*"); r = alvo / TIMP[i]; x = np.arange(0, len(y) - 1, r); j = x.astype(int); f = (x - j)[:, None].astype("f4"); por("perc", t, y[j] * (1 - f) + y[j + 1] * f, g, 3.2, sol=1.2)
            elif p == "bumbo": por("perc", t, bc.batida("bumbo", f"*_v{5 if g > .7 else 3}_*"), .6 * g, 2.2, sol=.6)
            elif p == "tambor_mao": por("perc", t, bc.batida("tambor_mao", "*HDrumL*"), .75 * g, 1.6, sol=.4)
            elif p == "tamborim" and g > .5: por("perc", t, bc.batida("tamborim", "*"), .16 * g, .8, pan=.3)
    ac = lambda g, base=None: [(base if base is not None else tom) + x for x in GRAU[g]]
    mot, ritmo = s["motivo"], s["ritmo"]
    def melodia(cam, inst, a, b, seq, g, centro, dens=1.0, dur=None):
        """o motivo do video, sempre encaixado no acorde do momento"""
        u = passo * (2 if not colo else 1.6) / dens; t = a + (u if cam == "notas" else 0); k = 0
        while t < b - .35:
            j = min(len(seq) - 1, int((t - a) / (b - a) * len(seq))); ch = {x % 12 for x in ac(seq[j])}; alvo = centro + MENOR[mot[k % len(mot)] % 7] + 12 * (mot[k % len(mot)] // 7) + (tom % 12) - (centro % 12)
            if k % 2 == 0 or mot[k % len(mot)] % 7 in (5, 6): alvo = min((m for m in range(alvo - 4, alvo + 5) if m % 12 in ch), key=lambda m: abs(m - alvo), default=alvo)
            d = u * ritmo[k % len(ritmo)]; d = min(d, b - t); por(cam, t + rg.normal(0, .004), bc.nota(inst, alvo), g, dur or max(.8, d * 1.15), pan=-.06 if cam == "notas" else .1, ata=.06 if cam == "solo" else 0, sol=.7); t += d; k += 1
    def forte(t, raiz, g, dur=2.4):
        if colo:
            for n in (raiz - 12, raiz, raiz + 7): por("notas", t, bc.nota(K["notas"], n), .8 * g, 3.4, sol=1.2)
        else:
            for n in (raiz - 24, raiz - 12, raiz - 5): por("notas", t, bc.nota("piano", n, True), g, dur, sol=1.0)
    S = secoes(contrato, tempos, eventos)
    for k, x in enumerate(S):
        a, b, F = x["a"], x["b"], E["funcoes"][x["funcao"]]; G = F["g"]; seq = s["harmonia"][f"{x['cena']}.{x['sub']}" if f"{x['cena']}.{x['sub']}" in s["harmonia"] else x["cena"]]
        if x["sub"] and x["funcao"] != contrato["cenas"][x["cena"]]["funcao"] and f"{x['cena']}.{x['sub']}" not in s["harmonia"]: seq = F["h"][0]
        lim = np.linspace(a, b, len(seq) + 1); raiz0 = ac(seq[0])[0]; raiz0 -= 12 if raiz0 > 55 else 0; marcas.append(a)
        if G.get("perc") or G.get("acento"): bate(a, raiz0, G.get("perc") or G["acento"])
        if G.get("forte"): forte(a, raiz0, .62 * G["forte"])
        if G.get("prato") and not colo and a > 3: por("perc", a - 1.7, bc.batida("prato_cresc", "*Short*"), .10, 1.7, sol=.15)
        for j, g in enumerate(seq):
            u, v = lim[j], lim[j + 1]; ch = ac(g); rz = ch[0] - (12 if ch[0] > 55 else 0); sobe = (.85 + .3 * (j + .5) / len(seq)) if G.get("cresce") else 1.0
            if G.get("leito"):
                for n in [rz - (12 if rz > 47 else 0)] + vozes("leito", ch, 55, 2): por("leito", u, bc.nota(K["leito"], n), .33 * G["leito"] * sobe, v - u, pan=.12, ata=.45 if not j else .3, sol=.9)
            if G.get("alto"):
                for n in vozes("alto", ch, 65, 2): por("leito", u, bc.nota(K["alto"], n), .17 * G["alto"] * sobe, v - u, pan=-.18, ata=.7, sol=1.0)
            if G.get("pulso"):
                p = passo; des = s["desenho"]
                if colo:
                    esc = sorted({m for m in range(rz, rz + 30) if m % 12 in {c % 12 for c in ch}})
                    for i, t in enumerate(grade(u, v, p)): por("pulso", t + rg.normal(0, .005), bc.nota(K["pulso"], esc[min(len(esc) - 1, des[i % len(des)])]), .5 * G["pulso"] * (1 if i == 0 else .72), 2.6, pan=(-.12, .1)[i % 2], sol=1.0)
                    por("leito", u, bc.nota(K["baixo"], rz - 12), .22 * G["pulso"], v - u, ata=.4, sol=.8)
                else:
                    alt = [rz, rz + (ch[1] - ch[0]), rz + (ch[2] - ch[0]), rz + 12]; gr = grade(u, v, p)
                    for i, t in enumerate(gr):
                        c = (.85 + .3 * i / max(1, len(gr) - 1)) if G.get("cresce") else 1.0; z = 1.0 if i == 0 else .8 if i % 4 == 0 else .5 if i % 2 == 0 else .42; h = t + (rg.normal(0, .004) if i else 0)
                        por("pulso", h, bc.nota(K["pulso"], alt[des[i % len(des)]], z > .7), .62 * G["pulso"] * z * c, .55, pan=.15, sol=.25)
                        if i % 4 == 0 and G.get("baixo"): por("pulso", h, bc.nota(K["baixo"], rz - 12, z > .7), .7 * G["baixo"] * z * c, .9, pan=0, sol=.3)
                        if i % 2 == 1 and K["contra"]: por("pulso", h, bc.nota(K["contra"], alt[2] + 12), .24 * G["pulso"] * c, .4, pan=-.25, sol=.2)
                        if "darbuka" in K["perc"] and G.get("perc") and i % 8 in s["tambor"]: por("perc", h, bc.batida("darbuka", "*"), .26 * z * G["perc"], .7, pan=.22)
            if G.get("gota"):
                alt = [rz, rz + 7, rz + 12 + (ch[1] - ch[0]), rz + 7]
                for i, t in enumerate(grade(u, v, passo * 2)): por("pulso", t, bc.nota(K["gota"], alt[(i + s["semente"]) % 4], i == 0), .48 * G["gota"], 1.3, pan=(.12, -.1)[i % 2], sol=.5)
            if G.get("escada"):
                q8 = np.linspace(u, v, 9)[:-1]; esc = [m for m in range(tom + 14, tom - 20, -1) if (m - tom) % 12 in MENOR]; i0 = esc.index(min((m for m in esc if (m - tom) % 12 == 0), key=lambda m: abs(m - tom)))
                for i, t in enumerate(q8): n = esc[i0 + min(i, len(esc) - i0 - 1)]; por("pulso", t, bc.nota(K["gota"], n, True), .6 * G["escada"], 1.2, sol=.4); por("pulso", t, bc.nota(K["baixo"], n - 12), .4 * G["escada"], .8, sol=.3); por("notas", t, bc.nota(K["notas"], n + (12 if colo else 0)), .2 * G["escada"], 1.6, sol=.8)
        if G.get("motivo"): melodia("notas", K["notas"], a, b, seq, .26 * G["motivo"], 62 if K["notas"] != "glock" else 84, .8)
        if G.get("solo"): melodia("solo", K["solo"], a + .15, b, seq, .24 * G["solo"], {"cello_sus": 57, "trompa_sus": 58, "flauta": 74, "flauta_doce": 74, "flauta_tenor": 67, "oboe": 70, "trompete": 65}.get(K["solo"], 69), .55)
    # fecho: a musica pousa junto com a logo
    f = tempos["voz"] + .12; fg = {"maior": "I", "menor": "i", "aberto": "i"}[contrato.get("final", "maior")]; ch = ac(fg); du = T - f - 2.4; rz = tom - (12 if tom > 47 else 0); marcas.append(f)
    if not colo: bate(f, rz, .85)
    forte(f, rz + (12 if not colo else 0), .5, 4.5)
    for n in [rz, rz + 7] + vozes("leito", ch, 57, 2): por("leito", f, bc.nota(K["leito"], n), .36, du, ata=.25, sol=2.4)
    for n in vozes("alto", ch, 67, 2): por("leito", f, bc.nota(K["alto"], n), .19, du, ata=.6, sol=2.4)
    for i, n in enumerate((ch[2] + 12, ch[0] + 24, ch[1] + 24, ch[2] + 24)): por("notas", f + 1.2 + 1.25 * i, bc.nota(K["notas"], n), .24, 3.4, sol=1.2)
    for e in eventos:   # harpa pedida pelo motor: mesma hora, agora no tom do video
        if e["s"] == "harpa":
            m = 69 + 12 * np.log2((e.get("d") or 293.7) / 440); u = next((y for y in reversed(S) if y["a"] <= e["t"]), S[0]); g = ac(fg) if e["t"] >= f - .3 else ac(s["harmonia"][u["cena"]][-1]); n = min((z for z in range(int(m) - 6, int(m) + 7) if z % 12 in {c % 12 for c in g}), key=lambda z: abs(z - m)); por("notas", e["t"], bc.nota("harpa", n), .5 * e.get("g", .5), 3, sol=1)
    n = int(q["reverb_s"] * SR); ir = rg.normal(0, 1, (n, 2)) * np.exp(-np.arange(n) / SR * 6.8 / q["reverb_s"])[:, None]; ir[:int(.018 * SR)] = 0; ir = sos(sos(ir, 220, "high"), 5200, "low"); ir /= np.sqrt((ir ** 2).sum(0)); O = np.zeros((N, 2)); env = {"pulso": .15, "leito": .32, "notas": .24, "solo": .34, "perc": .16}
    for k, x in B.items():
        at = np.abs(x).max(1) > 1e-4
        if at[:int(tempos["voz"] * SR)].sum() < SR: g = 1.0 if np.any(at) else 0.0
        else: g = 10 ** ((q["niveis_db"][k] - rms(x[:int(tempos["voz"] * SR)][at[:int(tempos["voz"] * SR)]])) / 20)
        if g: x = x * min(g, 8); O += x + env[k] * np.stack([fftconvolve(x[:, c], ir[:, c])[:N] for c in (0, 1)], 1)
    O = sos(O, 38, "high")[:int(T * SR)]; v = O[:int(tempos["voz"] * SR)]; O = np.tanh(O / (np.sqrt((v ** 2).mean()) * 7)) * .7
    return O.astype("f4"), marcas, S


def assinatura(contrato): s = contrato["sorteio"]; return hashlib.sha256(json.dumps([contrato["quadro"], s["conjunto"], s["tom"], s["desenho"], s["motivo"], s["ritmo"], s["harmonia"]], sort_keys=True).encode()).hexdigest()[:16]
