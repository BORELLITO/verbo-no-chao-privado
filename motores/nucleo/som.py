"""Efeitos sonoros sintetizados, sem custo (excecao: canto do galo, em sons/). Recebe os eventos que o motor marcou e devolve um wav estereo."""
from pathlib import Path
import numpy as np
from scipy.signal import butter, sosfilt
SR = 48000


def _bp(x, a, b): return sosfilt(butter(2, [a, b], "band", fs=SR, output="sos"), x)
def _lp(x, a): return sosfilt(butter(2, a, fs=SR, output="sos"), x)


def _som(nome, d, r):
    if nome == "papel": n = int(.28 * SR); t = np.arange(n) / SR; return _bp(r.normal(0, 1, n), 250, 3800) * np.exp(-t * 38) * .9 + np.sin(2 * np.pi * 95 * t * np.exp(-t * 3)) * np.exp(-t * 24) * .8
    if nome == "caneta": d = d or .6; n = int(d * SR); t = np.arange(n) / SR; return _bp(r.normal(0, 1, n), 2200, 7200) * (.35 + .65 * np.abs(np.sin(t * 17 + np.sin(t * 5)))) * np.minimum(1, np.minimum(t * 30, (d - t) * 20))
    if nome in ("voo", "sopro"):
        n = int((d or .8) * SR); t = np.linspace(0, 1, n); x = r.normal(0, 1, n); a, b = (300, 2600) if nome == "voo" else (120, 1000); return (_bp(x, a, b * .5) * (1 - t) + _bp(x, a * 2, b) * t) * np.sin(np.pi * t ** 1.4) ** 2
    if nome == "grave": n = int(2.6 * SR); t = np.arange(n) / SR; return np.sin(2 * np.pi * (38 * t + 9 * (1 - np.exp(-t * 6)))) * np.exp(-t * 1.7) + _lp(r.normal(0, 1, n), 160) * np.exp(-t * 3) * 1.2
    if nome == "harpa":
        n = int(3 * SR); N = int(SR / (d or 293.7)); b = _lp(r.uniform(-1, 1, N), 5200); y = np.empty(n); y[:N] = b
        for i in range(N, n, N): m = min(N, n - i); p = y[i - N:i]; y[i:i + m] = (.5 * (p + np.roll(p, 1)) * .9965)[:m]
        return y
    if nome == "fogo": n = int((d or 5) * SR); c = np.zeros(n); ix = r.integers(0, n - 200, int(18 * (d or 5))); c[ix] = r.uniform(.2, 1, len(ix)); return _bp(np.convolve(c, np.exp(-np.arange(150) / 18))[:n], 1200, 6000)
    if nome == "galo":   # unico som gravado: licenca e credito em sons/LICENCAS.md
        import wave
        with wave.open(str(Path(__file__).parent / "sons" / "galo.wav"), "rb") as w: assert (w.getframerate(), w.getnchannels()) == (SR, 1); return np.frombuffer(w.readframes(-1), "<i2").astype(float) / 32768
    raise ValueError("som desconhecido: " + nome)


def sintetizar(eventos, dur, out):
    import wave
    r = np.random.default_rng(5); o = np.zeros((int(dur * SR) + SR, 2))
    for e in eventos:
        t = max(0., e["t"]); x = _som(e["s"], e.get("d"), r) * e.get("g", 1); i = int(t * SR); x = x[:len(o) - i]; p = e.get("p", 0)
        o[i:i + len(x), 0] += x * (1 - max(0, p)); o[i:i + len(x), 1] += x * (1 + min(0, p))
    o = np.clip(o[:int(dur * SR)] * .55, -.9, .9)
    with wave.open(str(out), "wb") as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((o * 32767).astype("<i2").tobytes())
