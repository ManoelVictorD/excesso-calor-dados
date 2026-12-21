#!/usr/bin/env python3
"""Reconstrói métricas e agregados a partir dos recortes versionados."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from excesso_calor_dados.build import construir

if __name__ == "__main__":
    metricas = construir()
    print("metricas reconstruidas:", metricas["publicados"])
