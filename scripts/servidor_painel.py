"""Servidor estatico local do painel para os gates de navegador.

Serve somente a pasta docs/ em 127.0.0.1 com porta efemera. Nenhum
dado sai da maquina e nenhum cabecalho de cache mascara regressao.
"""

import functools
import http.server
import threading
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
PAINEL = RAIZ / "docs"


class _Manipulador(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args):  # silencio: gate nao e log de acesso
        pass

    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()


def servir():
    """Sobe o servidor em fio proprio e devolve (servidor, url_base)."""
    manipulador = functools.partial(_Manipulador, directory=str(PAINEL))
    servidor = http.server.ThreadingHTTPServer(("127.0.0.1", 0), manipulador)
    fio = threading.Thread(target=servidor.serve_forever, daemon=True)
    fio.start()
    return servidor, f"http://127.0.0.1:{servidor.server_address[1]}"
