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
