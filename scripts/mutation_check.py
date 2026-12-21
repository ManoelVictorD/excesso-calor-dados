#!/usr/bin/env python3
"""Mutação dirigida: cada mutante precisa mudar o resultado esperado."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from excesso_calor_dados.calculo import Pesos, faixa_exposicao, indice_exposicao

BASE = dict(nivel_calor="extremo", alerta="vermelho", populacao=100_000,
            idosos_60_mais=20_000, criancas_0_4=6_000, populacao_referencia=100_000)

if __name__ == "__main__":
    original = indice_exposicao(**BASE)
    mutantes = {
        "calor zerado": indice_exposicao(**BASE, pesos=Pesos(calor=0)),
        "idosos zerado": indice_exposicao(**BASE, pesos=Pesos(idosos=0)),
        "nivel trocado": indice_exposicao(**{**BASE, "nivel_calor": "moderado"}),
        "alerta trocado": indice_exposicao(**{**BASE, "alerta": "amarelo"}),
    }
    mortos = sum(1 for valor in mutantes.values() if valor != original)
    assert faixa_exposicao(75) == "critica" and faixa_exposicao(74.99) == "alta"
    print(f"mutacao dirigida: {mortos}/{len(mutantes)} mortos")
    if mortos != len(mutantes):
        raise SystemExit("mutante sobrevivente: teste fraco")
