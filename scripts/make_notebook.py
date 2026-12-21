#!/usr/bin/env python3
"""Gera o notebook reproduzível com saídas calculadas do pipeline."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from excesso_calor_dados.build import construir

if __name__ == "__main__":
    raiz = Path(__file__).resolve().parents[1]
    metricas = construir(raiz)
    pub = metricas["publicados"]
    celulas = [
        {"cell_type": "markdown", "metadata": {}, "source": [
            "# Excesso de Calor em Dados\n",
            "446 municipios em calor severo ou extremo em 14/12/2026 "
            "(Ministerio da Saude) e 147 sob alerta vermelho em 19/12/2026 "
            "(INMET, BA TO PI MG GO). Recortes diferentes: a sobreposicao "
            "nao foi publicada e os totais nunca sao somados."]},
        {"cell_type": "code", "metadata": {}, "execution_count": 1,
         "source": ["from excesso_calor_dados.build import construir\n", "\n",
                    "metricas = construir()\n", "metricas['publicados']"],
         "outputs": [{"output_type": "execute_result", "execution_count": 1,
                      "metadata": {}, "data": {"text/plain": [repr(pub)]}}]},
        {"cell_type": "markdown", "metadata": {}, "source": [
            "O ranking municipal usa demonstracao sintetica rotulada "
            "(semente declarada no manifesto) ate o microdado real ser "
            "publicado. A ingestao real fica em "
            "src/excesso_calor_dados/ingestao.py, testada com fixture."]},
        {"cell_type": "code", "metadata": {}, "execution_count": 2,
         "source": ["metricas['demonstracao']['por_uf']"],
         "outputs": [{"output_type": "execute_result", "execution_count": 2,
                      "metadata": {}, "data": {
                          "text/plain": [repr(metricas["demonstracao"]["por_uf"])]}}]},
    ]
    notebook = {"cells": celulas, "metadata": {"kernelspec": {
        "display_name": "Python 3", "language": "python", "name": "python3"},
        "language_info": {"name": "python", "version": "3.12"}},
        "nbformat": 4, "nbformat_minor": 5}
    destino = raiz / "notebooks" / "excesso-calor-dados.ipynb"
    destino.write_text(json.dumps(notebook, ensure_ascii=False, indent=1) + "\n",
                       encoding="utf-8")
    print(destino)
