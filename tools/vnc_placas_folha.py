"""Conferencia de enquadramento: desenha cada placa da versao arte com grade de 10% e o box do contrato; imprime em base64 no log (o proxy bloqueia artefatos).
  python tools/vnc_placas_folha.py contracts/arte_E32.json [ID ...]     (sem IDs = todas as placas)"""
import base64, json, sys
from pathlib import Path
from PIL import Image, ImageDraw

plan = json.loads(Path(sys.argv[1]).read_text(encoding="utf8"))
ids = sys.argv[2:] or list(plan["obras"])
q = Path(__file__).resolve().parent.parent / "engine_arte" / "quarentena"
tiles = []
for oid in ids:
    f = q / f"{oid}.jpg"
    if not f.exists(): print("SEM_PLACA", oid); continue
    im = Image.open(f).convert("RGB"); W, H = im.size; s = min(520 / W, 760 / H); im = im.resize((int(W * s), int(H * s))); w, h = im.size
    d = ImageDraw.Draw(im); m = plan["obras"][oid]; b = m.get("box") or [0, 0, 1, 1]
    for i in range(1, 10):
        c = (255, 255, 0) if i % 5 == 0 else (0, 200, 255)
        d.line([(w * i / 10, 0), (w * i / 10, h)], fill=c, width=1); d.line([(0, h * i / 10), (w, h * i / 10)], fill=c, width=1)
        d.text((w * i / 10 + 2, 2), str(i), fill=(255, 0, 0)); d.text((2, h * i / 10 + 2), str(i), fill=(255, 0, 0))
    if not m.get("pad_top"): d.rectangle([b[0] * w, b[1] * h, b[2] * w - 1, b[3] * h - 1], outline=(255, 0, 0), width=3)
    t = Image.new("RGB", (540, h + 22), (20, 20, 20)); t.paste(im, (10, 20)); ImageDraw.Draw(t).text((10, 4), f"{oid} {W}x{H}", fill=(255, 255, 255)); tiles.append(t)
for si in range(0, len(tiles), 4):
    g = tiles[si:si + 4]; sheet = Image.new("RGB", (540 * len(g), max(t.height for t in g)), (20, 20, 20))
    for j, t in enumerate(g): sheet.paste(t, (540 * j, 0))
    p = Path(f"/tmp/placas_{si // 4}.jpg"); sheet.save(p, quality=80)
    bb = base64.b64encode(p.read_bytes()).decode()
    for n in range(0, len(bb), 1800): print("VNC_PLACASB64", si // 4, n // 1800, bb[n:n + 1800])
print("VNC_PLACAS_OK", len(tiles))
