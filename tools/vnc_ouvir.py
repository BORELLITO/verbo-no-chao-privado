"""Escuta independente do VIDEO FINAL por maquina: transcreve a mistura pronta (voz + trilha + efeitos) e compara com o roteiro e com a legenda.
  python tools/vnc_ouvir.py <EP> <video.mp4> <legenda.srt>
Pega o que a conferencia de formato nao ve: fala omitida ou encoberta pela trilha e legenda fora do tempo. A montagem mede a voz sozinha; aqui e o arquivo que vai ao ar.
Transcricao nao prova timbre, emocao nem beleza do som: isso continua sendo de quem assiste. Sem credito: Whisper aberto, no GitHub."""
import json, statistics, sys
from pathlib import Path
R = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(R))
OMITIDAS_SEGUIDAS, COBERTURA, DESVIO_MEDIANO, DESVIO_LEGENDA, LEGENDAS_FORA = 4, .88, .35, .7, .15


def avaliar(palavras, legendas):
    """palavras: roteiro com tempo ouvido (start None = nao ouvida). legendas: [(ini, fim, [linhas])]. -> (erros, medidas)"""
    from agents.e01_v2_caption_pipeline import norm
    er = []; n = len(palavras); ok = [w for w in palavras if w["start"] is not None]; cob = len(ok) / max(1, n); seq = []; maior = []
    for w in palavras + [{"start": 0}]:
        if w["start"] is None: seq.append(w)
        else: maior = max(maior, seq, key=len); seq = []
    if len(maior) >= OMITIDAS_SEGUIDAS: er.append(f"fala omitida ou encoberta em {maior[0]['scene']}: \"{' '.join(w['text'] for w in maior)}\"")
    if cob < COBERTURA: er.append(f"so {cob:.0%} do roteiro foi ouvido no video final (minimo {COBERTURA:.0%})")
    k, ds = 0, []; txt = [norm(w["text"]) for w in palavras]
    for i, (a, b, l) in enumerate(legendas):
        ws = [norm(x) for x in " ".join(l).split() if norm(x)]
        if txt[k:k + len(ws)] != ws: er.append(f"legenda {i + 1} difere do roteiro: \"{' '.join(l)}\""); break
        if palavras[k]["start"] is not None: ds.append((round(a - palavras[k]["start"], 2), i + 1, a))
        k += len(ws)
    else:
        if k != n: er.append(f"a legenda termina antes do roteiro ({k} de {n} palavras)")
    med = statistics.median(abs(d[0]) for d in ds) if ds else 9; fora = [d for d in ds if abs(d[0]) > DESVIO_LEGENDA]
    if med > DESVIO_MEDIANO or len(fora) > max(2, LEGENDAS_FORA * len(ds)): er.append(f"legenda fora do tempo: desvio mediano {med:.2f} s, {len(fora)} de {len(ds)} legendas com mais de {DESVIO_LEGENDA} s" + (f" (a pior em {max(fora, key=lambda d: abs(d[0]))[2]:.1f} s)" if fora else ""))
    return er, {"palavras": n, "ouvidas": len(ok), "cobertura": round(cob, 3), "maior_omissao": len(maior), "legendas": len(ds), "desvio_mediano_s": round(med, 3), "legendas_fora": len(fora)}


def so_tempo(er):
    """So o relogio do Whisper reclamou (nenhuma fala omitida, texto igual): vale uma segunda escuta, por outro caminho, antes de reprovar. Defeito de verdade reprova nas duas."""
    return len(er) == 1 and er[0].startswith("legenda fora do tempo")


def ouvir(ep, video, so_blocos=False):
    from agents import vnc_align as A
    canon, _ = A.words_from_scenes(json.loads((R / f"episodes/{ep}.json").read_text(encoding="utf8"))["scenes"]); dur = len(A.decode_mono16k(video)[0]) / 16000; best = None
    for f in (lambda: A.transcribe(video, "small"), lambda: A.transcribe_blocos(video, "small"))[1 if so_blocos else 0:]:   # o Whisper as vezes pula um trecho: segunda escuta em blocos antes de acusar omissao
        ws, m = A.align(canon, f(), dur, strict=False, pt_notation=True)
        if best is None or m["unmatched"] < best[1]: best = (ws, m["unmatched"])
        if best[1] <= .04 * len(canon): break
    ws, _ = A.ouvir_buracos(best[0], video, dur)   # terceira escuta, so no trecho que faltou e sem dica
    return ws


if __name__ == "__main__":
    from tools.vnc_conferir import legendas
    ep, v, s = sys.argv[1:4]; ws = ouvir(ep, v); er, m = avaliar(ws, legendas(Path(s).read_text(encoding="utf8")))
    if so_tempo(er):   # 29/12/2026, FORA 35: a mesma mistura reprovou com 0,44 s e passou na escuta seguinte; medida a parte, o atraso era 0,0 s
        print("VNC_ESCUTA_SEGUNDA so o tempo reprovou:", er[0]); w2 = ouvir(ep, v, True); e2, m2 = avaliar(w2, legendas(Path(s).read_text(encoding="utf8")))
        if not e2: ws, er, m = w2, e2, m2
    print("VNC_ESCUTA", json.dumps(m)); print("VNC_ESCUTA_NAO_RECONHECIDAS", "; ".join(f"{w['scene']}: {w['text']}" for w in ws if w["start"] is None) or "nenhuma"); [print("VNC_ESCUTA_ERRO", x) for x in er]
    if len(sys.argv) > 4: Path(sys.argv[4]).write_text(json.dumps(ws, ensure_ascii=False), encoding="utf8")
    print("VNC_ESCUTA_STATUS", "REPROVADO" if er else "APROVADO"); sys.exit(1 if er else 0)
