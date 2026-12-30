"""Troca do video do estoque pela versao refeita, depois do ok do dono (29/12/2026). So registra; quem envia sao o vnc-media e a etapa guardar.
  python tools/vnc_trocar.py registrar <EP> <run do vnc-arte> <pasta com video.mp4, capa.jpg, legenda.srt> "<frase e hora do ok>"
  python tools/vnc_trocar.py ids <EP> <public_id do video> <public_id da capa>
  python tools/vnc_trocar.py capa <EP> <public_id novo> "<frase e hora do ok>"      so a capa
Plano e som novos vem de prototipos/melhoria_estoque/. O plano antigo fica em prototipos/melhoria_estoque/originais/ e os ids antigos no historico: a volta e sempre possivel."""
import datetime, json, shutil, sys
from pathlib import Path
R = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(R))
ler = lambda p: json.loads(p.read_text(encoding="utf8"))
def gravar(p, d): p.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf8")


def registrar(ep, run, pasta, frase, root=R):
    from tools import vnc_linha as L
    D, o = root / "prototipos/melhoria_estoque", root / "prototipos/melhoria_estoque/originais"; o.mkdir(parents=True, exist_ok=True); P = Path(pasta); atual = root / f"contracts/arte_{ep}.json"
    if not str(run).isdigit(): raise SystemExit("run precisa ser o numero da execucao")
    for f in (D / f"arte_{ep}.json", D / f"som_{ep}.json", P / "video.mp4", P / "capa.jpg", P / "legenda.srt"):
        if not f.exists(): raise SystemExit(f"falta {f}")
    if not (o / atual.name).exists(): shutil.copy(atual, o / atual.name)
    som = root / f"contracts/som_{ep}.json"
    if som.exists() and not (o / som.name).exists(): shutil.copy(som, o / som.name)
    shutil.copy(D / atual.name, atual); shutil.copy(D / som.name, som); shutil.copy(P / "capa.jpg", root / f"publicacao/capas_arte/{ep}.jpg"); shutil.copy(P / "legenda.srt", root / f"publicacao/srt/{ep}.srt")
    f = root / f"data/linha/{ep}.json"; g = ler(f); m = ler(root / "publicacao/midia_v1.json"); velhos = [v[ep] for v in m.values() if isinstance(v, dict) and isinstance(v.get(ep), str)]
    q = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%MZ"); ok = {"ok": True, "run": str(run), "quando": q}
    h = (g.get("historico") or []) + [{"estado": g.get("estado"), "run_id": g.get("run_id"), "quando": g.get("quando") or q, "motivos": [f"versao anterior; trocada pela refeita com ok do dono ({frase}). Volta: {', '.join(velhos)}, plano em prototipos/melhoria_estoque/originais/"]}]
    g.update(episodio=ep, estado="PRONTO_PARA_ASSISTIR", parou_em=None, motivos=[], avisos_previa=0, modo="completo", run_id=str(run), impressao=L.impressao(ep, root), versoes=L.versoes(ep, root), etapas={k: dict(ok) for k in ("previa", "montagem", "conferencia")}, quando=q, dono_aprovou=True, aprovacao=f"dono, {frase}", drive=None, historico=h[-10:])
    g.setdefault("nome", L.nome(ep)); gravar(f, g); print("TROCA_REGISTRADA", ep, run, "| volta:", *velhos)


def ids(ep, video, capa, root=R):
    f = root / "publicacao/midia_v1.json"; s = f.read_text(encoding="utf8"); d = json.loads(s); n = 0
    for v in d.values():
        if isinstance(v, dict) and isinstance(v.get(ep), str): novo = capa if "-capa-" in v[ep] else video; s = s.replace(f'"{ep}": "{v[ep]}"', f'"{ep}": "{novo}"', 1); n += 1
    if n != 2 or "-capa-" not in capa or "-capa-" in video: raise SystemExit(f"ids fora do esperado ({n})")
    json.loads(s); f.write_text(s, encoding="utf8"); print("IDS_OK", ep, video, capa)



def capa(ep, nova, frase, root=R):
    """So a capa mudou: grava o id novo e guarda o antigo no historico. O video continua o mesmo."""
    from tools import vnc_linha as L
    f = root / "publicacao/midia_v1.json"; s = f.read_text(encoding="utf8"); velha = json.loads(s)["capas"].get(ep)
    if not velha or "-capa-" not in nova or nova.rsplit("-capa-", 1)[0] != velha.rsplit("-capa-", 1)[0]: raise SystemExit(f"{ep}: id de capa fora do esperado ({velha} -> {nova})")
    if nova == velha: print("CAPA_IGUAL", ep); return
    s = s.replace(f'"{ep}": "{velha}"', f'"{ep}": "{nova}"', 1); json.loads(s); f.write_text(s, encoding="utf8"); g = root / f"data/linha/{ep}.json"
    if g.exists():
        d = ler(g); q = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%MZ"); d["historico"] = ((d.get("historico") or []) + [{"estado": d.get("estado"), "run_id": d.get("run_id"), "quando": q, "motivos": [f"so a capa trocada ({frase}). Volta: {velha}"]}])[-10:]
        if d.get("impressao"): d["impressao"]["capa"] = L.impressao(ep, root)["capa"]
        gravar(g, d)
    print("CAPA_OK", ep, nova, "| volta:", velha)


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["registrar"] and len(a) == 5: registrar(*a[1:])
    elif a[:1] == ["ids"] and len(a) == 4: ids(*a[1:])
    elif a[:1] == ["capa"] and len(a) == 4: capa(*a[1:])
    else: sys.exit(__doc__)
