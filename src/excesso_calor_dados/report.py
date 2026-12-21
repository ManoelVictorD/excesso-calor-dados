"""Relatorio estatico sem JavaScript e dados do painel interativo."""

from __future__ import annotations

import html
import json
from pathlib import Path

from .build import RAIZ


def _fmt(valor: float) -> str:
    return f"{valor:,.0f}".replace(",", ".")


def renderizar_relatorio(metricas: dict, raiz: Path = RAIZ) -> Path:
    publicados = metricas["publicados"]
    linhas_recortes = "".join(
        "<tr>"
        f"<td>{html.escape(r['descricao'])}</td>"
        f"<td>{html.escape(r['valor'] or 'nao publicado')}</td>"
        f"<td>{html.escape(r['status'])}</td>"
        f"<td>{html.escape(r['fonte'])}, {html.escape(r['data_fonte'])}</td>"
        "</tr>"
        for r in metricas["recortes"]
    )
    topo = "".join(
        "<tr>"
        f"<td>{m['posicao']}</td><td>{html.escape(m['municipio'])} ({m['uf']})</td>"
        f"<td>{m['indice_exposicao']:.2f}</td><td>{html.escape(m['faixa'])}</td>"
        f"<td>{_fmt(m['pessoas_vulneraveis'])}</td>"
        "</tr>"
        for m in metricas["demonstracao"]["topo_ranking"]
    )
    pagina = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'unsafe-inline'; img-src data:; base-uri 'none'; form-action 'none'">
<title>Excesso de Calor em Dados: relatorio</title>
<style>
body{{font-family:Georgia,serif;background:#fbf0dc;color:#3b2314;margin:0;padding:2rem 1rem}}
main{{max-width:62rem;margin:0 auto}}h1{{color:#c33a12;font-size:2.2rem}}
table{{border-collapse:collapse;width:100%;background:#fff8ec;margin:1rem 0}}
th,td{{border:1px solid #d9b98a;padding:.5rem;text-align:left}}
.aviso{{border-left:.4rem solid #e8910c;padding:.5rem 1rem;background:#fff8ec}}
</style>
</head>
<body>
<main>
<h1>Quem esta mais exposto ao calor severo</h1>
<p>Em 14/12/2026, o Painel de Excesso de Calor do Ministerio da Saude
mostrava <strong>{_fmt(publicados['municipios_calor_severo_extremo'])} municipios</strong>
em calor severo ou extremo. Em 19/12/2026, o INMET manteve alerta
vermelho de onda de calor para
<strong>{_fmt(publicados['municipios_alerta_vermelho'])} municipios</strong>
de BA, TO, PI, MG e GO. Sao recortes diferentes, de fontes e datas
diferentes: a sobreposicao entre os dois conjuntos nao foi publicada,
entao os totais nunca sao somados neste projeto.</p>
<p class="aviso">O ranking abaixo usa serie de demonstracao sintetica,
com semente declarada, porque o microdado municipal cruzado com
populacao e faixa etaria ainda nao foi publicado. Nenhum municipio
real aparece no ranking de demonstracao.</p>
<h2>Recortes declarados</h2>
<table><thead><tr><th>Recorte</th><th>Valor</th><th>Status</th><th>Fonte e data</th></tr></thead>
<tbody>{linhas_recortes}</tbody></table>
<h2>Topo do ranking de demonstracao</h2>
<table><thead><tr><th>Posicao</th><th>Municipio</th><th>Indice</th><th>Faixa</th><th>Pessoas vulneraveis</th></tr></thead>
<tbody>{topo}</tbody></table>
<p>Recorte valido ate {html.escape(metricas['validade_ate'])}. Pipeline
reproduzivel com DuckDB e Polars conferindo os mesmos agregados.</p>
</main>
</body>
</html>
"""
    destino = raiz / "report" / "index.html"
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_text(pagina, encoding="utf-8")
    return destino


def renderizar_dados_painel(metricas: dict, ranking: list[dict], raiz: Path = RAIZ) -> Path:
    dados = {
        "publicados": metricas["publicados"],
        "recortes": metricas["recortes"],
        "validade_ate": metricas["validade_ate"],
        "ranking_demo": ranking,
    }
    destino = raiz / "docs" / "data.js"
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_text(
        "window.DADOS_CALOR = "
        + json.dumps(dados, ensure_ascii=False, sort_keys=True)
        + ";\n",
        encoding="utf-8",
    )
    return destino
