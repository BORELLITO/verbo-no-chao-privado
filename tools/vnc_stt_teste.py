"""Conferencia gratuita de audio (faster-whisper no Actions). Transcreve out/*.wav e out/*.mp3 -> out/transcricoes.json."""
import glob, json
from faster_whisper import WhisperModel
m = WhisperModel("small", device="cpu", compute_type="int8")
res = {}
for f in sorted(glob.glob("out/*.wav") + glob.glob("out/*.mp3")):
    seg, info = m.transcribe(f, language="pt", vad_filter=False)
    res[f] = {"texto": " ".join(s.text.strip() for s in seg), "dur": round(info.duration, 1)}
json.dump(res, open("out/transcricoes.json", "w", encoding="utf8"), ensure_ascii=False, indent=1)
