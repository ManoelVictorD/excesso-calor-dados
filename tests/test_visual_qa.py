"""QA visual: screenshot desktop, tablet e mobile com baseline.

Viewports do gate: desktop 1440x900, tablet 768x1024 e mobile
390x844, mais estreito 320x720 de conferencia. O screenshot real e
comparado pixel a pixel em scripts/visual_regression.py, rodado no
CI com console zero em scripts/check_console.py. Aqui a suite cobra
baseline versionada, dimensao exata e comando presente, para o gate
nunca virar mencao em documento.
"""

import struct
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
BASELINES = RAIZ / "tests" / "visual-baselines"
VIEWPORTS = {
    "desktop": (1440, 900),
    "tablet": (768, 1024),
    "mobile": (390, 844),
    "estreito": (320, 720),
}


def _dimensao_png(caminho):
    cabecalho = caminho.read_bytes()[:24]
    assert cabecalho[:8] == b"\x89PNG\r\n\x1a\n", caminho
    largura, altura = struct.unpack(">II", cabecalho[16:24])
    return largura, altura


def test_screenshot_baselines_desktop_tablet_mobile():
    for nome, dimensao in VIEWPORTS.items():
        caminho = BASELINES / f"{nome}.png"
        assert caminho.exists(), nome
        assert _dimensao_png(caminho) == dimensao, nome
        assert caminho.stat().st_size > 5000, nome


def test_comando_de_regressao_visual_e_console_no_ci():
    regressao = (RAIZ / "scripts" / "visual_regression.py").read_text(encoding="utf-8")
    assert "screenshot" in regressao
    for nome in ("desktop", "tablet", "mobile"):
        assert nome in regressao
    for largura in ("1440", "768", "390"):
        assert largura in regressao
    console = (RAIZ / "scripts" / "check_console.py").read_text(encoding="utf-8")
    assert "pageerror" in console
    ci = (RAIZ / ".github" / "workflows" / "ci.yml").read_text(encoding="utf-8")
    assert "check_console.py" in ci
    assert "visual_regression.py" in ci
