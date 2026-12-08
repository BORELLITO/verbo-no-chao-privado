"""Teste ISOLADO de voz (Gemini TTS, nivel gratuito, sem faturamento). Nao faz parte da producao.
Gera 3 amostras curtas em pt-BR e grava em out/ (WAV + relatorio.json). A chave vem so do ambiente (GEMINI_API_KEY_VNC) e nunca e gravada.
Politica: 1 tentativa por requisicao, no maximo 6 requisicoes, para ao primeiro 429/403."""
import base64, json, os, sys, urllib.error, urllib.request, wave
from pathlib import Path

OUT = Path("out")
MODELS = ["gemini-3.8-flash-tts", "gemini-3.1-flash-tts-preview", "gemini-2.5-flash-preview-tts"]
VOICES = ["Charon", "Orus", "Sadaltager"]
TEXT = ("Durante quarenta dias, duas vezes por dia, um homem gritou de um lado do vale. De manhã. E de tarde. "
        "Do outro lado, um exército inteiro ouvia. E ninguém respondia. "
        "Os filisteus acamparam entre Socó e Azeca. Saul e Israel se alinharam no vale de Elá. Golias vinha de Gate.")
PROMPT = ("Narre em português do Brasil, com voz masculina grave, sóbria e calma, ritmo pausado, como um documentário bíblico respeitoso. "
          "Não leia estas instruções, leia apenas o texto a seguir.\n\n" + TEXT)


def chamar(chave, modelo, voz):
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{modelo}:generateContent"
    corpo = {"contents": [{"parts": [{"text": PROMPT}]}],
             "generationConfig": {"responseModalities": ["AUDIO"],
                                  "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": voz}}}}}
    req = urllib.request.Request(url, data=json.dumps(corpo).encode(), method="POST",
                                 headers={"Content-Type": "application/json", "x-goog-api-key": chave})
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            return r.status, json.loads(r.read())
    except urllib.error.HTTPError as e:
        try: msg = json.loads(e.read()).get("error", {}).get("message", "")[:240]
        except Exception: msg = ""
        return e.code, {"erro": msg}
    except Exception as e:
        return 0, {"erro": type(e).__name__}


def main():
    chave = os.environ.get("GEMINI_API_KEY_VNC", "")
    if not chave: print("SEM_CHAVE"); return 2
    OUT.mkdir(exist_ok=True)
    rel = {"tentativas": [], "amostras": []}
    n = 0
    modelo_ok = None
    for modelo in MODELS:
        if n >= 6: break
        n += 1
        st, d = chamar(chave, modelo, VOICES[0])
        rel["tentativas"].append({"modelo": modelo, "voz": VOICES[0], "http": st, "erro": d.get("erro", "")})
        if st == 200:
            modelo_ok = modelo; resp = {VOICES[0]: d}; break
        if st in (429, 403): break
    if modelo_ok:
        for voz in VOICES[1:]:
            if n >= 6: break
            n += 1
            st, d = chamar(chave, modelo_ok, voz)
            rel["tentativas"].append({"modelo": modelo_ok, "voz": voz, "http": st, "erro": d.get("erro", "")})
            if st == 200: resp[voz] = d
            elif st in (429, 403): break
        for voz, d in resp.items():
            try:
                parte = d["candidates"][0]["content"]["parts"][0]["inlineData"]
                pcm = base64.b64decode(parte["data"])
            except Exception:
                rel["amostras"].append({"voz": voz, "ok": False}); continue
            nome = OUT / f"teste_{modelo_ok}_{voz}.wav"
            with wave.open(str(nome), "wb") as w:
                w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000); w.writeframes(pcm)
            rel["amostras"].append({"voz": voz, "ok": True, "arquivo": nome.name, "segundos": round(len(pcm) / 2 / 24000, 1), "mime": parte.get("mimeType")})
    rel["modelo_ok"] = modelo_ok
    (OUT / "relatorio.json").write_text(json.dumps(rel, ensure_ascii=False, indent=1), encoding="utf8")
    print(json.dumps(rel, ensure_ascii=False))
    return 0 if modelo_ok else 1


if __name__ == "__main__":
    sys.exit(main())
