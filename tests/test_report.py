import json
from pathlib import Path

from excesso_calor_dados.demo import gerar_municipios_demo
from excesso_calor_dados.ingestao import ranquear
from excesso_calor_dados.report import renderizar_dados_painel, renderizar_relatorio

RAIZ = Path(__file__).resolve().parents[1]


def test_renderizar(tmp_path):
    metricas = json.loads((RAIZ / "data" / "processed" / "metricas.json").read_text())
    relatorio = renderizar_relatorio(metricas, tmp_path)
    texto = relatorio.read_text(encoding="utf-8")
    assert "446" in texto and "147" in texto and "<script" not in texto
    ranking = ranquear(gerar_municipios_demo(20261221))
    dados = renderizar_dados_painel(metricas, ranking, tmp_path)
    assert dados.read_text(encoding="utf-8").startswith("window.DADOS_CALOR = ")
