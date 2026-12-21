"""Ingestao do microdado municipal real, quando publicado.

Contrato de entrada (CSV, delimitador virgula ou ponto e virgula):
codigo_ibge, municipio, uf, populacao, idosos_60_mais, criancas_0_4,
nivel_calor, alerta. Colunas extras sao ignoradas; coluna obrigatoria
ausente, UF desconhecida, nivel fora do dominio ou parcela maior que a
populacao reprovam o arquivo inteiro, sem descarte silencioso.
"""

from __future__ import annotations

import csv
from pathlib import Path

from .calculo import ALERTAS, NIVEIS_CALOR, UFS_BRASIL, faixa_exposicao, indice_exposicao

COLUNAS_OBRIGATORIAS = (
    "codigo_ibge",
    "municipio",
    "uf",
    "populacao",
    "idosos_60_mais",
    "criancas_0_4",
    "nivel_calor",
    "alerta",
)
LIMITE_LINHAS = 20_000


def _inteiro(valor: str, campo: str, numero: int) -> int:
    texto = valor.strip().replace(".", "").replace(" ", "")
    try:
        resultado = int(texto)
    except ValueError as erro:
        raise ValueError(f"linha {numero}: {campo} nao e inteiro: {valor!r}") from erro
    if resultado < 0:
        raise ValueError(f"linha {numero}: {campo} negativo")
    return resultado


def ler_municipios(caminho: Path) -> list[dict]:
    texto = caminho.read_text(encoding="utf-8-sig")
    primeira = texto.splitlines()[0] if texto.splitlines() else ""
    delimitador = ";" if primeira.count(";") > primeira.count(",") else ","
    linhas = list(csv.DictReader(texto.splitlines(), delimiter=delimitador))
    if not linhas:
        raise ValueError("arquivo municipal vazio")
    if len(linhas) > LIMITE_LINHAS:
        raise ValueError(f"arquivo acima do limite de {LIMITE_LINHAS} linhas")
    cabecalho = set(linhas[0].keys())
    faltantes = [c for c in COLUNAS_OBRIGATORIAS if c not in cabecalho]
    if faltantes:
        raise ValueError(f"colunas obrigatorias ausentes: {', '.join(faltantes)}")
    municipios: list[dict] = []
    codigos: set[str] = set()
    for numero, linha in enumerate(linhas, start=2):
        if any(linha[c] is None for c in COLUNAS_OBRIGATORIAS):
            raise ValueError(f"linha {numero}: campos obrigatorios ausentes")
        municipio = linha["municipio"].strip()
        if (
            not municipio
            or len(municipio) > 120
            or municipio[0] in "=+-@\t\r"
            or any(c in municipio for c in "<>\x00")
            or any(ord(c) < 32 for c in municipio)
        ):
            raise ValueError(f"linha {numero}: municipio fora do dominio seguro")
        codigo = linha["codigo_ibge"].strip()
        if not codigo.isdigit() or len(codigo) != 7:
            raise ValueError(f"linha {numero}: codigo_ibge precisa ter 7 digitos")
        if codigo in codigos:
            raise ValueError(f"linha {numero}: codigo_ibge duplicado {codigo}")
        codigos.add(codigo)
        uf = linha["uf"].strip().upper()
        if uf not in UFS_BRASIL:
            raise ValueError(f"linha {numero}: UF desconhecida {uf!r}")
        nivel = linha["nivel_calor"].strip().lower()
        alerta = linha["alerta"].strip().lower()
        if nivel not in NIVEIS_CALOR:
            raise ValueError(f"linha {numero}: nivel_calor fora do dominio {nivel!r}")
        if alerta not in ALERTAS:
            raise ValueError(f"linha {numero}: alerta fora do dominio {alerta!r}")
        populacao = _inteiro(linha["populacao"], "populacao", numero)
        idosos = _inteiro(linha["idosos_60_mais"], "idosos_60_mais", numero)
        criancas = _inteiro(linha["criancas_0_4"], "criancas_0_4", numero)
        if populacao <= 0 or idosos + criancas > populacao:
            raise ValueError(f"linha {numero}: parcelas incompativeis com a populacao")
        municipios.append(
            {
                "codigo": codigo,
                "municipio": municipio,
                "uf": uf,
                "populacao": populacao,
                "idosos_60_mais": idosos,
                "criancas_0_4": criancas,
                "nivel_calor": nivel,
                "alerta": alerta,
                "umidade_minima_pct": None,
                "origem": "microdado_publicado",
            }
        )
    return municipios


def ranquear(municipios: list[dict]) -> list[dict]:
    """Aplica o indice e ordena do mais exposto para o menos exposto."""
    if not municipios:
        raise ValueError("nada para ranquear")
    referencia = max(m["populacao"] for m in municipios)
    resultado = []
    for m in municipios:
        indice = indice_exposicao(
            nivel_calor=m["nivel_calor"],
            alerta=m["alerta"],
            populacao=m["populacao"],
            idosos_60_mais=m["idosos_60_mais"],
            criancas_0_4=m["criancas_0_4"],
            populacao_referencia=referencia,
        )
        resultado.append(
            {
                **m,
                "indice_exposicao": indice,
                "faixa": faixa_exposicao(indice),
                "pessoas_vulneraveis": m["idosos_60_mais"] + m["criancas_0_4"],
            }
        )
    resultado.sort(key=lambda m: (-m["indice_exposicao"], m["codigo"]))
    for posicao, item in enumerate(resultado, start=1):
        item["posicao"] = posicao
    return resultado
