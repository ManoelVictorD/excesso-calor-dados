#!/usr/bin/env python3
"""Análise cross-engine: DuckDB e Polars sobre os agregados publicados."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
import duckdb
import polars as pl

if __name__ == "__main__":
    raiz = Path(__file__).resolve().parents[1]
    csv_demo = raiz / "data" / "processed" / "agregados_demo.csv"
    quadro = pl.read_csv(csv_demo)
    via_polars = quadro.group_by("faixa").agg(pl.len().alias("n")).sort("faixa").to_dicts()
    con = duckdb.connect()
    via_duckdb = [
        {"faixa": faixa, "n": int(n)}
        for faixa, n in con.execute(
            "SELECT faixa, count(*) FROM read_csv_auto(?) GROUP BY faixa ORDER BY faixa",
            [str(csv_demo)],
        ).fetchall()
    ]
    assert via_polars == via_duckdb, (via_polars, via_duckdb)
    metricas = json.loads((raiz / "data" / "processed" / "metricas.json").read_text())
    print("cross-engine confere:", via_polars, metricas["cross_check"])
