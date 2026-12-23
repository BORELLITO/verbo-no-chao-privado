import json, shutil
from pathlib import Path
from agents import vnc_prevoice as PV, vnc_script_review as R

ROOT = Path(__file__).resolve().parent.parent


def clone(tmp_path, voz=False):
    for d in ("episodes", "contracts"):
        shutil.copytree(ROOT / d, tmp_path / d)
    (tmp_path / "assets" / "voice").mkdir(parents=True)
    if voz: (tmp_path / "assets" / "voice" / "E20.mp3").write_bytes(b"x")
    return tmp_path


def ok_args(root):
    ref, ara = R._ara_contrato(PV._cfg("E20", root), root)
    return {"revisor": "rev", "veredito": "APROVADO", "ara": ara, "pontuacao": "sim", "fontes": ["https://exemplo.org/ara"], "sensiveis": ["S03", "S08"]}


def test_sem_protocolo_v2_bloqueia_antes_da_voz(tmp_path):
    r = clone(tmp_path); cfg = PV._cfg("E20", r)
    ok, why = R.revisao_independente("E20", cfg, r)
    assert not ok and "protocolo v2" in why


def test_revisao_v2_valida_passa(tmp_path):
    r = clone(tmp_path); assert PV.review_write("E20", ok_args(r), r) == []
    assert R.revisao_independente("E20", PV._cfg("E20", r), r) == (True, "ok")


def test_ara_com_pontuacao_diferente_recusa(tmp_path):
    r = clone(tmp_path); a = ok_args(r); a["ara"] = a["ara"].replace(", e,", " e")
    assert any("difere do contrato" in e for e in PV.review_write("E20", a, r))


def test_pontuacao_nao_conferida_nao_aprova(tmp_path):
    r = clone(tmp_path); a = ok_args(r); a["pontuacao"] = "nao"
    assert any("NAO conferida" in e for e in PV.review_write("E20", a, r))


def test_menos_de_duas_frases_sensiveis_recusa(tmp_path):
    r = clone(tmp_path); a = ok_args(r); a["sensiveis"] = ["S03"]
    assert any("menos de 2" in e for e in PV.review_write("E20", a, r))


def test_mudar_texto_depois_exige_nova_revisao(tmp_path):
    r = clone(tmp_path); PV.review_write("E20", ok_args(r), r)
    p = r / "episodes" / "E20.json"; d = json.loads(p.read_text(encoding="utf8"))
    d["scenes"][4]["text"] += " "  # so forma: o hash do roteiro ainda muda? nao; o por cena normaliza espacos
    d["scenes"][4]["text"] = d["scenes"][4]["text"].strip() + " hoje"
    p.write_text(json.dumps(d, ensure_ascii=False), encoding="utf8")
    ok, why = R.revisao_independente("E20", d, r)
    assert not ok and "mudou" in why


def test_voz_ja_gerada_aceita_formato_legado(tmp_path):
    r = clone(tmp_path, voz=True); assert R.revisao_independente("E20", PV._cfg("E20", r), r)[0]


def test_prompt_traz_checklist_e_ara():
    t = PV.prompt("E20"); assert "FONTE ABERTA" in t and "Ensina a criança" in t and "S0" in t


def test_gate_completo_e20_fecha():
    # A suite valida o motor com o texto versionado; a leitura externa continua no fluxo real.
    ref = "Provérbios 22:6"
    anchor = json.loads((ROOT / "contracts" / "versiculos_ancora.json").read_text(encoding="utf8"))[ref]["ARA"]

    def review(episode):
        def getter(url):
            assert "bible-api.com/" in url and "22:6-6" in url
            return json.dumps({"verses": [{"text": anchor}]}).encode("utf8")
        report = R.review(episode, getter=getter)
        assert report["checks"]["texto_biblico_verificado"]
        return report

    errs, info = PV.gate("E20", review=review, verses=lambda pedido: anchor if pedido == ref else None)
    assert errs == [], errs


def test_workflow_voz_instala_pillow():
    # o pre-voz simula legendas por pixel e exige Pillow no runner da voz
    from pathlib import Path
    y = (Path(__file__).resolve().parents[1] / ".github/workflows/vnc-voice.yml").read_text(encoding="utf-8")
    assert "pillow" in y.lower()


def test_capa_check_pega_titulo_largo():
    from agents import vnc_prevoice as P
    assert P.capa_check({"title_lines": ["Quando a ansiedade", "aperta"], "cover": {"top": ["1", 3.0]}})
    assert not P.capa_check({"title_lines": ["Quando a", "ansiedade", "aperta"], "cover": {"top": ["1", 3.0]}})
    assert P.capa_check({"title_lines": ["a"]})  # sem cover
