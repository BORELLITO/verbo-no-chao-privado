"""Teste ISOLADO: Gemini 3.8 TTS pela API Interactions, com o estilo em speech_metadata.style (nunca no texto falado).
Le tools/gemini_estilo_cenas.json (lista de {id, modelo, texto, style, voz}) e grava out/estilo_<id>.wav + out/relatorio_estilo.json.
Chave so do ambiente (GEMINI_API_KEY_VNC). 1 tentativa por cena, para no primeiro 429/403."""
import base64, json, os, time, urllib.error, urllib.request, wave
from pathlib import Path

OUT = Path("out")
CENAS = json.loads((Path(__file__).parent / __import__("os").environ.get("VNC_CENAS","gemini_estilo_cenas.json")).read_text(encoding="utf8"))


def chamar(chave, c):
    corpo = {"model": c["modelo"],
             "input": [{"type": "user_input", "content": [{"type": "text", "text": c["texto"],
                        "annotations": [{"type": "speech_metadata", "style": c["style"]}]}]}],
             "response_format": {"type": "audio"},
             "generation_config": {"speech_config": [{"voice": c.get("voz", "Charon")}]}}
    req = urllib.request.Request("https://generativelanguage.googleapis.com/v1beta/interactions",
                                 data=json.dumps(corpo).encode(), method="POST",
                                 headers={"Content-Type": "application/json", "x-goog-api-key": chave})
    try:
        with urllib.request.urlopen(req, timeout=300) as r:
            return r.status, json.loads(r.read())
    except urllib.error.HTTPError as e:
        try: msg = json.loads(e.read()).get("error", {}).get("message", "")[:700]
        except Exception: msg = ""
        return e.code, {"erro": msg}
    except Exception as e:
        return 0, {"erro": type(e).__name__}


def achar_audio(o):
    """Procura recursivamente o maior texto base64 sob uma chave 'data'."""
    melhor = None
    if isinstance(o, dict):
        for k, v in o.items():
            if k == "data" and isinstance(v, str) and len(v) > 2000:
                if melhor is None or len(v) > len(melhor): melhor = v
            else:
                r = achar_audio(v)
                if r and (melhor is None or len(r) > len(melhor)): melhor = r
    elif isinstance(o, list):
        for v in o:
            r = achar_audio(v)
            if r and (melhor is None or len(r) > len(melhor)): melhor = r
    return melhor


def forma(o, n=0):
    if n > 4: return "..."
    if isinstance(o, dict): return {k: ("<b64>" if k == "data" and isinstance(v, str) and len(v) > 200 else forma(v, n + 1)) for k, v in o.items()}
    if isinstance(o, list): return [forma(v, n + 1) for v in o[:3]]
    return o if not isinstance(o, str) else o[:80]


def main():
    chave = os.environ.get("GEMINI_API_KEY_VNC", "")
    if not chave or not CENAS: print("nada a fazer"); return 0
    OUT.mkdir(exist_ok=True)
    rel = []
    ant = Path("/tmp/prev/out")
    feitas = 0
    for k, c in enumerate(CENAS):
        if (ant / f"estilo_{c['id']}.wav").exists():
            rel.append({"cena": c["id"], "pulada": "ja existe na branch"}); continue
        if feitas: time.sleep(30)
        feitas += 1
        st, d = chamar(chave, c)
        item = {"cena": c["id"], "modelo": c["modelo"], "http": st, "erro": d.get("erro", "")}
        if st == 200:
            b64 = achar_audio(d)
            if not b64:
                item["erro"] = "sem audio; forma=" + json.dumps(forma(d), ensure_ascii=False)[:600]
            else:
                dados = base64.b64decode(b64)
                arq = OUT / f"estilo_{c['id']}.wav"
                if dados[:4] == b"RIFF":
                    arq.write_bytes(dados)
                    with wave.open(str(arq), "rb") as w: seg = w.getnframes() / w.getframerate()
                else:
                    with wave.open(str(arq), "wb") as w:
                        w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000); w.writeframes(dados)
                    seg = len(dados) / 2 / 24000
                item.update({"arquivo": arq.name, "segundos": round(seg, 1)})
        rel.append(item)
        if st in (429, 403): break
    (OUT / "relatorio_estilo.json").write_text(json.dumps(rel, ensure_ascii=False, indent=1), encoding="utf8")
    print(json.dumps(rel, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
