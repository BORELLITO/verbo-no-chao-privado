"""Sorteio da montagem dos videos do estoque feitos antes de existir sorteio (dono, 29/12/2026 22:37: "QUERO TUDO MELHORADO, O SORTEIO, MONTAGENS, TUDO").
Diferente do sorteio de episodio novo: aqui os vizinhos dos DOIS lados ja existem, entao nenhuma montagem se repete a menos de 4 videos do mesmo quadro, para tras e para frente.
  python tools/vnc_sorteio_estoque.py            mostra e grava data/melhoria_estoque.json
Vetos sao de sentido, com motivo escrito; o resto e sorte (semente fixa: repetir da o mesmo resultado)."""
import hashlib, json, random, sys
from pathlib import Path
R = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(R))
SAIDA = "data/melhoria_estoque.json"
JANELA = 3
VETO = {   # (quadro, numero): {montagem: motivo}
    ("HDB", 6): {"retabulo": "a historia da arca nao tem dois lados", "mosaico": "a porta que fecha pede escurecer, nao pedra"},
    ("HDB", 9): {"retabulo": "Jonas anda sozinho: sem dois lados"},
    ("DORES", 20): {"pintura": "o salmo passa por pasto, agua e vale: pede lugares diferentes"},
    ("DORES", 26): {"porta": "tema de luto: a camera nao atravessa porta (seguranca)", "pintura": "o dono recusa a mesma imagem sem motivo no texto"},
    ("DORES", 28): {"porta": "o texto fala de morte: a camera nao atravessa porta (seguranca)"},
}
LIMITE = {"DORES": {"pintura": 1, "costas": 1}, "HDB": {}}   # estas duas repetem uma imagem por natureza (dono, 28/12)
MOTOR = {"HDB": "historias_pintura", "DORES": "dores_luz"}


def sequencia(quadro, fixos, abertos, opcoes, semente="b"):
    """fixos: {numero: montagem} do que nao muda; abertos: numeros a sortear."""
    r = random.Random(int(hashlib.sha256(f"estoque|{quadro}|{semente}".encode()).hexdigest(), 16)); seq = dict(fixos); lim = LIMITE.get(quadro, {})
    def cabe(n, m):
        return m not in VETO.get((quadro, n), {}) and all(seq.get(n + d) != m for d in range(-JANELA, JANELA + 1) if d) and (m not in lim or sum(seq.get(k) == m for k in abertos) < lim[m])
    def ir(i):
        if i == len(abertos): return True
        l = [m for m in opcoes if cabe(abertos[i], m)]; uso = lambda m: sum(seq.get(k) == m for k in abertos); r.shuffle(l); l.sort(key=lambda m: uso(m) + r.random())
        for m in l:
            seq[abertos[i]] = m
            if ir(i + 1): return True
            del seq[abertos[i]]
        return False
    if not ir(0): raise SystemExit(f"{quadro}: sem sequencia possivel; rever vetos")
    return {n: seq[n] for n in abertos}


def montar(root=R):
    from tools import vnc_montagem as V
    num = json.loads((root / "contracts/vnc_numeracao_v1.json").read_text(encoding="utf8"))["episodios"]; d = {}
    for q, ab in (("HDB", range(6, 12)), ("DORES", range(20, 29))):
        ids = {x["numero"]: x["id"] for x in num if x["quadro"] == q}; fx = {}
        for n, e in ids.items():
            f = root / f"contracts/arte_{e}.json"
            if f.exists() and n not in ab: fx[n] = json.loads(f.read_text(encoding="utf8")).get("montagem", V.CATALOGO[MOTOR[q]][1])
        d[q] = {"sorteados": {ids[n]: {"numero": n, "montagem": m} for n, m in sequencia(q, fx, list(ab), [m for m, x in V.regra(root, MOTOR[q])["montagens"].items() if not x.get("aposentada")]).items()}, "ja_sorteados": {ids[n]: m for n, m in fx.items() if n > max(ab)}}
    return d


if __name__ == "__main__":
    d = montar(); v = json.loads((R / SAIDA).read_text(encoding="utf8")) if (R / SAIDA).exists() else {}; (R / SAIDA).write_text(json.dumps({"pedido": "dono, 29/12/2026 22:37", **{k: x for k, x in v.items() if k in ("em_teste", "prontos")}, **d}, ensure_ascii=False, indent=1) + "\n", encoding="utf8")
    for q, v in d.items(): print(q, "|", " ".join(f"{x['numero']}={x['montagem']}" for x in v["sorteados"].values()), "| depois:", " ".join(v["ja_sorteados"].values()))
