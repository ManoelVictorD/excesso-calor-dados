import pytest

from excesso_calor_dados.calculo import (
    Pesos,
    faixa_exposicao,
    indice_exposicao,
    pessoas_vulneraveis,
)

BASE = dict(nivel_calor="extremo", alerta="vermelho", populacao=100_000,
            idosos_60_mais=20_000, criancas_0_4=6_000, populacao_referencia=100_000)


def test_indice_maximo_perto_de_cem():
    valor = indice_exposicao(**{**BASE, "idosos_60_mais": 35_000, "criancas_0_4": 12_000})
    assert valor == 100.0


def test_sem_calor_e_sem_alerta_indice_baixo():
    valor = indice_exposicao(**{**BASE, "nivel_calor": "sem_alerta", "alerta": "sem_alerta",
                                "idosos_60_mais": 5_000, "criancas_0_4": 2_000})
    assert valor < 35


def test_extremo_maior_que_severo_maior_que_moderado():
    valores = [indice_exposicao(**{**BASE, "nivel_calor": n})
               for n in ("moderado", "severo", "extremo")]
    assert valores == sorted(valores) and len(set(valores)) == 3


def test_mais_idosos_aumenta_indice():
    assert indice_exposicao(**{**BASE, "idosos_60_mais": 30_000}) > indice_exposicao(**BASE)


def test_peso_idosos_muda_resultado():
    assert indice_exposicao(**BASE, pesos=Pesos(idosos=0)) != indice_exposicao(**BASE)


@pytest.mark.parametrize("mudanca", [
    {"nivel_calor": "inferno"}, {"alerta": "preto"}, {"populacao": 0},
    {"idosos_60_mais": 90_000, "criancas_0_4": 20_000},
    {"populacao_referencia": 10}, {"idosos_60_mais": -1},
])
def test_entradas_invalidas(mudanca):
    with pytest.raises(ValueError):
        indice_exposicao(**{**BASE, **mudanca})


def test_pesos_invalidos():
    with pytest.raises(ValueError):
        indice_exposicao(**BASE, pesos=Pesos(calor=-1))
    with pytest.raises(ValueError):
        indice_exposicao(**BASE, pesos=Pesos(0, 0, 0, 0, 0))


@pytest.mark.parametrize("valor,esperado", [
    (100, "critica"), (75, "critica"), (74.99, "alta"), (55, "alta"),
    (54.9, "moderada"), (35, "moderada"), (34.9, "baixa"), (0, "baixa"),
])
def test_faixas(valor, esperado):
    assert faixa_exposicao(valor) == esperado


def test_faixa_fora_do_intervalo():
    with pytest.raises(ValueError):
        faixa_exposicao(101)


def test_pessoas_vulneraveis():
    assert pessoas_vulneraveis(1000, 200, 50) == 250
    with pytest.raises(ValueError):
        pessoas_vulneraveis(1000, 900, 200)
