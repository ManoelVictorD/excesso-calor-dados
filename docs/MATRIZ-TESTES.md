# Matriz de testes

- Unidade: cálculo do índice, faixas, pesos e entradas inválidas.
- Validação: recortes, manifesto, frescor e ausência nunca virando número.
- Ingestão: esquema, domínio, delimitadores, duplicata e limites.
- Integração: construção completa com DuckDB e Polars conferindo agregados.
- Fuzz: 500 combinações no intervalo e entradas absurdas reprovando.
- Mutação dirigida: 4 mutantes precisam morrer (scripts/mutation_check.py).
- Interface: sem innerHTML, sem console, CSP, estados, foco visível, alvo de
  toque de 44 px, movimento reduzido, sem travessão e sem resíduo de modelo.
- Workflows: actions por SHA, timeout e Gitleaks não anulado.
- Cobertura com fail_under 90 como ratchet medido no nascimento.
- Visual e acessibilidade: axe sem critical ou serious e capturas desktop,
  tablet e celular olhadas antes de declarar publicado.
- Performance: orçamento gzip executável em scripts/perf-budget.mjs.
