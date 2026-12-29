"""Previa de um episodio no motor novo: quadros parados das 12 cenas + placas das pinturas originais, no log. Nao gera voz nem video.
  python tools/vnc_motor_previa.py <EP>   (precisa de contracts/tempos_<EP>.json, gravado por um build anterior, ou usa tempo estimado pelo texto)"""
import base64, io, json, subprocess, sys
from pathlib import Path
R = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(R))


def tempos(ep):
    f = R / f"contracts/tempos_{ep}.json"
    if f.exists(): return json.loads(f.read_text(encoding="utf8"))
    from agents.e01_v2_caption_pipeline import make_cues
    from motores.nucleo.render import tempos_de
    ws, sc, t = [], [], 0.0   # sem voz ainda: 0,36 s por palavra e 0,4 s de pausa entre cenas (so para ver a composicao)
    for s in json.loads((R / f"episodes/{ep}.json").read_text(encoding="utf8"))["scenes"]:
        a = t
        for w in s["text"].split(): ws.append({"text": w, "start": round(t, 2), "end": round(t + .34, 2), "block": s["id"], "scene": s["id"]}); t += .36
        t += .4; sc.append({"id": s["id"], "start_seconds": round(a, 2), "end_seconds": round(t, 2)})
    return tempos_de(ws, sc, make_cues(ws, t), t)


def emitir(im, k):
    b = io.BytesIO(); im.convert("RGB").save(b, "JPEG", quality=84); s = base64.b64encode(b.getvalue()).decode()
    for n in range(0, len(s), 1800): print("VNC_PLACASB64", k, n // 1800, s[n:n + 1800])


if __name__ == "__main__":
    from PIL import Image, ImageDraw
    from agents.vnc_arte import obras_do_motor
    from motores.nucleo import render as M
    ep = sys.argv[1]; p = json.loads((R / f"contracts/arte_{ep}.json").read_text(encoding="utf8")); q = R / "engine_arte/quarentena"; Image.MAX_IMAGE_PIXELS = None
    us = obras_do_motor(p); S = Image.new("RGB", (6 * 330, -(-len(us) // 6) * 370), "white"); d = ImageDraw.Draw(S)
    for i, o in enumerate(us):   # pintura inteira com grade de 10%, para escolher caixa e recorte
        im = Image.open(q / f"{o}.jpg").convert("RGB"); im.thumbnail((320, 340)); g = ImageDraw.Draw(im)
        for k in range(1, 10): c = (255, 60, 60) if k == 5 else (255, 230, 0); g.line([(im.width * k // 10, 0), (im.width * k // 10, im.height)], fill=c); g.line([(0, im.height * k // 10), (im.width, im.height * k // 10)], fill=c)
        x, y = i % 6 * 330, i // 6 * 370; S.paste(im, (x, y)); d.text((x + 4, y + 346), o, fill="black")
    emitir(S, 0); f = Path("/tmp/previa.jpg"); M.previa(p, tempos(ep), lambda i: q / f"{i}.jpg", f); emitir(Image.open(f), 1)
    rec = [s for s, c in p["cenas"].items() if c.get("perto") or c.get("tipo") == "figura" or c.get("frente")]   # recortes ampliados: borda ruim nao aparece no quadro pequeno
    if rec:
        tp = tempos(ep); ts = [c["ini"] + (c["fim"] - c["ini"]) * .55 for c in tp["cenas"] if c["id"] in rec]; g = Path("/tmp/recortes.jpg"); M.previa(p, tp, lambda i: q / f"{i}.jpg", g, ts, larg=432, avisar=False); emitir(Image.open(g), 3)
    if "S01b" in p["cenas"]:   # abertura com segunda imagem: tira dos primeiros segundos, onde a maioria sai
        g = Path("/tmp/abertura.jpg"); M.previa(p, tempos(ep), lambda i: q / f"{i}.jpg", g, [.01, .35, .7, 1, 1.25, 1.5, 1.7, 1.9, 2.1, 2.4, 2.7, 3, 3.2, 3.4, 3.6, 3.8, 4, 4.4], avisar=False); emitir(Image.open(g), 4)
    if M.tem_capa(p):   # capa junto na previa: evita uma rodada so para ela
        c, er = M.capa(p, json.loads((R / f"episodes/{ep}.json").read_text(encoding="utf8")), lambda i: q / f"{i}.jpg"); c.convert("RGB").save("/tmp/previa_capa.jpg", quality=88); emitir(c.resize((540, 960)), 2); print("VNC_MOTOR_CAPA", er or "OK")
    print("VNC_MOTOR_PREVIA_OK", ep, p["motor"])
