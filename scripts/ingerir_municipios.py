#!/usr/bin/env python3
"""Ingere o microdado municipal real e grava o ranking agregado."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from excesso_calor_dados.ingestao import ler_municipios, ranquear

if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit("uso: ingerir_municipios.py entrada.csv saida.json")
    ranking = ranquear(ler_municipios(Path(sys.argv[1])))
    Path(sys.argv[2]).write_text(
        json.dumps(ranking, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(f"{len(ranking)} municipios ranqueados")
