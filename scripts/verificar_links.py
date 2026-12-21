#!/usr/bin/env python3
"""Confere links relativos de Markdown e HTML versionados."""
import re
import sys
from pathlib import Path

if __name__ == "__main__":
    raiz = Path(__file__).resolve().parents[1]
    quebrados = []
    for arquivo in list(raiz.rglob("*.md")) + list((raiz / "docs").glob("*.html")):
        if "node_modules" in arquivo.parts:
            continue
        texto = arquivo.read_text(encoding="utf-8", errors="ignore")
        for alvo in re.findall(r"\]\(([^)]+)\)|href=\"([^\"]+)\"", texto):
            link = alvo[0] or alvo[1]
            if link.startswith(("https://", "mailto:", "#")) or "canarytokens" in link:
                continue
            caminho = link.split("#")[0]
            if caminho and not (arquivo.parent / caminho).exists():
                quebrados.append(f"{arquivo.relative_to(raiz)} -> {link}")
    if quebrados:
        print("\n".join(quebrados))
        raise SystemExit(1)
    print("links relativos ok")
