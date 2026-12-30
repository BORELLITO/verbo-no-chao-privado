"""Dono, 29/12/2026 21:06: o escuro do topo estava exagerado e por cima da imagem. No FORA, nada de faixa nem mancha atras da logo."""
import re
from pathlib import Path

F = Path(__file__).resolve().parents[1] / "motores/fora_mesa"


def test_sem_faixa_no_topo():
    js = F.joinpath("motor.js").read_text(encoding="utf8")
    assert not re.search(r"width:1080px;height:\d+px;background:linear-gradient", js), "voltou uma faixa de lado a lado no topo"
    assert "v.src='logo.png'" in js and "FIM-2.95" in js, "o contorno da logo e a silhueta dela e some quando a logo desce"


def test_sem_mancha_redonda_atras_da_logo():
    css = F.joinpath("motor.css").read_text(encoding="utf8")
    assert "#lgs{display:none}" in css
    assert re.search(r"#veu\{width:226px;left:427px;top:86px", css), "o contorno tem o tamanho e o lugar da logo"


def test_mural_nada_da_linha_de_cima_chega_na_logo():
    """29/12/2026: sem a faixa, as tiras e a pagina da linha de cima apareciam por cima da logo no mural. A linha de baixo fica longe o bastante."""
    js = F.joinpath("motor.js").read_text(encoding="utf8"); my = int(re.search(r"MY=(\d+)", js).group(1))
    assert 350 + 900 - my <= 0, "a pagina da linha de cima (y 350, ate 900 de altura) entra no quadro da linha de baixo"
