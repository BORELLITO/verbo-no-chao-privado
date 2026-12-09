"""Conferencia gratuita de audio (faster-whisper no Actions). Transcreve out/*.wav -> out/transcricoes.json."""
import glob, json, wave
import numpy as np
from faster_whisper import WhisperModel

def carregar(f):
    with wave.open(f, "rb") as w:
        sr, n, ch = w.getframerate(), w.getnframes(), w.getnchannels()
        x = np.frombuffer(w.readframes(n), dtype=np.int16).astype(np.float32) / 32768.0
    if ch > 1: x = x.reshape(-1, ch).mean(axis=1)
    if sr != 16000:
        t = np.arange(0, len(x) / sr, 1 / 16000)
        x = np.interp(t, np.arange(len(x)) / sr, x).astype(np.float32)
    return x

m = WhisperModel("small", device="cpu", compute_type="int8")
res = {}
for f in sorted(glob.glob("out/*.wav")):
    a = carregar(f)
    seg, info = m.transcribe(a, language="pt", vad_filter=False)
    res[f] = {"texto": " ".join(s.text.strip() for s in seg), "dur": round(len(a) / 16000, 1)}
json.dump(res, open("out/transcricoes.json", "w", encoding="utf8"), ensure_ascii=False, indent=1)
