"""Teste ISOLADO de voz (Gemini TTS, nivel gratuito, sem faturamento). Nao faz parte da producao.
Gera amostras curtas em pt-BR (voz Charon, 2 estilos de ritmo) e grava em out/ (WAV + relatorio.json). A chave vem so do ambiente
(GEMINI_API_KEY_VNC) e nunca e gravada. Politica: 1 tentativa por requisicao, no maximo 4 requisicoes, para ao primeiro 429/403."""
import base64, json, os, sys, urllib.error, urllib.request, wave
from pathlib import Path

OUT = Path("out")
MODELO = "gemini-3.8-flash-tts"
VOZ = "Charon"
TEXT = ("Durante quarenta dias, duas vezes por dia, um homem gritou de um lado do vale. De manhã. E de tarde. "
        "Do outro lado, um exército inteiro ouvia. E ninguém respondia. "
        "Os filisteus acamparam entre Socó e Azeca. Saul e Israel se alinharam no vale de Elá. Golias vinha de Gate.")
BASE = " Não leia estas instruções, leia apenas o texto a seguir.\n\n" + TEXT
PROMPTS = {
    "A_natural": "Narre em português do Brasil, com voz masculina grave e sóbria, em ritmo natural de documentário, sem pressa e sem arrastar." + BASE,
    "B_firme": "Narre em português do Brasil, voz masculina grave, sóbria, ritmo firme e contínuo de narrador de documentário, cerca de 150 palavras por minuto." + BASE,
}


def chamar(chave, prompt):
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{MODELO}:generateContent"
    corpo = {"contents": [{"parts": [{"text": prompt}]}],
             "generationConfig": {"responseModalities": ["AUDIO"],
                                  "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": VOZ}}}}}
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
    rel = {"modelo": MODELO, "voz": VOZ, "palavras_texto": len(TEXT.split()), "amostras": []}
    for nome, prompt in PROMPTS.items():
        st, d = chamar(chave, prompt)
        item = {"estilo": nome, "http": st, "erro": d.get("erro", "")}
        if st == 200:
            try:
                parte = d["candidates"][0]["content"]["parts"][0]["inlineData"]
                dados = base64.b64decode(parte["data"])
                arq = OUT / f"teste_{VOZ}_{nome}.wav"
                if dados[:4] == b"RIFF":
                    arq.write_bytes(dados)
                    with wave.open(str(arq), "rb") as w: seg = w.getnframes() / w.getframerate()
                else:
                    with wave.open(str(arq), "wb") as w:
                        w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000); w.writeframes(dados)
                    seg = len(dados) / 2 / 24000
                item.update({"arquivo": arq.name, "segundos": round(seg, 1), "mime": parte.get("mimeType")})
            except Exception as e:
                item["erro"] = "resposta sem audio: " + type(e).__name__
        rel["amostras"].append(item)
        if st in (429, 403): break
    (OUT / "relatorio.json").write_text(json.dumps(rel, ensure_ascii=False, indent=1), encoding="utf8")
    print(json.dumps(rel, ensure_ascii=False))
    return 0 if any(a.get("arquivo") for a in rel["amostras"]) else 1


if __name__ == "__main__":
    sys.exit(main())
