"""Serie de demonstracao sintetica, deterministica e rotulada.

O microdado municipal completo (alerta por municipio cruzado com
populacao e faixa etaria) nao foi publicado junto dos totais de
14/12/2026 e 19/12/2026. Para o pipeline ser testavel de ponta a
ponta sem inventar fato, a demonstracao gera municipios ficticios com
semente fixa declarada no manifesto. Toda linha carrega
origem=demonstracao_sintetica e nenhum nome real de municipio e usado.
"""

from __future__ import annotations

import random

# UFs do alerta vermelho do INMET de 19/12/2026 (BA, TO, PI, MG, GO),
# mais vizinhas para o filtro da interface ter contraste.
UFS_DEMO = ("BA", "TO", "PI", "MG", "GO", "MA", "CE", "SP")
NIVEIS = ("moderado", "severo", "severo", "extremo")
ALERTAS_DEMO = ("amarelo", "laranja", "laranja", "vermelho")


def gerar_municipios_demo(semente: int, quantidade: int = 60) -> list[dict]:
    if quantidade <= 0 or quantidade > 5000:
        raise ValueError("quantidade de demonstracao fora do intervalo seguro")
    rng = random.Random(semente)  # noqa: S311 - serie sintetica deterministica, nunca cripto
    linhas: list[dict] = []
    for i in range(1, quantidade + 1):
        uf = UFS_DEMO[(i - 1) % len(UFS_DEMO)]
        populacao = int(rng.lognormvariate(10.2, 1.1))
        populacao = max(1_800, min(populacao, 1_400_000))
        frac_idosos = rng.uniform(0.07, 0.31)
        frac_criancas = rng.uniform(0.03, 0.11)
        nivel = NIVEIS[rng.randrange(len(NIVEIS))]
        alerta = ALERTAS_DEMO[rng.randrange(len(ALERTAS_DEMO))]
        linhas.append(
            {
                "codigo": f"DEMO-{i:03d}",
                "municipio": f"Municipio demonstrativo {i:03d}",
                "uf": uf,
                "populacao": populacao,
                "idosos_60_mais": int(populacao * frac_idosos),
                "criancas_0_4": int(populacao * frac_criancas),
                "nivel_calor": nivel,
                "alerta": alerta,
                "umidade_minima_pct": rng.randint(12, 48),
                "origem": "demonstracao_sintetica",
            }
        )
    return linhas
