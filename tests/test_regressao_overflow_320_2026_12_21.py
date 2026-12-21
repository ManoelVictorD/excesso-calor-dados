"""Regressão 2026-12-21 (AUD-02/A149).

Em 320px a página estourava 34px pelo link longo do repositório sem
quebra; a tabela larga (até 775px) rola só dentro da caixa focável e
nomeada, nunca na página.
"""

from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent


def test_link_longo_quebra_e_tabela_contida():
    css = (RAIZ / "docs" / "styles.css").read_text(encoding="utf-8")
    html = (RAIZ / "docs" / "index.html").read_text(encoding="utf-8")
    assert "a{overflow-wrap:anywhere}" in css
    assert ".tabela-caixa{overflow-x:auto;max-width:100%;min-width:0;" in css
    assert 'class="tabela-caixa" tabindex="0" role="region"' in html
    assert 'aria-label="Tabela de municípios rolável horizontalmente"' in html
