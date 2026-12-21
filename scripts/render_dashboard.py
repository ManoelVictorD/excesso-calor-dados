#!/usr/bin/env python3
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from excesso_calor_dados.demo import gerar_municipios_demo
from excesso_calor_dados.ingestao import ranquear
from excesso_calor_dados.report import renderizar_dados_painel
from excesso_calor_dados.validate import validar_manifesto

if __name__ == "__main__":
    raiz = Path(__file__).resolve().parents[1]
    metricas = json.loads((raiz / "data" / "processed" / "metricas.json").read_text())
    manifesto = validar_manifesto(raiz / "data" / "raw" / "manifest.json")
    ranking = ranquear(gerar_municipios_demo(manifesto["semente_demonstracao"]))
    print(renderizar_dados_painel(metricas, ranking, raiz))
