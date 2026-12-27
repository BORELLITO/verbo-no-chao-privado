"""Trava de higiene da documentacao (repo PUBLICO): sem segredos e com a entrada unica presente."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OBRIGATORIOS = [
    "docs/00_LEIA_PRIMEIRO.md", "docs/01_ESTADO_ATUAL.md", "docs/02_FLUXO_DE_PRODUCAO.md",
    "docs/03_AGENTES_E_PAPEIS.md", "docs/04_TRAVAS_E_SEGURANCA.md", "docs/05_REGRAS_DO_DONO.md",
    "docs/06_MEMORIA_E_ECONOMIA_DE_TOKENS.md", "docs/07_AUDITORIA_20261207.md",
    "docs/INDICE_DOCS_PROJETO.md", "CLAUDE.md",
]
PADROES = [r"ghp_[A-Za-z0-9]{20,}", r"github_pat_[A-Za-z0-9_]{20,}", r"sk_[a-f0-9]{24,}", r"EAA[A-Za-z0-9]{40,}",
           r"AIza[0-9A-Za-z_\-]{30,}", r"-----BEGIN [A-Z ]*PRIVATE KEY-----", r"(?i)(api[_-]?key|token|secret)\s*[:=]\s*['\"]?[A-Za-z0-9_\-]{24,}"]


def _alvos():
    arqs = [ROOT / "CLAUDE.md", ROOT / "README.md", ROOT / "README_PRIVADO.md"]
    arqs += sorted((ROOT / "docs").glob("*.md"))
    return [a for a in arqs if a.exists()]


def test_docs_obrigatorios_existem():
    faltando = [p for p in OBRIGATORIOS if not (ROOT / p).exists()]
    assert not faltando, faltando


def test_docs_sem_segredos():
    achados = []
    for arq in _alvos():
        texto = arq.read_text(encoding="utf8", errors="ignore")
        for pad in PADROES:
            if re.search(pad, texto):
                achados.append((arq.name, pad))
    assert not achados, achados


def test_entrada_unica_aponta_para_estado():
    t = (ROOT / "docs/00_LEIA_PRIMEIRO.md").read_text(encoding="utf8")
    assert "01_ESTADO_ATUAL.md" in t and "PÚBLICO" in t


def test_protocolo_de_inicio_e_hook():
    import json
    c = (ROOT / "CLAUDE.md").read_text(encoding="utf8")
    assert "PROTOCOLO OBRIGAT" in c and "MEM" in c and "git pull" in c
    s = json.loads((ROOT / ".claude/settings.json").read_text(encoding="utf8"))
    cmd = json.dumps(s["hooks"]["SessionStart"])
    assert "docs/00_LEIA_PRIMEIRO.md" in cmd and "docs/01_ESTADO_ATUAL.md" in cmd


def test_registro_de_trilhas_sem_conflito_e_completo():
    """Trava: nenhuma trilha em dois episodios e todo episodio numerado tem trilha registrada."""
    import json
    reg = json.loads((ROOT / "contracts/vnc_clip_registry_v1.json").read_text(encoding="utf8"))
    por_trilha = {}
    for m in reg["music_used"]:
        por_trilha.setdefault(str(m.get("id") or m.get("mixkit_id")), set()).add(m["episode"])
    assert {k: v for k, v in por_trilha.items() if len(v) > 1} == {}
    num = json.loads((ROOT / "contracts/vnc_numeracao_v1.json").read_text(encoding="utf8"))
    com_trilha = {m["episode"] for m in reg["music_used"]} | {f.stem[4:] for f in ROOT.glob("contracts/som_E*.json")}   # do FORA 31 em diante a trilha e composta (som/)
    # so exige trilha de episodio que ja tem voz persistida (episodio em producao ainda nao escolheu musica: nao deixa o CI vermelho)
    faltando = [e["id"] for e in num["episodios"] if e["id"] not in com_trilha and (ROOT / "assets" / "voice" / f"{e['id']}.mp3").exists()]
    assert not faltando, faltando


def test_workflows_so_chamam_o_motor_vnc():
    """Motor unico: workflows operacionais so executam agents.vnc_* (e e01_sync_check). Os pacotes legados (orchestrator, engine, qa, rights, media, editorial, e01_*) nao entram no fluxo de producao."""
    import glob
    wf = "\n".join(l for f in glob.glob(str(ROOT / ".github/workflows/*.yml")) for l in Path(f).read_text(encoding="utf8").splitlines() if "python" in l)   # so comandos executados (ignora gatilhos de caminho)
    for legado in ("orchestrator", "engine.", "qa.release", "qa.clean", "rights.", "editorial.", "e01_ltx", "e01_v2", "e01_v3", "e01_voice", "onnx_byte", "wav_normal"):
        assert legado not in wf, legado


def test_docs_vigentes_nao_mandam_usar_o_visual_antigo():
    """Os textos lidos no inicio de toda sessao nao podem contradizer o visual aprovado em 23/12/2026."""
    for f in ("CLAUDE.md", "docs/00_LEIA_PRIMEIRO.md", "docs/01_ESTADO_ATUAL.md", "docs/05_REGRAS_DO_DONO.md", "docs/09_RECEITA_UM_EPISODIO.md", "docs/17_INSTRUCOES_DO_PROJETO.md"):
        t = (ROOT / f).read_text(encoding="utf8")
        assert "motores/" in t, f"{f} nao aponta para os motores"
        for ruim in ("só paisagem filmada real", "stock filmado", "somente HISTÓRIAS DA BÍBLIA, exclusivamente", "IG_TOKEN inválido"): assert ruim not in t, f"{f}: {ruim}"


def test_estado_curto():
    """O hook imprime o estado em toda sessao: historico vai para docs/arquivo."""
    assert (ROOT / "docs/01_ESTADO_ATUAL.md").stat().st_size < 12000, "arquivar o que passou em docs/arquivo/"
