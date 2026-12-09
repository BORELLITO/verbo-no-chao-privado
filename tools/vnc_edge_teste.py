"""Teste isolado de voz Edge TTS (gratuito, sem chave). Le tools/edge_teste_cenas.json e grava out/edge_<id>.mp3."""
import asyncio, json, os, sys
import edge_tts

async def main():
    cenas = json.load(open("tools/edge_teste_cenas.json", encoding="utf8"))
    os.makedirs("out", exist_ok=True)
    rel = []
    for c in cenas:
        try:
            com = edge_tts.Communicate(c["texto"], c.get("voz", "pt-BR-AntonioNeural"), rate=c.get("rate", "-10%"), pitch=c.get("pitch", "+0Hz"))
            arq = f"out/edge_{c['id']}.mp3"
            await com.save(arq)
            rel.append({"id": c["id"], "arquivo": arq, "ok": True})
        except Exception as e:
            rel.append({"id": c["id"], "ok": False, "erro": str(e)[:300]})
    json.dump(rel, open("out/edge_relatorio.json", "w", encoding="utf8"), ensure_ascii=False, indent=1)

asyncio.run(main())
