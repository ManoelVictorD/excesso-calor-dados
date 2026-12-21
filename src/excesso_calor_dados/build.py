"""Pipeline de construcao: valida, calcula em DuckDB e Polars e confere.

Os dois motores calculam os mesmos agregados por caminhos
independentes; divergencia reprova a construcao. Saidas versionadas:
data/processed/metricas.json, agregados_demo.csv e .parquet. O banco
DuckDB gerado nao e commitado.
"""

from __future__ import annotations

import csv
import json
from pathlib import Path

import duckdb
import polars as pl

from .demo import gerar_municipios_demo
from .ingestao import ranquear
from .validate import validar_manifesto, validar_recortes

RAIZ = Path(__file__).resolve().parents[2]


def _agregados_polars(ranking: list[dict]) -> dict:
    quadro = pl.DataFrame(ranking)
    por_uf = (
        quadro.group_by("uf")
        .agg(
            pl.len().alias("municipios"),
            pl.col("populacao").sum().alias("populacao"),
            pl.col("pessoas_vulneraveis").sum().alias("pessoas_vulneraveis"),
            pl.col("indice_exposicao").mean().round(2).alias("indice_medio"),
        )
        .sort("uf")
    )
    por_nivel = (
        quadro.group_by("nivel_calor")
        .agg(pl.len().alias("municipios"), pl.col("populacao").sum().alias("populacao"))
        .sort("nivel_calor")
    )
    return {
        "por_uf": por_uf.to_dicts(),
        "por_nivel": por_nivel.to_dicts(),
        "populacao_total": int(quadro["populacao"].sum()),
        "vulneraveis_total": int(quadro["pessoas_vulneraveis"].sum()),
    }


def _agregados_duckdb(ranking: list[dict], caminho_banco: Path) -> dict:
    conexao = duckdb.connect(str(caminho_banco))
    try:
        conexao.execute("DROP TABLE IF EXISTS municipios_demo")
        conexao.execute(
            "CREATE TABLE municipios_demo (codigo VARCHAR, municipio VARCHAR, uf VARCHAR,"
            " populacao BIGINT, idosos_60_mais BIGINT, criancas_0_4 BIGINT,"
            " nivel_calor VARCHAR, alerta VARCHAR, umidade_minima_pct INTEGER,"
            " origem VARCHAR, indice_exposicao DOUBLE, faixa VARCHAR,"
            " pessoas_vulneraveis BIGINT, posicao INTEGER)"
        )
        conexao.executemany(
            "INSERT INTO municipios_demo VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
            [
                (
                    m["codigo"],
                    m["municipio"],
                    m["uf"],
                    m["populacao"],
                    m["idosos_60_mais"],
                    m["criancas_0_4"],
                    m["nivel_calor"],
                    m["alerta"],
                    m["umidade_minima_pct"],
                    m["origem"],
                    m["indice_exposicao"],
                    m["faixa"],
                    m["pessoas_vulneraveis"],
                    m["posicao"],
                )
                for m in ranking
            ],
        )
        por_uf = conexao.execute(
            "SELECT uf, count(*) AS municipios, sum(populacao) AS populacao,"
            " sum(pessoas_vulneraveis) AS pessoas_vulneraveis,"
            " round(avg(indice_exposicao), 2) AS indice_medio"
            " FROM municipios_demo GROUP BY uf ORDER BY uf"
        ).fetchall()
        por_nivel = conexao.execute(
            "SELECT nivel_calor, count(*) AS municipios, sum(populacao) AS populacao"
            " FROM municipios_demo GROUP BY nivel_calor ORDER BY nivel_calor"
        ).fetchall()
        total = conexao.execute(
            "SELECT sum(populacao), sum(pessoas_vulneraveis) FROM municipios_demo"
        ).fetchone() or (0, 0)
    finally:
        conexao.close()
    return {
        "por_uf": [
            {
                "uf": uf,
                "municipios": int(municipios),
                "populacao": int(populacao),
                "pessoas_vulneraveis": int(vulneraveis),
                "indice_medio": float(indice),
            }
            for uf, municipios, populacao, vulneraveis, indice in por_uf
        ],
        "por_nivel": [
            {"nivel_calor": nivel, "municipios": int(mun), "populacao": int(pop)}
            for nivel, mun, pop in por_nivel
        ],
        "populacao_total": int(total[0]),
        "vulneraveis_total": int(total[1]),
    }


def construir(raiz: Path = RAIZ) -> dict:
    recortes = validar_recortes(raiz / "data" / "raw" / "recortes.csv")
    manifesto = validar_manifesto(raiz / "data" / "raw" / "manifest.json")
    demo = gerar_municipios_demo(manifesto["semente_demonstracao"])
    ranking = ranquear(demo)

    processado = raiz / "data" / "processed"
    processado.mkdir(parents=True, exist_ok=True)
    via_polars = _agregados_polars(ranking)
    via_duckdb = _agregados_duckdb(ranking, processado / "excesso-calor.duckdb")
    # Contagens e somas conferem exatas; a media do indice admite 0,01 de
    # tolerancia porque DuckDB e Polars arredondam metades de forma distinta.
    medias_ok = all(
        abs(a["indice_medio"] - b["indice_medio"]) <= 0.011
        for a, b in zip(via_polars["por_uf"], via_duckdb["por_uf"], strict=True)
    )
    sem_media = [
        {k: v for k, v in linha.items() if k != "indice_medio"}
        for linha in via_polars["por_uf"]
    ]
    sem_media_duck = [
        {k: v for k, v in linha.items() if k != "indice_medio"}
        for linha in via_duckdb["por_uf"]
    ]
    if (
        not medias_ok
        or sem_media != sem_media_duck
        or via_polars["por_nivel"] != via_duckdb["por_nivel"]
        or via_polars["populacao_total"] != via_duckdb["populacao_total"]
        or via_polars["vulneraveis_total"] != via_duckdb["vulneraveis_total"]
    ):
        raise RuntimeError("DuckDB e Polars divergiram nos agregados da demonstracao")

    publicados = {
        linha["recorte"]: float(linha["valor"])
        for linha in recortes
        if linha["status"] == "publicado"
    }
    metricas = {
        "fontes": manifesto["fontes"],
        "recorte_declarado": manifesto["recorte_declarado"],
        "validade_ate": manifesto["validade_ate"],
        "publicados": publicados,
        "recortes": recortes,
        "demonstracao": {
            "origem": "demonstracao_sintetica",
            "semente": manifesto["semente_demonstracao"],
            "municipios": len(ranking),
            "populacao_total": via_polars["populacao_total"],
            "pessoas_vulneraveis_total": via_polars["vulneraveis_total"],
            "por_uf": via_polars["por_uf"],
            "por_nivel": via_polars["por_nivel"],
            "topo_ranking": ranking[:10],
        },
        "cross_check": "duckdb_e_polars_conferem",
    }
    (processado / "metricas.json").write_text(
        json.dumps(metricas, ensure_ascii=False, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    campos = list(ranking[0].keys())
    with (processado / "agregados_demo.csv").open("w", newline="", encoding="utf-8") as arq:
        escritor = csv.DictWriter(arq, fieldnames=campos, lineterminator="\n")
        escritor.writeheader()
        escritor.writerows(ranking)
    pl.DataFrame(ranking).write_parquet(processado / "agregados_demo.parquet")
    return metricas
