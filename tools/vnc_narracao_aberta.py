"""Narracao completa com voz aberta (Chatterbox Multilingual, MIT, CPU), SEM cota e SEM chave.
Clona o timbre de uma referencia (trecho do estilo aprovado), gera frase a frase, confere cada frase com Whisper
(ate N tentativas, fica com a melhor) e monta pausas humanas. Le tools/narracao_aberta.json. Grava out/narr_<cena>.wav
e out/relatorio_narracao.json. Retoma: pula cenas que ja existem em /tmp/prev/out. Para sozinho no limite de tempo."""
import json, os, random, re, time, traceback, unicodedata, difflib, wave
from pathlib import Path
import numpy as np

T0 = time.time()
CFG = json.loads((Path(__file__).parent / "narracao_aberta.json").read_text(encoding="utf8"))
OUT = Path("out"); OUT.mkdir(exist_ok=True)
PREV = Path("/tmp/prev/out")
LIMITE = CFG.get("limite_s", 4.5 * 3600)


def norm(s):
    s = unicodedata.normalize("NFD", s.lower()); s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return re.findall(r"[a-z]+", s)


def sim(a, b):
    return difflib.SequenceMatcher(None, norm(a), norm(b), autojunk=False).ratio()


def frases(par):
    out = []
    for s in re.split(r"(?<=[.!?])\s+", par.strip()):
        if not s: continue
        if len(s.split()) > 38:
            partes = re.split(r"(?<=[,;:])\s+", s); cur = ""
            for p in partes:
                if cur and len((cur + " " + p).split()) > 30: out.append(cur); cur = p
                else: cur = (cur + " " + p).strip()
            if cur: out.append(cur)
        else: out.append(s)
    return out


def main():
    import torch, soundfile as sf
    orig = torch.load
    def pl(*a, **k):
        k.setdefault("map_location", torch.device("cpu")); return orig(*a, **k)
    torch.load = pl
    from chatterbox.mtl_tts import ChatterboxMultilingualTTS
    from faster_whisper import WhisperModel
    m = ChatterboxMultilingualTTS.from_pretrained(device="cpu")
    wh = WhisperModel("small", device="cpu", compute_type="int8")
    sr = m.sr
    rel = []
    ref = CFG["referencia"]
    for cena in CFG["cenas"]:
        if time.time() - T0 > LIMITE:
            rel.append({"cena": cena["id"], "adiada": "limite de tempo"}); continue
        if (PREV / f"narr_{cena['id']}.wav").exists():
            rel.append({"cena": cena["id"], "pulada": "ja existe"}); continue
        pedacos, detalhes = [], []
        for pi, par in enumerate(cena["paragrafos"]):
            if pi: pedacos.append(np.zeros(int(sr * random.uniform(0.75, 0.95)), dtype="float32"))
            for fr in frases(par):
                melhor = None
                for tent in range(CFG.get("tentativas", 3)):
                    torch.manual_seed(1000 + tent * 17 + len(fr))
                    try:
                        w = m.generate(fr, language_id="pt", audio_prompt_path=ref,
                                       exaggeration=CFG.get("exaggeration", 0.55), cfg_weight=CFG.get("cfg", 0.3))
                        x = w.squeeze().cpu().numpy().astype("float32")
                    except Exception:
                        continue
                    n = len(fr.split()); dur = len(x) / sr
                    if dur > 0.8 * n + 3 or dur < 0.18 * n: sc = 0.0   # alucinacao ou corte
                    else:
                        seg, _ = wh.transcribe(np.interp(np.arange(0, len(x) / sr, 1 / 16000), np.arange(len(x)) / sr, x).astype("float32"), language="pt", vad_filter=False)
                        sc = sim(fr, " ".join(s.text for s in seg))
                    if melhor is None or sc > melhor[0]: melhor = (sc, x)
                    if sc >= 0.93: break
                if melhor is None: detalhes.append({"frase": fr, "erro": "sem audio"}); continue
                pedacos.append(melhor[1])
                curta = len(fr.split()) <= 4
                pausa = 0.8 if curta else random.uniform(0.4, 0.6)
                if fr.rstrip().endswith("?"): pausa += 0.15
                pedacos.append(np.zeros(int(sr * pausa), dtype="float32"))
                detalhes.append({"frase": fr[:70], "score": round(melhor[0], 2)})
        if pedacos:
            x = np.concatenate(pedacos)
            sf.write(str(OUT / f"narr_{cena['id']}.wav"), x, sr)
            sc = [d["score"] for d in detalhes if "score" in d]
            rel.append({"cena": cena["id"], "segundos": round(len(x) / sr, 1), "frases": len(detalhes),
                        "score_medio": round(sum(sc) / max(1, len(sc)), 3), "abaixo_085": [d for d in detalhes if d.get("score", 1) < 0.85]})
        (OUT / "relatorio_narracao.json").write_text(json.dumps(rel, ensure_ascii=False, indent=1), encoding="utf8")
    (OUT / "relatorio_narracao.json").write_text(json.dumps(rel, ensure_ascii=False, indent=1), encoding="utf8")
    print(json.dumps(rel, ensure_ascii=False)[:3000])


try:
    main()
except Exception:
    (OUT / "relatorio_narracao.json").write_text(json.dumps({"erro": traceback.format_exc()[-1500:]}), encoding="utf8")
    print(traceback.format_exc()[-800:])
