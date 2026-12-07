from tools import vnc_inicio as I, vnc_extrair_log as X


def test_musicas_livres_excluem_usadas():
    usadas = {"18"}
    assert not {m["mixkit_id"] for m in I.musicas_livres()} & {str(m.get("mixkit_id")) for m in __import__("json").loads((I.ROOT / "contracts/vnc_clip_registry_v1.json").read_text(encoding="utf8"))["music_used"]}
    assert I.musicas_livres(), "banco de musicas livres esgotado: rodar music_list e atualizar contracts/vnc_music_candidates.json"
    assert "18" in usadas


def test_extrair_log_padroes():
    assert X.PAT["video"].search("x VNC_MASTER_B64 12 QUJD").group(2) == "QUJD"
    assert X.PAT["capa"].search("VNC_COVERB64 vertical 3 QUJD").group(1) == "3"


def test_painel_roda(capsys):
    assert I.painel() == 0
    assert "LEIA PRIMEIRO" in capsys.readouterr().out
