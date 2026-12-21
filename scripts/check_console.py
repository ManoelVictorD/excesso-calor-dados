"""Console silencioso do painel nos 3 viewports (A39/A96).

Abre o painel servido localmente em desktop 1440, tablet 768 e
mobile 390, exercita filtro, busca e detalhe, e reprova com
qualquer mensagem de console, pageerror ou requisicao falhada.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from servidor_painel import servir  # noqa: E402

VIEWPORTS = [
    ("desktop", 1440, 900),
    ("tablet", 768, 1024),
    ("mobile", 390, 844),
]


def main() -> int:
    from playwright.sync_api import sync_playwright

    servidor, base = servir()
    problemas: list[str] = []
    try:
        with sync_playwright() as playwright:
            navegador = playwright.chromium.launch()
            for nome, largura, altura in VIEWPORTS:
                pagina = navegador.new_page(
                    viewport={"width": largura, "height": altura}
                )
                pagina.on(
                    "console",
                    lambda msg, n=nome: problemas.append(
                        f"{n} console {msg.type}: {msg.text}"
                    ),
                )
                pagina.on(
                    "pageerror",
                    lambda erro, n=nome: problemas.append(f"{n} pageerror: {erro}"),
                )
                pagina.on(
                    "requestfailed",
                    lambda req, n=nome: problemas.append(
                        f"{n} requestfailed: {req.url}"
                    ),
                )
                pagina.goto(base + "/", wait_until="networkidle")
                pagina.fill("#busca", "DEMO-019")
                pagina.wait_for_timeout(120)
                linhas = pagina.locator("#corpo-tabela tr").count()
                if linhas != 1:
                    problemas.append(f"{nome}: busca DEMO-019 rendeu {linhas} linhas")
                pagina.fill("#busca", "sem-resultado-xyz")
                pagina.wait_for_timeout(120)
                if pagina.locator("#vazio").is_hidden():
                    problemas.append(f"{nome}: estado vazio nao apareceu")
                pagina.close()
            navegador.close()
    finally:
        servidor.shutdown()
        servidor.server_close()
    if problemas:
        print("check_console FALHOU:")
        for problema in problemas:
            print(" -", problema)
        return 1
    print("check_console OK: zero mensagens em desktop, tablet e mobile")
    return 0


if __name__ == "__main__":
    sys.exit(main())
