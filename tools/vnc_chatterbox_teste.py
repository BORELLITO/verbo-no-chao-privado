"""Teste ISOLADO de voz aberta (Chatterbox Multilingual, MIT, CPU) e Kokoro (Apache). Gratuito, sem chave.
Le tools/vozes_abertas_cenas.json: {referencia, textos:[{id,texto}], chatterbox:[{id,exaggeration,cfg}], kokoro:[{id,voz,speed}]}.
Grava out/cb_<id>_<texto>.wav e out/ko_<id>_<texto>.wav + out/relatorio_abertas.json. Nao publica nada."""
import json, os, sys, time, traceback
from pathlib import Path
CFG = json.loads((Path(__file__).parent / "vozes_abertas_cenas.json").read_text(encoding="utf8"))
OUT = Path("out"); OUT.mkdir(exist_ok=True)
rel = []

def salvar(nome, wav, sr):
    import soundfile as sf, numpy as np
    x = np.asarray(wav, dtype="float32").squeeze()
    sf.write(str(OUT / nome), x, sr)
    return round(len(x) / sr, 1)

if CFG.get("chatterbox"):
    try:
        import torch
        orig = torch.load
        def pl(*a, **k):
            k.setdefault("map_location", torch.device("cpu")); return orig(*a, **k)
        torch.load = pl
        from chatterbox.mtl_tts import ChatterboxMultilingualTTS
        m = ChatterboxMultilingualTTS.from_pretrained(device="cpu")
        for v in CFG["chatterbox"]:
            for t in CFG["textos"]:
                t0 = time.time()
                try:
                    partes = [p for p in t["texto"].split("\n") if p.strip()]
                    pedacos = []
                    for p in partes:
                        w = m.generate(p, language_id="pt", audio_prompt_path=CFG.get("referencia") or None,
                                       exaggeration=v["exaggeration"], cfg_weight=v["cfg"])
                        pedacos.append(w.squeeze().cpu().numpy())
                        pedacos.append(__import__("numpy").zeros(int(m.sr * 0.35), dtype="float32"))
                    import numpy as np
                    x = np.concatenate(pedacos)
                    seg = salvar(f"cb_{v['id']}_{t['id']}.wav", x, m.sr)
                    rel.append({"motor": "chatterbox", "voz": v["id"], "texto": t["id"], "segundos": seg, "tempo_geracao_s": round(time.time() - t0)})
                except Exception as e:
                    rel.append({"motor": "chatterbox", "voz": v["id"], "texto": t["id"], "erro": traceback.format_exc()[-500:]})
    except Exception:
        rel.append({"motor": "chatterbox", "erro_carga": traceback.format_exc()[-700:]})

if CFG.get("kokoro"):
    try:
        from kokoro import KPipeline
        import numpy as np
        pipe = KPipeline(lang_code="p", repo_id="hexgrad/Kokoro-82M")
        for v in CFG["kokoro"]:
            for t in CFG["textos"]:
                try:
                    partes = []
                    for _, _, a in pipe(t["texto"].replace("\n", " "), voice=v["voz"], speed=v.get("speed", 0.9)):
                        partes.append(np.asarray(a)); partes.append(np.zeros(int(24000 * 0.3), dtype="float32"))
                    seg = salvar(f"ko_{v['id']}_{t['id']}.wav", np.concatenate(partes), 24000)
                    rel.append({"motor": "kokoro", "voz": v["id"], "texto": t["id"], "segundos": seg})
                except Exception:
                    rel.append({"motor": "kokoro", "voz": v["id"], "texto": t["id"], "erro": traceback.format_exc()[-500:]})
    except Exception:
        rel.append({"motor": "kokoro", "erro_carga": traceback.format_exc()[-700:]})

(OUT / "relatorio_abertas.json").write_text(json.dumps(rel, ensure_ascii=False, indent=1), encoding="utf8")
print(json.dumps(rel, ensure_ascii=False)[:3000])
