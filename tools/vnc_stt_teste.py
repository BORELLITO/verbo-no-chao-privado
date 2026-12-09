"""Conferencia gratuita de audio (faster-whisper no Actions). Transcreve out/*.wav e out/*.mp3 -> out/transcricoes.json."""
import glob, json, subprocess
import numpy as np
from faster_whisper import WhisperModel

def carregar(f):
    b = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", f, "-f", "f32le", "-ac", "1", "-ar", "16000", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(b, dtype=np.float32)

m = WhisperModel("small", device="cpu", compute_type="int8")
res = {}
for f in sorted(glob.glob("out/*.wav") + glob.glob("out/*.mp3")):
    a = carregar(f)
    seg, info = m.transcribe(a, language="pt", vad_filter=False)
    res[f] = {"texto": " ".join(s.text.strip() for s in seg), "dur": round(len(a) / 16000, 1)}
json.dump(res, open("out/transcricoes.json", "w", encoding="utf8"), ensure_ascii=False, indent=1)
