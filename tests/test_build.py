import json
from pathlib import Path

from excesso_calor_dados.build import construir

RAIZ = Path(__file__).resolve().parents[1]


def test_construir_cross_check(tmp_path):
    import shutil
    destino = tmp_path / "repo"
    shutil.copytree(RAIZ / "data", destino / "data")
    metricas = construir(destino)
    assert metricas["publicados"]["municipios_calor_severo_extremo"] == 446
    assert metricas["publicados"]["municipios_alerta_vermelho"] == 147
    assert metricas["cross_check"] == "duckdb_e_polars_conferem"
    assert (destino / "data" / "processed" / "agregados_demo.parquet").exists()
    salvo = json.loads((destino / "data" / "processed" / "metricas.json").read_text())
    assert salvo["demonstracao"]["municipios"] == 60


def test_metricas_commitadas_batem():
    metricas = json.loads((RAIZ / "data" / "processed" / "metricas.json").read_text())
    assert metricas["validade_ate"] == "2027-01-15"
    assert metricas["demonstracao"]["origem"] == "demonstracao_sintetica"
