from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]


def test_pagina_sem_innerhtml_e_sem_console():
    app = (RAIZ / "docs" / "app.js").read_text(encoding="utf-8")
    assert "innerHTML" not in app
    assert "console." not in app
    assert "window.top !== window.self" in app


def test_pagina_csp_e_fatos():
    html = (RAIZ / "docs" / "index.html").read_text(encoding="utf-8")
    assert "Content-Security-Policy" in html
    assert "frame-ancestors" not in html
    assert "http://" not in html
    assert "446" in html and "147" in html
    assert "14/12/2026" in html and "19/12/2026" in html
    assert "demonstração sintética" in html.lower() or "sintética" in html


def test_sem_travessao_nos_materiais():
    for caminho in list(RAIZ.rglob("*.md")) + list((RAIZ / "docs").glob("*.html")):
        if "node_modules" in caminho.parts:
            continue
        assert "—" not in caminho.read_text(encoding="utf-8"), caminho


def test_sem_residuo_do_modelo():
    proibidos = ["rodovida", "sinistro", "PRF"]
    for caminho in RAIZ.rglob("*"):
        if caminho.is_file() and caminho.suffix in {".md", ".py", ".html", ".js", ".csv", ".json"}:
            if "tests" in caminho.parts:
                continue
            texto = caminho.read_text(encoding="utf-8", errors="ignore")
            for termo in proibidos:
                assert termo not in texto, (caminho, termo)


def test_estados_e_acessibilidade():
    html = (RAIZ / "docs" / "index.html").read_text(encoding="utf-8")
    css = (RAIZ / "docs" / "styles.css").read_text(encoding="utf-8")
    assert 'aria-live="polite"' in html
    assert 'id="vazio"' in html
    assert "prefers-reduced-motion" in css
    assert ":focus-visible" in css
    assert "min-height:44px" in css


def test_relatorio_sem_script():
    relatorio = (RAIZ / "report" / "index.html").read_text(encoding="utf-8")
    assert "<script" not in relatorio
    assert "Content-Security-Policy" in relatorio
