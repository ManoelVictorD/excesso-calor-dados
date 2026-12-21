# Arquitetura

Pipeline Python em módulos pequenos: calculo (regras puras), validate (recortes
e manifesto), demo (série sintética rotulada), ingestao (microdado real),
build (DuckDB e Polars conferindo) e report (relatório e dados do painel).
Saídas versionadas em data/processed, docs/data.js e report/index.html. O banco
DuckDB gerado não é commitado. Painel estático sem backend no GitHub Pages.
