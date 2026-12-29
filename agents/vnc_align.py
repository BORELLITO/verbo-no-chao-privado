"""Alinhamento generico voz<->roteiro (qualquer episodio). Offline e deterministico, exceto transcribe() (so no runner).

- words_from_scenes: palavras canonicas do roteiro (as 12 cenas concatenadas) + indice de palavra de cada cena.
- align: alinhamento global de edicao entre roteiro e palavras do ASR (reusa align_once do pipeline de legendas).
- cross_check: concordancia entre dois modelos Whisper (small x base); bloqueia se a mediana divergir demais.
- scenes_from_words: fronteiras de cena = inicio da primeira palavra de cada cena (continuo, sem buracos).
"""
import statistics
from agents.e01_v2_caption_pipeline import align_once, norm

SCENE_IDS = [f"S{i:02d}" for i in range(1, 13)]
MAX_UNMATCHED_RATIO = 0.05      # palavras sem correspondencia exata/fonetica no ASR
MAX_EDGE_WORDS = 3
MAX_TRAILING_WORDS = 2
MAX_GAP_INTERP = 0.9            # s: buraco maximo que pode ser interpolado
MAX_MODEL_DISAGREE_MEDIAN = 0.15  # s


class AlignError(RuntimeError):
    pass


def _whisper(tamanho, esperas=(20, 60, 120)):
    """Abre o modelo; se o site recusar por excesso de pedidos (429) ou cair, espera e tenta de novo."""
    import time
    from faster_whisper import WhisperModel
    for k in range(len(esperas) + 1):
        try: return WhisperModel(tamanho, device="cpu", compute_type="int8")
        except Exception as e:  # noqa
            if k == len(esperas): raise
            print("VNC_WHISPER_ESPERA", esperas[k], repr(e)[:120], flush=True); time.sleep(esperas[k])


def words_from_scenes(scenes):
    """scenes: [{"id": "S01", "text": "..."}]. Retorna (palavras canonicas, indice da 1a palavra de cada cena)."""
    if [s["id"] for s in scenes] != SCENE_IDS:
        raise AlignError("cenas: esperado S01..S12 em ordem")
    words, first = [], []
    for s in scenes:
        toks = s["text"].split()
        if not toks:
            raise AlignError(f"{s['id']}: cena sem texto")
        first.append(len(words))
        for t in toks:
            k = norm(t)
            if not k:
                raise AlignError(f"{s['id']}: token vazio {t!r}")
            words.append({"text": t, "key": k, "scene": s["id"], "block": s.get("block", s["id"])})
    return words, first


def _pt_notation_inputs(canon, asr):
    """Trata grafias equivalentes; não altera texto de exibição ou limiares."""
    keys = {c["key"] for c in canon}
    # Algarismos já transcritos pelos modelos, e contração usual no PT-BR.
    equivalents = {"5": "cinco", "7": "sete", "para": "pra"}
    normalized = []
    for word in asr:
        # Um hífen explícito e os tempos do ASR evidenciam o clítico
        # separado. Não une tokens distantes ou que não formam um termo real.
        token = word["text"].strip().casefold()
        if normalized and token in ("-lo", "-la", "-los", "-las"):
            prev = normalized[-1]
            new_key = prev["key"] + norm(token)
            gap = word["start"] - prev["end"]
            if new_key in keys and -0.15 <= gap <= 0.18:
                normalized[-1] = dict(prev, key=new_key,
                                      end=max(prev["end"], word["end"]),
                                      notation_join=True)
                continue
        normalized.append(dict(word, source_key=word["key"],
                               key=equivalents.get(word["key"], word["key"])))
    matching_canon = [dict(c, key=equivalents.get(c["key"], c["key"])) for c in canon]
    return matching_canon, normalized


def por_extenso(n):
    """1 a 199 em palavras, como o roteiro escreve capitulos e versiculos."""
    u = "zero um dois tres quatro cinco seis sete oito nove dez onze doze treze quatorze quinze dezesseis dezessete dezoito dezenove".split()
    d = {2: "vinte", 3: "trinta", 4: "quarenta", 5: "cinquenta", 6: "sessenta", 7: "setenta", 8: "oitenta", 9: "noventa"}
    if n < 20: return [u[n]]
    if n < 100: return [d[n // 10]] + (["e", u[n % 10]] if n % 10 else [])
    return ["cem"] if n == 100 else ["cento", "e"] + por_extenso(n - 100)


def abrir_numeros(canon, asr):
    """O Whisper escreve '41' onde a voz disse 'quarenta e um'. Abre o algarismo em palavras SO quando o roteiro tem exatamente essa sequencia; o tempo ouvido e dividido pelo tamanho de cada palavra."""
    ks = [norm(c["text"]) for c in canon]; out = []
    for w in asr:
        k = w["key"]; seq = [norm(x) for x in por_extenso(int(k))] if k.isdigit() and 9 < int(k) < 200 else []   # de 1 a 9 segue opcional (pt_notation)
        if not seq or not any(ks[i:i + len(seq)] == seq for i in range(len(ks) - len(seq) + 1)): out.append(w); continue
        t, tot = w["start"], sum(map(len, seq))
        for x in seq: f = t + (w["end"] - w["start"]) * len(x) / tot; out.append({**w, "text": x, "key": x, "start": t, "end": f}); t = f
    return out


def align(canon, asr, duration, strict=True, pt_notation=False):
    """canon: palavras do roteiro; asr: [{"text","key","start","end"}]. Retorna (palavras com tempo, resumo)."""
    asr = [dict(w, key=w.get("key") or norm(w["text"])) for w in asr if norm(w["text"])]
    asr = abrir_numeros(canon, asr)
    match_canon, match_asr = _pt_notation_inputs(canon, asr) if pt_notation else (canon, asr)
    got = align_once(match_canon, match_asr)
    out, missing = [], 0
    for i, c in enumerate(canon):
        g = got[i]
        if g is None:
            missing += 1
            out.append({**c, "index": i, "start": None, "end": None, "alignment": "INTERPOLATED"})
        else:
            method = g["alignment"]
            if pt_notation and (g.get("notation_join") or g.get("source_key", c["key"]) != c["key"]):
                if method == "EXACT":
                    method = "PT_ORTHOGRAPHIC_EQUIVALENCE"
            out.append({**c, "index": i, "start": round(max(0.0, g["start"]), 3), "end": round(min(duration, g["end"]), 3), "alignment": method})
    if not strict:  # modelo de conferencia: palavras nao reconhecidas ficam sem tempo e saem da comparacao
        return out, {"words": len(out), "unmatched": missing}
    if missing > max(2, int(MAX_UNMATCHED_RATIO * len(canon))):
        raise AlignError(f"muitas palavras sem correspondencia no ASR: {missing}/{len(canon)} -> " + ", ".join(f"{o['scene']}:{o['text']}" for o in out if o["start"] is None))
    edge = 0; trail = 0
    for i, w in enumerate(out):
        if w["start"] is not None:
            continue
        b = next((out[x] for x in range(i - 1, -1, -1) if out[x]["end"] is not None), None)
        a = next((out[x] for x in range(i + 1, len(out)) if out[x]["start"] is not None), None)
        if b is not None and a is None:
            # palavras finais que o ASR omitiu (ex.: "ou B" no fim da narracao): sem vizinha posterior; ancora logo apos a anterior, dentro da duracao da voz (limite: MAX_TRAILING_WORDS)
            trail += 1
            if trail > MAX_TRAILING_WORDS or b["end"] > duration - 0.15:
                raise AlignError(f"palavra {i} ({w['text']}) sem vizinhas com tempo (final omitido pelo ASR)")
            st = b["end"] + 0.02; en = min(duration, st + 0.3)
            w["start"], w["end"], w["alignment"] = round(st, 3), round(en, 3), "INTERPOLATED_TRAILING"
            continue
        if b is None or a is None:
            raise AlignError(f"palavra {i} ({w['text']}) sem vizinhas com tempo")
        if a["start"] - b["end"] > MAX_GAP_INTERP:
            # buraco grande = pausa longa da narracao (ex.: apos fim de frase) onde o ASR omitiu a palavra: ancora logo apos a vizinha anterior (limite: 3 por episodio)
            edge += 1
            if edge > MAX_EDGE_WORDS:
                raise AlignError(f"buraco grande demais ao interpolar palavra {i} ({w['text']}); {edge} palavras de borda")
            st = b["end"] + 0.02; en = min(a["start"] - 0.05, st + 0.45)
            w["start"], w["end"], w["alignment"] = round(st, 3), round(en, 3), "INTERPOLATED_EDGE"
            continue
        mid = (b["end"] + a["start"]) / 2
        w["start"], w["end"] = round(mid, 3), round(min(duration, mid + 0.04), 3)
    prev = -1.0
    for w in out:
        if not (0 <= w["start"] <= w["end"] <= duration + 0.05) or w["start"] + 0.15 < prev:
            raise AlignError(f"tempo invalido/nao monotonico na palavra {w['index']} ({w['text']})")
        prev = max(prev, w["start"])
    return out, {"words": len(out), "interpolated": missing, "edge_interpolated": edge, "trailing_interpolated": trail, "aliases": sum(w["alignment"] not in ("EXACT", "INTERPOLATED", "INTERPOLATED_EDGE", "INTERPOLATED_TRAILING", "TRAILING_MEASURED_ENERGY") for w in out)}


def cross_check(a, b):
    """Diferenca de inicio por palavra entre dois alinhamentos do mesmo roteiro. Bloqueia se a mediana passar do limite."""
    d = [abs(x["start"] - y["start"]) for x, y in zip(a, b) if x["start"] is not None and y["start"] is not None]
    if len(d) < 0.8 * len(a):
        raise AlignError(f"conferencia cobre so {len(d)}/{len(a)} palavras")
    med = statistics.median(d)
    res = {"median_abs_start_diff": round(med, 3), "p90": round(sorted(d)[int(len(d) * .9)], 3), "n_gt_300ms": sum(x > 0.3 for x in d), "compared": len(d), "total": len(a)}
    if med > MAX_MODEL_DISAGREE_MEDIAN:
        raise AlignError(f"modelos divergem: mediana {med:.3f}s > {MAX_MODEL_DISAGREE_MEDIAN}s")
    return res


def scenes_from_words(words, first_idx, adur):
    """Fronteira = meio da pausa entre a ultima palavra de uma cena e a primeira da seguinte (como o refit aprovado do E01)."""
    starts = [0.0] + [round((words[i - 1]["end"] + words[i]["start"]) / 2, 3) for i in first_idx[1:]]
    ends = starts[1:] + [adur]
    return [{"id": SCENE_IDS[k], "start_seconds": round(starts[k], 3), "end_seconds": round(ends[k], 3),
             "duration_seconds": round(ends[k] - starts[k], 3)} for k in range(len(SCENE_IDS))]


def voiced_spans(samples, sr, t_from, t_to, thresh_db=-38.0, win=0.01, merge_gap=0.06):
    """Trechos com voz medidos na energia do audio (RMS de 10 ms) entre t_from e t_to. Sem modelo: so medicao."""
    import math
    n = int(win * sr); spans = []; cur = None
    i0 = int(max(0.0, t_from) * sr); i1 = min(len(samples), int(t_to * sr))
    for i in range(i0, i1 - n + 1, n):
        seg = samples[i:i + n]
        rms = math.sqrt(sum(float(x) * float(x) for x in seg) / n)
        on = 20 * math.log10(max(rms, 1e-9)) > thresh_db
        t = i / sr
        if on and cur is None: cur = [t, t + win]
        elif on: cur[1] = t + win
        elif cur is not None:
            spans.append(cur); cur = None
    if cur is not None: spans.append(cur)
    merged = []
    for a, b in spans:
        if merged and a - merged[-1][1] <= merge_gap: merged[-1][1] = b
        else: merged.append([a, b])
    return merged


def refine_trailing(words, samples, sr, duration):
    """Palavras finais omitidas pelo ASR (INTERPOLATED_TRAILING): troca o tempo estimado pelo MEDIDO na energia da voz.
    Janela = trechos com voz depois da ultima palavra reconhecida; palavras repartidas por peso (letras+2) dentro dela.
    Retorna (palavras, resumo). Sem voz medida na janela => AlignError (nao inventa tempo)."""
    idx = [i for i, w in enumerate(words) if w.get("alignment") == "INTERPOLATED_TRAILING"]
    if not idx: return words, {"trailing_measured": 0}
    last = next((words[i] for i in range(idx[0] - 1, -1, -1) if words[i].get("end") is not None), None)
    if last is None: raise AlignError("sem palavra reconhecida antes do final omitido")
    spans = voiced_spans(samples, sr, last["end"] + 0.12, duration + 0.05)   # +0.12: fim da palavra anterior (Whisper pode errar ~0.1 s) nao conta como palavra nova
    spans = [sp for sp in spans if sp[1] - sp[0] >= 0.08]
    if not spans: raise AlignError("final omitido pelo ASR e sem voz medida depois da ultima palavra reconhecida")
    n = len(idx)
    if len(spans) >= n:
        pick = spans[-n:] if len(spans) > n else spans
        for k, i in enumerate(idx): words[i]["start"], words[i]["end"] = round(pick[k][0], 3), round(min(duration, pick[k][1]), 3)
    else:
        a, b = spans[0][0], spans[-1][1]; wt = [len(norm(words[i]["text"])) + 2 for i in idx]; tot = sum(wt); t = a
        for k, i in enumerate(idx):
            en = t + (b - a) * wt[k] / tot
            words[i]["start"], words[i]["end"] = round(t, 3), round(min(duration, en), 3); t = en
    for i in idx: words[i]["alignment"] = "TRAILING_MEASURED_ENERGY"
    return words, {"trailing_measured": n, "voiced_spans": [[round(x, 3), round(y, 3)] for x, y in spans]}


def _frase_nova(words, i, a):
    """Primeira palavra de uma frase, marcada no restinho de som da frase anterior: a fala dela so comeca depois da pausa (FORA 23, 29/12/2026: "Mateus" acendia 0,6 s antes da voz)."""
    w = words[i]; return i > 0 and words[i - 1]["text"][-1] in ".:;?!" and w["text"][-1] not in ".,:;?!" and w["end"] - a >= .6 * (w["end"] - w["start"])


def _frase_nova_solta(words, i, a, b):
    """Idem, quando a palavra inteira caiu no chiado final da frase anterior: a seguinte so volta depois da pausa e nao ha virgula entre as duas (FORA 34: "aos | seus amados" acendia 0,8 s antes da voz)."""
    w = words[i]; nx = words[i + 1] if i + 1 < len(words) else {}
    return i > 0 and words[i - 1]["text"][-1] in ".:;?!" and w["text"][-1] not in ".,:;?!" and nx.get("start") is not None and nx["start"] >= b - .05


def tirar_do_silencio(words, samples, sr, duration, minimo=.35):
    """Palavra que o ASR (ou a interpolacao) comecou dentro de uma pausa vai para onde a voz realmente volta, medido na energia. Sem isso a legenda entra antes da fala (HISTORIAS 5: ate 1,5 s)."""
    sp = voiced_spans(samples, sr, 0, duration); n = 0
    for v, a, b in ((x[0], x[1], y[0]) for x, y in zip(sp, sp[1:]) if y[0] - x[1] >= minimo):
        dentro = [i for i, w in enumerate(words) if w.get("start") is not None and (a - .05 <= w["start"] < b - .05 or (a - .15 <= w["start"] < a and w["end"] >= b - .05) or (a - .3 <= w["start"] < a and _frase_nova(words, i, a)) or (a - .45 <= w["start"] < a and _frase_nova_solta(words, i, a, b)))]   # ou a palavra "atravessa" a pausa inteira, ou abre a frase seguinte
        if not dentro: continue
        i = dentro[0]   # ultima palavra da frase marcada tarde: se o som logo antes da pausa nao e de nenhuma palavra, ele e dela (FORA 21: "cre?" acendia 0,8 s depois de falada)
        if i and words[i - 1].get("end") is not None and words[i - 1]["end"] <= v + .05 and words[i - 1]["start"] < v - .05 and a - v >= .08 and words[i]["start"] <= a + .3 and words[i]["text"][-1] in ".,:;?!":
            words[i]["start"], words[i]["end"] = round(v, 3), round(a, 3); n += 1; dentro = dentro[1:]
            if not dentro: continue
        fim = next((w["start"] for w in words[dentro[-1] + 1:] if w.get("start") is not None and w["start"] > b), max(words[dentro[-1]]["end"], b + .3)); passo = min(.45, (fim - b) / len(dentro))
        for k, i in enumerate(dentro): words[i]["start"], words[i]["end"] = round(b + k * passo, 3), round(min(duration, b + (k + 1) * passo), 3); n += 1
    return words, {"tiradas_do_silencio": n}


def decode_mono16k(audio_path):
    import subprocess, numpy as np, imageio_ffmpeg
    raw = subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(), "-v", "error", "-i", str(audio_path), "-f", "s16le", "-ac", "1", "-ar", "16000", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype=np.int16).astype(np.float32) / 32768.0, 16000


def transcribe(audio_path, model_size, initial_prompt=None, condicionar=True):
    """Somente no runner (faster-whisper + ffmpeg do imageio)."""
    import subprocess, numpy as np, imageio_ffmpeg
    from faster_whisper import WhisperModel
    raw = subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(), "-v", "error", "-i", str(audio_path), "-f", "f32le", "-ac", "1", "-ar", "16000", "-"], capture_output=True, check=True).stdout
    audio = np.frombuffer(raw, dtype=np.float32)
    m = _whisper(model_size)
    segs, _ = m.transcribe(audio, language="pt", word_timestamps=True, vad_filter=False, beam_size=5, initial_prompt=initial_prompt, condition_on_previous_text=condicionar)
    return [{"text": w.word.strip(), "key": norm(w.word), "start": float(w.start), "end": float(w.end), "confidence": float(w.probability)} for s in segs for w in s.words if norm(w.word)]


def cortes_nas_pausas(amostras, sr=16000, alvo_s=9.0, min_pausa_s=0.3, limiar_db=-35.0):
    """Pontos de corte (em amostras) no meio de pausas reais, formando blocos de ~alvo_s segundos. Inclui 0 e o fim."""
    import numpy as np
    passo = sr // 100; n = len(amostras) // passo
    rms = np.sqrt(np.mean(np.asarray(amostras[:n * passo], dtype=np.float32).reshape(n, passo) ** 2, axis=1) + 1e-12)
    mudo = 20 * np.log10(rms) < limiar_db
    cortes, ini = [0], None
    for i, m in enumerate(list(mudo) + [False]):
        if m and ini is None: ini = i
        elif not m and ini is not None:
            meio = (ini + i) // 2 * passo
            if (i - ini) / 100 >= min_pausa_s and (meio - cortes[-1]) / sr >= alvo_s: cortes.append(meio)
            ini = None
    cortes.append(len(amostras)); return cortes


def transcribe_blocos(audio_path, model_size):
    """Somente no runner: transcreve bloco a bloco (cortado nas pausas), para o Whisper nao pular trechos. Mesmo formato de transcribe()."""
    from faster_whisper import WhisperModel
    a, sr = decode_mono16k(audio_path); m = _whisper(model_size)
    c = cortes_nas_pausas(a, sr); out = []
    for ini, fim in zip(c, c[1:]):
        segs, _ = m.transcribe(a[ini:fim], language="pt", word_timestamps=True, vad_filter=False, beam_size=5, condition_on_previous_text=False)
        t0 = ini / sr
        out += [{"text": w.word.strip(), "key": norm(w.word), "start": t0 + float(w.start), "end": t0 + float(w.end), "confidence": float(w.probability)} for sg in segs for w in sg.words if norm(w.word)]
    return out


SOM_PARECIDO = .7   # 1 = mesmas letras em sequencia. Medido no FORA 27: a mesma frase deu .74 e .79 nos dois modelos; frases diferentes, .32 e .43


def parecido(a, b):
    from difflib import SequenceMatcher
    return SequenceMatcher(None, a, b).ratio()


def ouvir_buracos(words, audio_path, duration, minimo=2, escuta=None):
    """Trecho de 2+ palavras seguidas que a escuta corrida nao reconheceu: recorta SO esse trecho (entre as vizinhas reconhecidas) e escuta de novo, sem nenhuma dica do texto. Preenche o tempo apenas do que foi de fato ouvido.
    escuta(amostras, modelo) -> palavras; injetavel para teste. (FORA 27: "Nu sai do ventre", 26/12)"""
    amostras = None; n = 0; runs, r = [], []
    for i, w in enumerate(words + [{"start": 0, "alignment": "FIM"}]):
        if w.get("start") is None or str(w.get("alignment")).startswith("INTERPOLATED"): r.append(i)
        else:
            if len(r) >= minimo: runs.append(r)
            r = []
    for r in runs:
        t0 = max(0.0, (words[r[0] - 1]["end"] if r[0] else 0.0) - .05); t1 = min(duration, (words[r[-1] + 1]["start"] if r[-1] + 1 < len(words) else duration) + .05)
        if t1 - t0 < .3: continue
        if amostras is None and escuta is None: amostras = decode_mono16k(audio_path)[0]
        melhor = []
        for modelo in ("small", "base"):
            ws = escuta(t0, t1, modelo) if escuta else _escuta_trecho(amostras[int(t0 * 16000):int(t1 * 16000)], modelo)
            print("VNC_ESCUTA_TRECHO", modelo, round(t0, 2), round(t1, 2), " ".join(w["text"] for w in ws))
            got = align_once([words[i] for i in r], ws) if ws else []
            ok = [(i, g) for i, g in zip(r, got) if g]
            if len(ok) < len(r) and ws and parecido("".join(words[i]["key"] for i in r), "".join(w["key"] for w in ws)) >= SOM_PARECIDO:   # mesmo som, separado em outras palavras: "Nu sai do ventre" -> "No saido vem tris"
                ini, fim = ws[0]["start"], max(ws[0]["start"] + .1, min(ws[-1]["end"], t1 - t0 - .05)); tot = sum(len(words[i]["key"]) for i in r); c = 0; ok = []
                sp = voiced_spans(amostras, 16000, t0, t1) if amostras is not None else []   # pausa antes da frase: a primeira palavra comeca onde a voz volta, nao dentro do silencio
                volta = next((b[0] - t0 for x, b in zip(sp, sp[1:]) if b[0] - x[1] >= .25 and b[0] - t0 < fim - .1), 0); ini = max(ini, volta)
                for i in r: k = len(words[i]["key"]); ok.append((i, {"start": ini + (fim - ini) * c / tot, "end": ini + (fim - ini) * (c + k) / tot})); c += k
            if len(ok) > len(melhor): melhor = ok
            if len(melhor) == len(r): break
        for i, g in melhor:
            piso = words[r[0] - 1]["end"] if r[0] else 0.0; teto = words[r[-1] + 1]["start"] if r[-1] + 1 < len(words) else duration   # nunca invade a vizinha ja reconhecida
            ini = min(max(piso, t0 + g["start"]), max(piso, teto - .04)); words[i]["start"], words[i]["end"], words[i]["alignment"] = round(ini, 3), round(max(ini, min(teto, t0 + g["end"])), 3), "EXACT_TRECHO"; n += 1
    return words, {"ouvidas_no_trecho": n}


def _escuta_trecho(a, modelo):
    import numpy as np
    seg, _ = _whisper(modelo).transcribe(np.concatenate([np.zeros(4800, dtype=np.float32), a, np.zeros(4800, dtype=np.float32)]), language="pt", word_timestamps=True, vad_filter=False, beam_size=5, condition_on_previous_text=False)
    return [{"text": w.word.strip(), "key": norm(w.word), "start": max(0.0, float(w.start) - .3), "end": max(0.0, float(w.end) - .3), "confidence": float(w.probability)} for s in seg for w in s.words if norm(w.word)]
