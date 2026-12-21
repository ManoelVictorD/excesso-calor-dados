import random

import pytest

from excesso_calor_dados.calculo import faixa_exposicao, indice_exposicao


def test_fuzz_indice_sempre_no_intervalo():
    rng = random.Random(42)  # noqa: S311 - fuzz deterministico
    for _ in range(500):
        populacao = rng.randint(100, 2_000_000)
        idosos = rng.randint(0, populacao // 3)
        criancas = rng.randint(0, populacao // 8)
        valor = indice_exposicao(
            nivel_calor=rng.choice(["sem_alerta", "moderado", "severo", "extremo"]),
            alerta=rng.choice(["sem_alerta", "amarelo", "laranja", "vermelho"]),
            populacao=populacao, idosos_60_mais=idosos, criancas_0_4=criancas,
            populacao_referencia=2_000_000)
        assert 0 <= valor <= 100
        assert faixa_exposicao(valor) in {"baixa", "moderada", "alta", "critica"}


def test_fuzz_entradas_absurdas_reprovam():
    rng = random.Random(7)  # noqa: S311 - fuzz deterministico
    for _ in range(100):
        with pytest.raises(ValueError):
            indice_exposicao(nivel_calor="extremo", alerta="vermelho",
                             populacao=rng.randint(1, 1000),
                             idosos_60_mais=rng.randint(1001, 9999),
                             criancas_0_4=0, populacao_referencia=10_000)
