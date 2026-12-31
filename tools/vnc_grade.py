#!/usr/bin/env python3
"""Grade de postagem: monta, audita e mostra. Nunca posta e nunca libera sozinha.
  python tools/vnc_grade.py auditar                      confere a grade inteira; sai 1 se houver erro
  python tools/vnc_grade.py estender 2027-01-15 [--semente N] [--gravar]   (re)monta do dia em diante com o estoque aprovado
  python tools/vnc_grade.py remarcar <EP> 2027-01-20 [--gravar]            perdeu o dia: empurra este e os seguintes
  python tools/vnc_grade.py liberar 2027-02-18 "frase do dono" "31/12/2026 13:00"   so com a frase dele
  python tools/vnc_grade.py pagina <pasta>               calendario visual (index.html, dados.json e capas)
  python tools/vnc_grade.py tarefas                      nome, hora e texto de cada tarefa agendada
  python tools/vnc_grade.py buscar <EP> [pasta]          reserva: baixa da hospedagem e confere o sha
Sem --gravar, estender e remarcar so mostram."""
import datetime as dt, hashlib, json, random, re, sys
from pathlib import Path
R = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(R))
from tools import vnc_postar as P
from tools.vnc_grade_random import JANELAS
Q = ("FORA", "DORES", "HDB"); J = dict(zip(Q, JANELAS.values())); W = "seg ter qua qui sex sab dom".split(); SLUG = {"FORA": "fora", "DORES": "dores", "HDB": "historias"}
NOME = {"FORA": "FORA DO CONTEXTO", "DORES": "DORES DA VIDA", "HDB": "HISTÓRIAS DA BÍBLIA"}; CASA = "https://res.cloudinary.com/pyeqnvoh"
MONT = {"FORA": ("vnc_montagens_v1", "mesa"), "DORES": ("vnc_montagens_dores_v1", "cenas"), "HDB": ("vnc_montagens_historias_v1", "dentro")}
INI, FIM = "<!-- GRADE_ESTENDIDA_INICIO: gerada por tools/vnc_grade.py, nao editar a mao -->", "<!-- GRADE_ESTENDIDA_FIM -->"
quando = lambda x: dt.datetime.fromisoformat(x["quando"]); minuto = lambda x: quando(x).hour * 60 + quando(x).minute; mm = lambda h: int(h[:2]) * 60 + int(h[3:])


def referencia(ep, root=R): return P.ler(root / f"episodes/{ep}.json").get("reference") or ""
def livro(ep, root=R): return re.sub(r"\s+\d[\d:,\- ]*$", "", referencia(ep, root))


def estoque(root=R):
    """Aprovados pelo dono, hospedados e ainda nao postados: {quadro: [item em ordem]}."""
    post, m, r = P.feitos(root), P.ler(root / "publicacao/midia_v1.json"), {q: [] for q in Q}
    for x in P.ler(root / "contracts/vnc_numeracao_v1.json")["episodios"]:
        if x["quadro"] in r and not P.completo(x["id"], post) and P.ler(root / f"data/linha/{x['id']}.json", {}).get("dono_aprovou") and m["public_ids"].get(x["id"]): r[x["quadro"]].append(x)
    return {q: sorted(v, key=lambda x: x["numero"]) for q, v in r.items()}


def custo(ordem, antes, inicio, lv):
    """Menor = melhor: espalha cada quadro, varia o dia da semana e afasta videos vizinhos do mesmo livro da Biblia."""
    n = len(ordem); t = {q: ordem.count(q) for q in Q}; k = {q: 0 for q in Q}; dia = {q: [0] * 7 for q in Q}; c = 0.0; ep = [(x["quadro"], lv[x["id"]]) for x in antes[-2:]]
    for i, q in enumerate(ordem):
        if ep and ep[-1][0] == q: c += 1000
        c += ((k[q] + .5) * n / t[q] - i - .5) ** 2; dia[q][(inicio + dt.timedelta(days=i)).weekday()] += 1
        b = lv[(q, k[q])]; c += 8 * (ep[-1][1] == b if ep else 0) + 2 * (ep[-2][1] == b if len(ep) > 1 else 0); ep.append((q, b)); k[q] += 1
    return c + sum(3 * sum((v - t[q] / 7) ** 2 for v in dia[q]) for q in Q)


def estender(inicio, semente=2027, root=R):
    """Itens do dia `inicio` em diante. O que vem antes nao muda."""
    antes = [x for x in P.grade(root)["itens"] if quando(x).date() < inicio]; ja = {x["id"] for x in antes}; fila = {q: [x for x in v if x["id"] not in ja] for q, v in estoque(root).items()}
    if not antes or quando(antes[-1]).date() != inicio - dt.timedelta(days=1): raise P.Trava("a grade tem de continuar sem buraco: comece no dia seguinte ao ultimo fixo")
    lv = {x["id"]: livro(x["id"], root) for x in antes}; lv.update({(q, i): livro(x["id"], root) for q in Q for i, x in enumerate(fila[q])})
    rnd = random.Random(semente); base = [q for _, q in sorted(((i + .5) / len(fila[q]), q) for q in Q for i in range(len(fila[q])))]; melhor, mc = None, 1e9
    for _ in range(12):   # troca de pares, com reinicio
        o = base[:]; c = custo(o, antes, inicio, lv); temp = 6.0
        for _ in range(6000):
            a = rnd.randrange(len(o)); b = min(len(o) - 1, max(0, a + rnd.randint(-5, 5))); temp *= .9992
            if o[a] == o[b]: continue
            o[a], o[b] = o[b], o[a]; d = custo(o, antes, inicio, lv)
            if d <= c or rnd.random() < 2.718 ** ((c - d) / temp): c = d
            else: o[a], o[b] = o[b], o[a]
            if c < mc: melhor, mc = o[:], c
    usados = {(x["quando"][11:16]) for x in antes}; ult = {x["quadro"]: minuto(x) for x in antes}; k = {q: 0 for q in Q}; r = []
    for i, q in enumerate(melhor):
        lo, hi = map(mm, J[q])
        while True:   # nunca hora cheia nem meia, 12 min longe do anterior do quadro, sem repetir relogio
            m = rnd.randint(lo, hi); h = f"{m // 60:02d}:{m % 60:02d}"
            if m % 30 and abs(m - ult.get(q, -99)) >= 12 and h not in usados: break
        ult[q] = m; usados.add(h); x = fila[q][k[q]]; k[q] += 1; r.append({"quando": f"{inicio + dt.timedelta(days=i)}T{h}:00-03:00", "quadro": q, "numero": x["numero"], "titulo": x["titulo"], "id": x["id"]})
    return antes + r


def remarcar(ep, dia, root=R):
    """Empurra `ep` para `dia` e todos os seguintes junto, sem mudar ordem nem hora."""
    I = [dict(x) for x in P.grade(root)["itens"]]; i = next(n for n, x in enumerate(I) if x["id"] == ep); d = dia - quando(I[i]).date()
    if I[i].get("postado"): raise P.Trava("ja postado: nao se remarca")
    if d.days <= 0: raise P.Trava("so se remarca para frente")
    for x in I[i:]: x["quando"] = (quando(x) + d).isoformat()
    return I


def auditar(root=R):
    """(erros, avisos). Erro reprova; aviso e para o dono saber."""
    g, post = P.grade(root), P.feitos(root); I = g["itens"]; e, a = [], []; n = lambda x: f"{x['quadro']} {x['numero']}"; T = {x["id"]: x for x in P.ler(root / "contracts/vnc_numeracao_v1.json")["episodios"]}
    for x, y in zip(I, I[1:]):
        if quando(y).date() - quando(x).date() != dt.timedelta(days=1): e.append(f"buraco ou dia dobrado entre {n(x)} e {n(y)}")
        if x["quadro"] == y["quadro"]: e.append(f"mesmo quadro em dias seguidos: {n(x)} e {n(y)}")
        if not y.get("postado") and livro(x["id"], root) and livro(x["id"], root) == livro(y["id"], root): a.append(f"mesmo livro da Biblia em dias seguidos: {n(x)} ({referencia(x['id'], root)}) e {n(y)} ({referencia(y['id'], root)})")
    if len({x["id"] for x in I}) != len(I): e.append("video repetido na grade")
    relogio, ult = {}, {}
    for x in I:
        t = T.get(x["id"], {}); h = x["quando"][11:16]; lo, hi = J[x["quadro"]]
        if (t.get("quadro"), t.get("numero"), t.get("titulo")) != (x["quadro"], x["numero"], x["titulo"]): e.append(f"{n(x)}: nome diferente da numeracao oficial")
        if x.get("postado") != (True if P.completo(x["id"], post) else None): e.append(f"{n(x)}: marca de postado nao bate com data/postagens.json")
        if x.get("excecao") or x.get("postado"): ult[x["quadro"]] = minuto(x); continue
        if not lo <= h <= hi: e.append(f"{n(x)}: {h} fora da faixa {lo} a {hi}")
        if not minuto(x) % 60: e.append(f"{n(x)}: hora cheia")
        if abs(minuto(x) - ult.get(x["quadro"], -99)) < 12: e.append(f"{n(x)}: quase a mesma hora do anterior do quadro")
        ult[x["quadro"]] = minuto(x)
        if h in relogio: e.append(f"mesmo relogio {h}: {relogio[h]} e {n(x)}")
        relogio[h] = n(x); e += [f"{n(x)}: {f}" for f in P.conteudo(x["id"], root)]
    for q in Q:
        v = [x["numero"] for x in I if x["quadro"] == q]
        if v != list(range(v[0], v[0] + len(v))): e.append(f"{q}: numeracao pulada ou fora de ordem")
        s = [x for x in I if x["quadro"] == q and not x.get("postado")]; c = max((sum(quando(x).weekday() == d for x in s), W[d]) for d in range(7)) if s else (0, "")
        if c[0] > max(3, len(s) / 3): a.append(f"{q}: {c[0]} de {len(s)} caem em {c[1]}")
    fora = [n(x) for v in estoque(root).values() for x in v if x["id"] not in {i["id"] for i in I}]
    if fora: a.append("aprovados fora da grade: " + ", ".join(fora))
    e += P.liberacao(g); espera = [x for x in I if P.fora_da_liberacao(x, g)]
    if espera: a.append(f"{len(espera)} videos esperam a liberacao do dono, de {quando(espera[0]):%d/%m} a {quando(espera[-1]):%d/%m}")
    s = (root / "docs/14_INTEGRACAO_MASTER.md").read_text(encoding="utf8")
    for x in I:
        if linha(x) not in s: e.append(f"{n(x)}: docs/14 diferente da grade")
    return e, a


def linha(x): d = quando(x); return f"| {d:%d/%m} {W[d.weekday()]} | {d:%H:%M} | {NOME[x['quadro']].title().replace(' Do ', ' do ').replace(' Da ', ' da ')} | {x['numero']} {x['titulo']} |"


def gravar(itens, root=R):
    g = P.grade(root); g["itens"] = itens; P.gravar(root / "data/grade_atual.json", g); f = root / "docs/14_INTEGRACAO_MASTER.md"; s = f.read_text(encoding="utf8"); novas = [x for x in itens if x["quando"][:10] >= "2027-01-15"]
    bloco = "\n".join([INI, "| Dia | Hora | Quadro | Vídeo |", "|---|---|---|---|"] + [linha(x) for x in novas] + [FIM]); f.write_text(s[:s.index(INI)] + bloco + s[s.index(FIM) + len(FIM):], encoding="utf8")


def liberar(ate, frase, em, root=R):
    if len(frase.strip()) < 3 or not em.strip(): raise P.Trava("sem a frase e a hora do dono nao se libera")
    g = P.grade(root); ult = quando(g["itens"][-1]).date()
    if not dt.date.fromisoformat(g.get("liberada_ate") or "2000-01-01") < dt.date.fromisoformat(ate) <= ult: raise P.Trava(f"a data tem de passar da atual e nao pode passar do fim da grade ({ult})")
    g.setdefault("liberacoes", [{**g["liberacao"], "ate": g.get("liberada_ate")}]).append({"frase": frase, "quando": em, "ate": ate}); g["liberada_ate"] = ate; P.gravar(root / "data/grade_atual.json", g)


def montagem(x, root=R):
    f, padrao = MONT[x["quadro"]]; c = P.ler(root / f"contracts/{f}.json")["montagens"]; p = P.ler(root / f"contracts/arte_{x['id']}.json", {}); return c[p.get("montagem") or padrao]["nome"]


def pagina(pasta, root=R, agora=None):
    """Calendario visual. O index nao muda entre atualizacoes: so o dados.json (e capa nova, se houver)."""
    import shutil; from PIL import Image
    d = Path(pasta); (d / "c").mkdir(parents=True, exist_ok=True); g, post = P.grade(root), P.feitos(root); L = []
    for x in g["itens"]:
        n = f"{SLUG[x['quadro']]}-{x['numero']}"; Image.open(root / f"publicacao/capas_arte/{x['id']}.jpg").convert("RGB").resize((360, 640), Image.LANCZOS).save(d / f"c/{n}.jpg", quality=80, optimize=True); t = P.textos(x["id"], root)
        y = {"k": x["quando"][:16], "q": SLUG[x["quadro"]], "n": x["numero"], "t": x["titulo"], "s": "postado" if x.get("postado") else "espera" if P.fora_da_liberacao(x, g) else "liberado", "v": referencia(x["id"], root), "m": montagem(x, root), "yt": t["youtube"]["titulo"],
             "tx": [t["youtube"]["descricao"], t["tiktok"]["descricao"], t["instagram"]["descricao"], t["facebook"]["descricao"]]}
        if x.get("postado"): y["l"] = [post[x["id"]][r]["link"] for r in ("youtube", "tiktok", "instagram", "facebook")]
        L.append(json.dumps(y, ensure_ascii=False))
    (d / "dados.json").write_text('{"atualizado": "%s", "ate": "%s", "itens": [\n%s\n]}\n' % ((agora or dt.datetime.now(P.BRT)).strftime("%Y-%m-%dT%H:%M"), g.get("liberada_ate") or g["itens"][-1]["quando"][:10], ",\n".join(L)), encoding="utf8")
    m = Image.open(root / "marca/v6/medalhao.png").convert("RGBA"); m.thumbnail((240, 240)); m.save(d / "c/logo.png"); shutil.copy(root / "tools/pagina_grade/modelo.html", d / "index.html"); return len(L)


def tarefas(root=R):
    g = P.grade(root); r = []
    for x in g["itens"]:
        if x.get("postado") or P.fora_da_liberacao(x, g): continue
        q = quando(x); n = f"{NOME[x['quadro']]} {x['numero']}"; r.append({"name": f"Postar {n} ({q:%d/%m %H:%M})", "run_once_at": (q - dt.timedelta(minutes=20)).astimezone(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), "ep": x["id"], "titulo": x["titulo"], "hora": f"{q:%d/%m} às {q:%H:%M}"})
    return r


def buscar(ep, pasta="/home/claude/verbo-estoque", root=R):
    import urllib.request
    p = P.ler(root / "publicacao/midia_v1.json")["public_ids"][ep]; b = urllib.request.urlopen(f"{CASA}/video/upload/{p}.mp4", timeout=180).read()
    if hashlib.sha256(b).hexdigest()[:10] != p[-10:]: raise P.Trava("o arquivo baixado nao e o aprovado: nao postar")
    f = Path(pasta) / f"{ep}.mp4"; f.parent.mkdir(parents=True, exist_ok=True); f.write_bytes(b); return f


def main(v):
    c = v[0] if v else ""; op = [x for x in v[1:] if not x.startswith("--")]
    try:
        if c == "auditar":
            e, a = auditar(); [print("ERRO:", x) for x in e]; [print("AVISO:", x) for x in a]; print("GRADE_OK" if not e else f"GRADE_REPROVADA ({len(e)})"); return int(bool(e))
        if c in ("estender", "remarcar"):
            if "--semente" in v: s = v[v.index("--semente") + 1]; op.remove(s)
            else: s = 2027
            I = estender(dt.date.fromisoformat(op[0]), int(s)) if c == "estender" else remarcar(op[0], dt.date.fromisoformat(op[1])); [print(linha(x)) for x in I if not x.get("postado")]
            if "--gravar" in v: gravar(I)
            print("GRAVADO" if "--gravar" in v else "so mostrado (falta --gravar)")
        elif c == "liberar": liberar(*op); print("LIBERADA ate", op[0])
        elif c == "pagina": print(pagina(op[0]), "videos")
        elif c == "tarefas": [print(json.dumps(x, ensure_ascii=False)) for x in tarefas()]
        elif c == "buscar": print("CONFERIDO", buscar(*op))
        else: print(__doc__); return 2
    except P.Trava as x: print("BLOQUEADO:", x); return 1
    return 0


if __name__ == "__main__": sys.exit(main(sys.argv[1:]))
