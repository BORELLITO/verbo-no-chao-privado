"""Planejamento offline de Fora/Dores, sem publicação.
Exemplo: python tools/vnc_publisher.py --inicio AAAA-MM-DD --saida /tmp/vnc-planejamento
Não modifica a fila real, o pacote operacional nem os gatilhos.
Histórias da Bíblia às 22h usa o seu fluxo separado; este comando não fabrica seus episódios."""
import argparse, csv, json, sys, datetime as dt, pathlib
R = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(R))
from agents.vnc_pipeline_gate import render_posting  # gerador unico das legendas por plataforma
from zoneinfo import ZoneInfo

PLAT = ("tiktok", "youtube", "instagram", "facebook")
GRADE = {"FORA": "13:00", "DORES": "18:30", "HISTORIAS_DA_BIBLIA": "22:00"}
QUADROS_DO_PACOTE = ("FORA", "DORES")
AVISO = "Planejamento, não agendamento. Conferir status e autorização por rede antes de usar. Histórias da Bíblia às 22h tem fluxo separado."

def primeiro_dia_slot(dia, horario, agora):
    """A data pode ser hoje, mas o horário sugerido nunca fica para trás."""
    alvo = dt.datetime.combine(dia, dt.time.fromisoformat(horario), tzinfo=agora.tzinfo)
    return dia + dt.timedelta(days=1) if alvo <= agora else dia


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--inicio", required=True, type=dt.date.fromisoformat)
    ap.add_argument("--saida", required=True, type=pathlib.Path)
    ap.add_argument("--fila-verificada", type=pathlib.Path, help="JSON por episódio e rede com estados conferidos")
    a = ap.parse_args()
    dia = a.inicio
    agora = dt.datetime.now(ZoneInfo("America/Sao_Paulo"))
    if dia < agora.date():
        ap.error("--inicio não pode estar no passado (horário de Brasília)")
    out = a.saida.resolve()
    if out == R or R in out.parents:
        ap.error("--saida precisa estar fora do repositório; o pacote operacional nunca é sobrescrito")
    if out.exists() and (not out.is_dir() or any(out.iterdir())):
        ap.error("--saida deve ser nova ou uma pasta vazia")
    num = json.load(open(R / "contracts/vnc_numeracao_v1.json"))
    verificados = {}
    if a.fila_verificada:
        try:
            verificados = json.loads(a.fila_verificada.read_text(encoding="utf8"))
        except (OSError, ValueError) as exc:
            ap.error(f"--fila-verificada inválida: {exc}")
        validos = {"nao_agendado", "agendado", "publicado", "nao_verificado"}
        if not isinstance(verificados, dict) or any(
            not isinstance(estados, dict) or not set(estados) <= set(PLAT)
            or any(not isinstance(v, str) or v not in validos for v in estados.values())
            for estados in verificados.values()
        ):
            ap.error("--fila-verificada exige um mapa episódio → rede → estado")
    pend, pacote = [], []
    # A grade de três quadros existe; este motor só tem pacotes de Fora/Dores.
    pub = json.load(open(R / "contracts/vnc_publicados_v1.json"))["publicados"]
    ja = lambda e: all(pub.get(e["id"], {}).get(x) == "publicado" for x in PLAT)
    tem = lambda e: json.load(open(R / f"episodes/{e['id']}.json")).get("posting")
    tem_ou_pub = lambda e: tem(e) or ja(e)
    filas = {q: [e for e in num["episodios"] if e["quadro"] == q and tem_ou_pub(e) and not ja(e)] for q in num["quadros"]}
    ordem = []
    def estado_por_rede(ep, rede):
        legado = pub.get(ep, {}).get(rede)
        observado = verificados.get(ep, {}).get(rede)
        if legado in {"agendado", "publicado"} and observado == "nao_agendado":
            return "conflito_revisar"
        return observado or legado or "nao_verificado"

    def pode_sugerir(ep):
        estados = verificados.get(ep, {})
        return all(estados.get(p) == "nao_agendado" for p in PLAT) and not any(
            pub.get(ep, {}).get(p) in {"agendado", "publicado"} for p in PLAT
        )

    for q in QUADROS_DO_PACOTE:
        for e in filas[q]:
            if not pode_sugerir(e["id"]):
                pend.append(f"{e['id']}: não há liberação de planejamento por evidência nas quatro redes")
            ordem.append((q, e))
    for e in num["episodios"]:
        if not tem(e) and not ja(e): pend.append(f"{e['id']} {num['quadros'][e['quadro']]['nome']} {e['numero']}: sem bloco posting")
    proximo_dia = {q: primeiro_dia_slot(dia, GRADE[q], agora) for q in QUADROS_DO_PACOTE}
    for q, e in ordem:
        sugestao = None
        if pode_sugerir(e["id"]):
            sugestao = f"{proximo_dia[q]} {GRADE[q]}"
            proximo_dia[q] += dt.timedelta(days=1)
        cfg = json.load(open(R / f"episodes/{e['id']}.json")); p = cfg.get("posting"); leg = render_posting(cfg)
        nome = num["quadros"][e["quadro"]]["nome"]
        pacote.append({
            "id": e["id"], "rotulo": f"{num['quadros'][e['quadro']]['curto'].upper()} {e['numero']}", "quadro": nome, "numero": e["numero"], "titulo": e["titulo"],
            "referencia": e["referencia"], "hook": p["hook"], "resumo": p["resumo"],
            "pergunta": p["pergunta"], "hashtags": p["hashtags"],
            "legendas": {"tiktok": leg["tiktok"], "instagram": leg["instagram"], "youtube_titulo": leg["youtube_titulo"], "youtube_descricao": leg["youtube_descricao"], **({"facebook": leg["facebook"]} if "facebook" in leg else {})},
            "arquivos": "NAO VERIFICADO: link da pasta no Drive nao registrado aqui (esta no indice do Drive)",
            "sugestao_horario_brt": sugestao,
            "plataformas": {x: {"estado": estado_por_rede(e["id"], x), "link": None} for x in PLAT},
            "aprovacao_publicacao": "PENDENTE_DO_DONO"})
    pacote.sort(key=lambda x: (x["sugestao_horario_brt"] is None, x["sugestao_horario_brt"] or "", x["quadro"], x["numero"]))
    out.mkdir(parents=True, exist_ok=True)
    with (out / "pacote_v1.json").open("x", encoding="utf8") as f:
        json.dump({"versao": 1, "aviso": AVISO, "grade_brasilia": GRADE,
                   "pendencias": pend, "episodios": pacote},
                  f, ensure_ascii=False, indent=1)
    with (out / "calendario_v1.csv").open("x", newline="", encoding="utf8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["Horário sugerido (Brasília; não agendado)", "Quadro e episódio", "Título", "TikTok", "YouTube", "Instagram", "Facebook"])
        for x in pacote:
            w.writerow([x["sugestao_horario_brt"] or "", x["rotulo"], x["titulo"], *(x["plataformas"][p]["estado"] for p in PLAT)])
    print(len(pacote), "episodios;", "pendentes:", pend)

if __name__ == "__main__":
    main()
