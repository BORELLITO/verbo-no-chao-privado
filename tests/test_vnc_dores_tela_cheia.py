"""TRAVA DA TELA CHEIA. Dono, 30/12/2026 21:33 ("a pintura deve ocupar o video todo") e 31/12/2026 05:28 ("Aprovado... integrar as regras, travas").
Historico: em 30/12 21:26 valia so na Cena a cena do DORES; desde 31/12 05:28 vale nas seis montagens de DORES e de HISTORIAS, e a mesa do FORA e forrada."""
import json
import re
from pathlib import Path
R = Path(__file__).resolve().parents[1]
ler = lambda f: (R / "motores" / f).read_text(encoding="utf8")


def test_dores_pinta_ate_o_fim_em_todas_as_montagens():
    js = ler("dores_luz/motor.js")
    assert re.search(r"window\.montar=.*CHEIA=1;", js) and "CHEIA=(p.montagem" not in js, "a tela cheia vale nas seis montagens"
    assert "(1920-Y-" in js and ",1,2.1)" in js and "cresce(c,c.arqs.p,Y)" in js, "cresce em volta da luz ate a base passar de 1920, no maximo 2,1 vezes"


def test_historias_pinta_ate_o_fim_em_todas_as_montagens():
    js = ler("historias_pintura/motor.js")
    assert re.search(r"window\.montar=.*AL=1920;", js) and re.search(r"[,;]HV=1920;", js), "a pintura ocupa os 1920 px nas seis montagens"


def test_pe_do_quadro_nao_escurece_demais():
    """Atras da legenda, no maximo 60% de escuro: a pintura tem de continuar visivel ate embaixo."""
    alto = re.search(r"\.som\.alto\{background:linear-gradient\((.*?)\)\}", ler("dores_luz/motor.css")).group(1)
    assert max(int(a, 16) for a in re.findall(r"#[0-9a-f]{6}([0-9a-f]{2})", alto)) <= 153, "voltou o fade escuro no pe do quadro"


def test_mesa_do_fora_forrada():
    from motores.travas import tela_cheia
    f = {"motor": "fora_mesa", "tela_cheia": 1, "cenas": {"S01": {"estacao": "a", "elementos": [{"e": "tira"}]}}}
    assert tela_cheia(f) and not tela_cheia({**f, "cenas": {"S01": {"estacao": "a", "elementos": [{"e": "estampa"}, {"e": "tira"}]}}})
    assert not tela_cheia({**f, "tela_cheia": None}), "plano antigo ja aprovado nao e reprovado"


def test_planos_do_estoque_marcados_passam_na_trava():
    from motores.travas import tela_cheia
    for f in sorted((R / "contracts").glob("arte_E*.json")):
        p = json.loads(f.read_text(encoding="utf8"))
        if p.get("tela_cheia"): assert tela_cheia(p) == [], f.name
