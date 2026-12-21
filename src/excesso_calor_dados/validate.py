"""Validacao dos recortes publicados e do manifesto de fontes.

Regra central do projeto: fato sem fonte e data nao entra; ausencia
de dado publicado entra como status declarado, nunca como zero.
"""

from __future__ import annotations

import csv
import json
from datetime import date
from pathlib import Path

STATUS_RECORTE = frozenset({"publicado", "aguardando_microdado", "nao_publicado"})
COLUNAS_RECORTES = (
    "recorte",
    "descricao",
    "valor",
    "unidade",
    "status",
    "fonte",
    "data_fonte",
    "observacao",
)


def _ler_csv(caminho: Path) -> list[dict[str, str]]:
    with caminho.open(newline="", encoding="utf-8") as arq:
        leitor = csv.DictReader(arq)
        if leitor.fieldnames is None:
            raise ValueError(f"{caminho}: CSV sem cabecalho")
        return [dict(linha) for linha in leitor]


def validar_recortes(caminho: Path) -> list[dict[str, str]]:
    linhas = _ler_csv(caminho)
    if not linhas:
        raise ValueError("recortes.csv vazio")
    vistos: set[str] = set()
    for numero, linha in enumerate(linhas, start=2):
        for coluna in COLUNAS_RECORTES:
            if coluna not in linha:
                raise ValueError(f"recortes.csv linha {numero}: falta a coluna {coluna}")
        recorte = linha["recorte"].strip()
        if not recorte or recorte in vistos:
            raise ValueError(f"recortes.csv linha {numero}: recorte vazio ou duplicado")
        vistos.add(recorte)
        status = linha["status"].strip()
        if status not in STATUS_RECORTE:
            raise ValueError(f"recortes.csv linha {numero}: status desconhecido {status!r}")
        if not linha["fonte"].strip():
            raise ValueError(f"recortes.csv linha {numero}: fato sem fonte")
        try:
            date.fromisoformat(linha["data_fonte"].strip())
        except ValueError as erro:
            raise ValueError(
                f"recortes.csv linha {numero}: data_fonte invalida"
            ) from erro
        valor = linha["valor"].strip()
        if status == "publicado":
            if not valor:
                raise ValueError(f"recortes.csv linha {numero}: publicado sem valor")
            numero_valor = float(valor)
            if numero_valor < 0:
                raise ValueError(f"recortes.csv linha {numero}: valor negativo")
        elif valor:
            raise ValueError(
                f"recortes.csv linha {numero}: recorte {status} nao pode carregar valor; "
                "ausencia nao vira numero"
            )
    return linhas


def validar_manifesto(caminho: Path) -> dict:
    dados = json.loads(caminho.read_text(encoding="utf-8"))
    for chave in ("fontes", "recorte_declarado", "validade_ate", "semente_demonstracao"):
        if chave not in dados:
            raise ValueError(f"manifest.json sem a chave {chave}")
    if not dados["fontes"]:
        raise ValueError("manifest.json sem fontes")
    for fonte in dados["fontes"]:
        for chave in ("nome", "data", "descricao"):
            if not str(fonte.get(chave, "")).strip():
                raise ValueError(f"fonte sem {chave}: {fonte!r}")
        date.fromisoformat(fonte["data"])
    date.fromisoformat(dados["validade_ate"])
    if not isinstance(dados["semente_demonstracao"], int):
        raise ValueError("semente_demonstracao precisa ser inteiro")
    return dados


def frescor_vencido(validade_ate: str, hoje: date | None = None) -> bool:
    """True quando o recorte passou da validade e precisa de nova coleta."""
    return (hoje or date.today()) > date.fromisoformat(validade_ate)
