"""Regras de calculo da exposicao ao calor.

O indice de exposicao combina, por municipio, o nivel de calor
publicado, a parcela de idosos (60 anos ou mais), a parcela de
criancas (0 a 4 anos) e o tamanho da populacao. Os pesos sao premissas
declaradas e versionadas, nunca constantes escondidas: quem discorda
do peso muda o parametro e reproduz o ranking.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

# Nivel de calor publicado, em ordem crescente de gravidade. O valor
# numerico e uma premissa de ponderacao declarada, nao uma medida
# fisica: severo vale 1, extremo vale 2.
NIVEIS_CALOR: dict[str, float] = {
    "sem_alerta": 0.0,
    "moderado": 0.5,
    "severo": 1.0,
    "extremo": 2.0,
}

# Alerta meteorologico vigente (INMET): vermelho e o grau maximo.
ALERTAS: dict[str, float] = {
    "sem_alerta": 0.0,
    "amarelo": 0.5,
    "laranja": 1.0,
    "vermelho": 2.0,
}

UFS_BRASIL = frozenset(
    "AC AL AM AP BA CE DF ES GO MA MG MS MT PA PB PE PI PR RJ RN RO RR RS SC SE SP TO".split()
)


@dataclass(frozen=True)
class Pesos:
    """Pesos declarados do indice de exposicao (soma livre, escala 0 a 100)."""

    calor: float = 40.0
    alerta: float = 20.0
    idosos: float = 20.0
    criancas: float = 10.0
    populacao: float = 10.0

    def validar(self) -> None:
        for nome, valor in vars(self).items():
            if not math.isfinite(valor) or valor < 0:
                raise ValueError(f"peso {nome} invalido: {valor!r}")
        if sum(vars(self).values()) <= 0:
            raise ValueError("a soma dos pesos precisa ser positiva")


def _fracao(parte: float, total: float, nome: str) -> float:
    if total <= 0:
        raise ValueError(f"{nome}: populacao precisa ser positiva")
    if parte < 0 or parte > total:
        raise ValueError(f"{nome}: parcela fora do intervalo da populacao")
    return parte / total


def indice_exposicao(
    *,
    nivel_calor: str,
    alerta: str,
    populacao: int,
    idosos_60_mais: int,
    criancas_0_4: int,
    populacao_referencia: int,
    pesos: Pesos | None = None,
) -> float:
    """Indice de 0 a 100. Maior significa mais gente vulneravel sob calor.

    A parcela de populacao entra em escala logaritmica contra a maior
    populacao do recorte, para uma capital nao esmagar o ranking e um
    municipio pequeno com muitos idosos continuar visivel.
    """
    pesos = pesos or Pesos()
    pesos.validar()
    if nivel_calor not in NIVEIS_CALOR:
        raise ValueError(f"nivel de calor desconhecido: {nivel_calor!r}")
    if alerta not in ALERTAS:
        raise ValueError(f"alerta desconhecido: {alerta!r}")
    if populacao_referencia < populacao or populacao_referencia <= 0:
        raise ValueError("populacao de referencia menor que a do municipio")
    frac_idosos = _fracao(idosos_60_mais, populacao, "idosos_60_mais")
    frac_criancas = _fracao(criancas_0_4, populacao, "criancas_0_4")
    if frac_idosos + frac_criancas > 1.0:
        raise ValueError("idosos e criancas somam mais que a populacao")
    escala_pop = math.log1p(populacao) / math.log1p(populacao_referencia)
    bruto = (
        pesos.calor * (NIVEIS_CALOR[nivel_calor] / 2.0)
        + pesos.alerta * (ALERTAS[alerta] / 2.0)
        + pesos.idosos * min(frac_idosos / 0.35, 1.0)
        + pesos.criancas * min(frac_criancas / 0.12, 1.0)
        + pesos.populacao * escala_pop
    )
    total_pesos = sum(vars(pesos).values())
    return round(100.0 * bruto / total_pesos, 2)


def faixa_exposicao(indice: float) -> str:
    """Rotulo de leitura do indice, com cortes declarados."""
    if not math.isfinite(indice) or indice < 0 or indice > 100:
        raise ValueError(f"indice fora de 0 a 100: {indice!r}")
    if indice >= 75:
        return "critica"
    if indice >= 55:
        return "alta"
    if indice >= 35:
        return "moderada"
    return "baixa"


def pessoas_vulneraveis(populacao: int, idosos_60_mais: int, criancas_0_4: int) -> int:
    """Idosos mais criancas pequenas: o grupo que o plano de calor atende primeiro."""
    _fracao(idosos_60_mais, populacao, "idosos_60_mais")
    _fracao(criancas_0_4, populacao, "criancas_0_4")
    if idosos_60_mais + criancas_0_4 > populacao:
        raise ValueError("idosos e criancas somam mais que a populacao")
    return idosos_60_mais + criancas_0_4
