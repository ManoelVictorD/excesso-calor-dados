"""A132: contrato de dados executavel sobre a superficie real.

Qualidade de dado como expectativa que falha alto quando a fonte
muda de forma, volume ou dominio. Equivalente local ao padrao
great_expectations (expect_column_*, expect_table_*), somente com
biblioteca padrao para nao pesar o pipeline. Sem dependencia de rede
e sem superficie de API neste repo: essas classes sao N/A por
superficie inexistente, registradas na matriz de testes.
"""

import csv
import io
import json
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent

CONTRATO_RECORTES = {
    "colunas": [
        "recorte", "descricao", "valor", "unidade", "status",
        "fonte", "data_fonte", "observacao",
    ],
    "linhas_min": 7,
    "status_dominio": {"publicado", "nao_publicado", "aguardando_microdado"},
}
CONTRATO_AGREGADOS = {
    "colunas": [
        "codigo", "municipio", "uf", "populacao", "idosos_60_mais",
        "criancas_0_4", "nivel_calor", "alerta", "umidade_minima_pct",
        "origem", "indice_exposicao", "faixa", "pessoas_vulneraveis",
        "posicao",
    ],
    "linhas_min": 60,
}


def _tabela(rel):
    bruto = (RAIZ / rel).read_text(encoding="utf-8")
    linhas = list(csv.DictReader(io.StringIO(bruto)))
    return bruto, linhas


def expect_table_columns_to_match(rel, colunas):
    leitor = csv.reader(io.StringIO((RAIZ / rel).read_text(encoding="utf-8")))
    assert next(leitor) == colunas, rel


def expect_column_values_to_be_in_set(linhas, coluna, dominio):
    valores = {linha[coluna] for linha in linhas}
    assert valores <= dominio, (coluna, valores - dominio)


def test_contrato_de_dados_recortes_forma_volume_e_dominio():
    expect_table_columns_to_match(
        "data/raw/recortes.csv", CONTRATO_RECORTES["colunas"]
    )
    _, linhas = _tabela("data/raw/recortes.csv")
    assert len(linhas) >= CONTRATO_RECORTES["linhas_min"]
    expect_column_values_to_be_in_set(
        linhas, "status", CONTRATO_RECORTES["status_dominio"]
    )
    publicados = {l["recorte"]: l["valor"] for l in linhas if l["status"] == "publicado"}
    assert publicados == {
        "municipios_calor_severo_extremo": "446",
        "municipios_alerta_vermelho": "147",
    }
    # Ausencia declarada nunca vira numero: nao publicado fica vazio.
    for linha in linhas:
        if linha["status"] != "publicado":
            assert linha["valor"] == "", linha
        assert linha["fonte"] and linha["data_fonte"], linha


def test_contrato_de_dados_agregados_demonstracao_rotulada():
    expect_table_columns_to_match(
        "data/processed/agregados_demo.csv", CONTRATO_AGREGADOS["colunas"]
    )
    _, linhas = _tabela("data/processed/agregados_demo.csv")
    assert len(linhas) >= CONTRATO_AGREGADOS["linhas_min"]
    expect_column_values_to_be_in_set(
        linhas, "origem", {"demonstracao_sintetica"}
    )
    expect_column_values_to_be_in_set(
        linhas, "faixa", {"baixa", "moderada", "alta", "critica"}
    )
    for linha in linhas:
        assert linha["codigo"].startswith("DEMO-"), linha
        assert 0 <= float(linha["indice_exposicao"]) <= 100, linha
        assert int(linha["populacao"]) > 0, linha


def test_contrato_de_dados_manifesto_e_metricas():
    manifesto = json.loads((RAIZ / "data/raw/manifest.json").read_text(encoding="utf-8"))
    assert sorted(manifesto) == [
        "fontes", "recorte_declarado", "semente_demonstracao", "validade_ate",
    ]
    assert manifesto["semente_demonstracao"] == 20261221
    assert manifesto["validade_ate"] == "2027-01-15"
    assert len(manifesto["fontes"]) == 2
    metricas = json.loads(
        (RAIZ / "data/processed/metricas.json").read_text(encoding="utf-8")
    )
    assert metricas["cross_check"] == "duckdb_e_polars_conferem"
    assert metricas["publicados"] == {
        "municipios_alerta_vermelho": 147.0,
        "municipios_calor_severo_extremo": 446.0,
    }
    assert metricas["demonstracao"]["origem"] == "demonstracao_sintetica"
    assert metricas["demonstracao"]["municipios"] == 60
