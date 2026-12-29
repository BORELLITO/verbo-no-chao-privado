"""Encurta so o silencio entre frases quando a voz unica passa do tempo do video. Nao gera voz, nao gasta credito, nao toca na fala.
Uso: python tools/vnc_pausas.py <EP> [--teto 62.2]   (parte sempre da voz original, guardada no historico do git; mostra a duracao antes e depois)
Tenta 0,60 / 0,54 / 0,48 / 0,42 / 0,38 s de pausa maxima e fica com a primeira que cabe. Se nem 0,38 s couber, nao grava nada: o texto esta longo."""
import argparse, hashlib, json, re, subprocess, sys
from pathlib import Path
import numpy as np
R = Path(__file__).resolve().parents[1]; SR = 44100; DEGRAUS = (.60, .54, .48, .42, .38); F = int(.012 * SR)


def ler_som(f): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", str(f), "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True, check=True).stdout, np.float32)


def silencios(f):
    t = subprocess.run(["ffmpeg", "-i", str(f), "-af", "silencedetect=-38dB:0.35", "-f", "null", "-"], capture_output=True, text=True, check=True).stderr
    return list(zip(*([float(v) for v in re.findall(rf"silence_{k}: (-?[\d.]+)", t)] for k in ("start", "end"))))


def encurtar(x, sil, mx):
    """Tira o miolo de cada pausa maior que mx, com emenda de 12 ms. O silencio do fim fica como esta."""
    x = x.copy(); partes = []; p = 0
    for s, e in sil:
        if e - s <= mx or e > len(x) / SR - .1: continue
        m, c = (s + e) / 2, (e - s - mx) / 2; i, j = int((m - c) * SR), int((m + c) * SR)
        seg = x[p:i + F].copy(); seg[-F:] *= np.linspace(1, 0, F); partes.append(seg); p = j; x[p:p + F] *= np.linspace(0, 1, F)
    partes.append(x[p:]); y = np.zeros(sum(map(len, partes)) - F * (len(partes) - 1), np.float32); k = 0
    for q in partes: y[k:k + len(q)] += q; k += len(q) - F
    return y


def main(ep, teto=62.2, root=R):
    a, j = root / f"assets/voice/{ep}.mp3", root / f"episodes/{ep}.json"; d = json.loads(j.read_text(encoding="utf8"))
    if "encurtadas" in (d.get("audio_nota") or ""): print("VNC_PAUSAS ja encurtada: restaure a voz original do git antes de repetir"); return 1
    if hashlib.sha256(a.read_bytes()).hexdigest() != d.get("audio_sha256"): print("VNC_PAUSAS a voz do arquivo nao e a do cadastro: nada foi mudado"); return 1
    x, sil = ler_som(a), silencios(a)
    if len(x) / SR <= teto: print(f"VNC_PAUSAS nao precisa: {len(x) / SR:.2f} s"); return 0
    for mx in DEGRAUS:
        y = encurtar(x, sil, mx)
        if len(y) / SR <= teto: break
    else: print(f"VNC_PAUSAS nem com 0,38 s cabe ({len(y) / SR:.2f} s): nada foi mudado; o texto esta longo"); return 1
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ac", "1", "-ar", str(SR), "-i", "-", "-b:a", "192k", str(a)], input=y.tobytes(), check=True)
    d.update(audio_sha256=hashlib.sha256(a.read_bytes()).hexdigest(), audio_nota=f"Voz unica; pausas acima de {mx}s encurtadas localmente, fala intacta")
    j.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf8"); print(f"VNC_PAUSAS {len(x) / SR:.2f} -> {len(y) / SR:.2f} s (pausa maxima {mx} s)"); return 0


if __name__ == "__main__":
    q = argparse.ArgumentParser(); q.add_argument("ep"); q.add_argument("--teto", type=float, default=62.2); z = q.parse_args(); sys.exit(main(z.ep, z.teto))
