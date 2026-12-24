"""Prancha comparativa: a MESMA cena e a MESMA capa em todas as cores, com o material real do episodio.
  python tools/vnc_cores_prancha.py <EP do FORA> <instante em segundos> <pasta das obras> <saida.jpg>
Prova que a cor chega ao quadro renderizado: mede o fundo de cada quadro e compara com o catalogo."""
import copy, io, json, sys, tempfile
from pathlib import Path
R = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(R))


def prancha(ep, t, obras, saida):
    import numpy as np
    from PIL import Image, ImageDraw, ImageFont
    from motores.nucleo import arte as A, render as M
    from tools import vnc_cores as C
    from tools.vnc_motor_previa import tempos
    p = json.loads((R / f"contracts/arte_{ep}.json").read_text(encoding="utf8")); cfg = json.loads((R / f"episodes/{ep}.json").read_text(encoding="utf8")); tp = tempos(ep); d = C.direcao(); ob = lambda i: Path(obras) / f"{i}.jpg"
    orig, memo = A.mascara, {}
    def mascara(im, *a, **k):   # o recorte nao depende da cor: calcula uma vez
        c = (im.shape, int(im[::97, ::97].sum()), str(a), str(k))
        if c not in memo: memo[c] = orig(im, *a, **k)
        return memo[c].copy()
    A.mascara = mascara; W, H = 270, 480; cores = list(d["cores"]); S = Image.new("RGB", (4 * (2 * W + 26), 3 * (H + 66)), (18, 18, 20)); g = ImageDraw.Draw(S); f = ImageFont.truetype(str(R / "assets/fonts/AtkinsonHyperlegibleNext-Bold.ttf"), 26); res = []
    for i, k in enumerate(cores):
        q = {**copy.deepcopy(p), "paleta": k}; dr = Path(tempfile.mkdtemp()); m = M.montar(q, ob, dr); pg = M.Pagina(dr, m, tp); im = Image.open(io.BytesIO(pg.foto(t, logo=True))).convert("RGB"); av = pg.limites(tp); pg.fim(); cp, er = M.capa(q, cfg, ob)
        a = np.asarray(cp)[1700:1900, 40:1040].reshape(-1, 3); med = tuple(int(x) for x in np.median(a, axis=0)); alvo = C.paletas()[k]; res.append({"cor": k, "alvo": C.hexa(alvo), "medido_na_capa": C.hexa(med), "distancia": round(C.distancia(med, alvo), 1), "avisos": av + er})
        x, y = i % 4 * (2 * W + 26) + 8, i // 4 * (H + 66) + 50; S.paste(im.resize((W, H), Image.LANCZOS), (x, y)); S.paste(cp.resize((W, H), Image.LANCZOS), (x + W + 4, y)); g.text((x, y - 40), f"{d['cores'][k]['nome']}  {C.hexa(alvo)}", font=f, fill=(240, 236, 228)); print(res[-1], flush=True)
    A.mascara = orig; S.save(saida, quality=90); return res


if __name__ == "__main__":
    if len(sys.argv) != 5: sys.exit(__doc__)
    r = prancha(sys.argv[1], float(sys.argv[2]), sys.argv[3], sys.argv[4]); print("VNC_PRANCHA", json.dumps(r, ensure_ascii=False)); sys.exit(any(x["avisos"] for x in r))
