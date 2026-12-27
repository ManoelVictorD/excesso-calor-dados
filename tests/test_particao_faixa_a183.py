"""Partição de equivalência (ISTQB CTFL 4.2.1, baseline A183, ESP-14).

Regra central: faixa_exposicao traduz o índice de 0 a 100 no rótulo de
leitura do painel. Partições sem sobreposição, incluindo as inválidas:
1 baixa abaixo de 35, 2 moderada de 35 a menos de 55, 3 alta de 55 a
menos de 75, 4 crítica de 75 a 100, 5 abaixo de zero, 6 acima de 100,
7 não finito. Cobertura declarada: 7 de 7 partições exercidas.
"""

import math

import pytest

from excesso_calor_dados.calculo import faixa_exposicao, pessoas_vulneraveis


def test_particao_baixa() -> None:
    assert faixa_exposicao(0.0) == "baixa"
    assert faixa_exposicao(34.99) == "baixa"


def test_particao_moderada() -> None:
    assert faixa_exposicao(35.0) == "moderada"
    assert faixa_exposicao(54.99) == "moderada"


def test_particao_alta() -> None:
    assert faixa_exposicao(55.0) == "alta"
    assert faixa_exposicao(74.99) == "alta"


def test_particao_critica() -> None:
    assert faixa_exposicao(75.0) == "critica"
    assert faixa_exposicao(100.0) == "critica"


def test_particao_invalida_abaixo_de_zero() -> None:
    with pytest.raises(ValueError):
        faixa_exposicao(-0.01)


def test_particao_invalida_acima_de_cem() -> None:
    with pytest.raises(ValueError):
        faixa_exposicao(100.01)


def test_particao_invalida_nao_finita() -> None:
    with pytest.raises(ValueError):
        faixa_exposicao(math.nan)
    with pytest.raises(ValueError):
        faixa_exposicao(math.inf)


def test_particoes_de_pessoas_vulneraveis() -> None:
    assert pessoas_vulneraveis(1000, 120, 80) == 200
    assert pessoas_vulneraveis(1000, 0, 0) == 0
    with pytest.raises(ValueError):
        pessoas_vulneraveis(1000, 700, 400)
    with pytest.raises(ValueError):
        pessoas_vulneraveis(0, 0, 0)
