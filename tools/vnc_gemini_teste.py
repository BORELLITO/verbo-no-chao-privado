"""Teste ISOLADO de voz (Gemini TTS, nivel gratuito, sem faturamento). Nao faz parte da producao.
Gera 3 cenas do roteiro (voz Charon, direcao por cena) e grava em out/ (WAV + relatorio.json). A chave vem so do ambiente
(GEMINI_API_KEY_VNC) e nunca e gravada. Politica: 1 tentativa por requisicao, no maximo 6 requisicoes, para ao primeiro 429/403."""
import base64, json, os, sys, time, urllib.error, urllib.request, wave
from pathlib import Path

OUT = Path("out")
MODELO = "gemini-3.8-flash-tts"
VOZ = "Charon"
CENAS = json.loads((Path(__file__).parent / "gemini_teste_cenas.json").read_text(encoding="utf8"))


def chamar(chave, prompt, modelo=MODELO):
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{modelo}:generateContent"
    corpo = {"contents": [{"parts": [{"text": prompt}]}],
             "generationConfig": {"responseModalities": ["AUDIO"],
                                  "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": VOZ}}}}}
    req = urllib.request.Request(url, data=json.dumps(corpo).encode(), method="POST",
                                 headers={"Content-Type": "application/json", "x-goog-api-key": chave})
    try:
        with urllib.request.urlopen(req, timeout=300) as r:
            return r.status, json.loads(r.read())
    except urllib.error.HTTPError as e:
        try: msg = json.loads(e.read()).get("error", {}).get("message", "")[:900]
        except Exception: msg = ""
        return e.code, {"erro": msg}
    except Exception as e:
        return 0, {"erro": type(e).__name__}


def main():
    chave = os.environ.get("GEMINI_API_KEY_VNC", "")
    if not chave: print("SEM_CHAVE"); return 2
    OUT.mkdir(exist_ok=True)
    rel = {"modelo": MODELO, "voz": VOZ, "amostras": []}
    for k, c in enumerate(CENAS):
        if k: time.sleep(30)
        prompt = c.get("prompt") or (c["direcao"] + " Não leia estas instruções, leia apenas o texto a seguir.\n\n" + c["texto"])
        mod = c.get("modelo", MODELO)
        st, d = chamar(chave, prompt, mod)
        if st == 429 and c.get("modelo_alt"):
            time.sleep(5); mod = c["modelo_alt"]; st, d = chamar(chave, prompt, mod)
        item = {"cena": c["id"], "modelo": mod, "palavras": c["palavras"], "http": st, "erro": d.get("erro", "")}
        if st == 200:
            try:
                parte = d["candidates"][0]["content"]["parts"][0]["inlineData"]
                dados = base64.b64decode(parte["data"])
                arq = OUT / f"teste_{VOZ}_{c['id']}.wav"
                if dados[:4] == b"RIFF":
                    arq.write_bytes(dados)
                    with wave.open(str(arq), "rb") as w: seg = w.getnframes() / w.getframerate()
                else:
                    with wave.open(str(arq), "wb") as w:
                        w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000); w.writeframes(dados)
                    seg = len(dados) / 2 / 24000
                item.update({"arquivo": arq.name, "segundos": round(seg, 1), "palavras_por_min": round(c["palavras"] / seg * 60)})
            except Exception as e:
                try: fr = d["candidates"][0].get("finishReason", "")
                except Exception: fr = "?"
                item["erro"] = "resposta sem audio: " + type(e).__name__ + " finishReason=" + str(fr) + " feedback=" + json.dumps(d.get("promptFeedback", ""), ensure_ascii=False)[:200]
        rel["amostras"].append(item)
        if st in (429, 403): break
    (OUT / "relatorio.json").write_text(json.dumps(rel, ensure_ascii=False, indent=1), encoding="utf8")
    print(json.dumps(rel, ensure_ascii=False))
    return 0 if any(a.get("arquivo") for a in rel["amostras"]) else 1


if __name__ == "__main__":
    sys.exit(main())
