# Matriz de testes: excesso-calor-dados (A65)

Todas as camadas aplicáveis com ferramenta real e comando no CI.
N/A somente por superfície inexistente, com motivo escrito.
Técnicas antecipatórias aplicadas: diferencial entre DuckDB e
Polars, golden das métricas commitadas, metamórfico do índice
(peso maior nunca baixa a parcela), fuzz determinístico,
proveniência de cada recorte e rollback pela release anterior.

| Camada | Evidência executável |
|---|---|
| Unidade | cálculo do índice, faixas, pesos e entradas inválidas em `tests/test_calculo.py` |
| Validação | recortes, manifesto, frescor e ausência nunca virando número |
| Contrato de dados A132 | forma, volume e domínio em `tests/test_a132_qualidade.py` |
| Ingestão | esquema, domínio, delimitadores, duplicata e limites |
| Integração | construção completa com DuckDB e Polars conferindo agregados |
| Diferencial e golden | dois motores, mesmo resultado; métricas commitadas reproduzidas byte a byte no CI |
| Fuzz | 500 combinações no intervalo e entradas absurdas reprovando |
| Mutação | 4 mutantes precisam morrer em `scripts/mutation_check.py` |
| Cobertura | coverage com fail_under 90 como ratchet medido |
| Interface e estados | carregando, vazio e erro em `tests/test_estados_ui.py`, sem innerHTML e sem console |
| Visual 3 viewports | screenshot desktop 1440, tablet 768 e mobile 390 contra baseline em `scripts/visual_regression.py` |
| Console zero | `scripts/check_console.py` nos 3 viewports com busca e estado vazio exercitados |
| Acessibilidade | axe sem critical nem serious em `scripts/axe-check.mjs` |
| Performance | orçamento gzip em `scripts/perf-budget.mjs` e `lighthouserc.json` |
| Frescor | validade até 2027-01-15 com workflow agendado que falha ao vencer |
| Workflows e supply chain | actions por SHA, actions.lock verificado, timeout em todo job, Gitleaks, TruffleHog, Socket, ZAP, Trivy, Semgrep, CodeQL, SBOM e zizmor |
| Lint e tipos | ruff e mypy no CI, pre-commit com ruff e gitleaks |
| Falha de rede A132 | N/A por superfície inexistente: painel estático sem fetch nem dependência de rede |
| API sombra A132 | N/A por superfície inexistente: sem API, rota ou endpoint neste repo |
| Fuso e timezone | datas de fonte em ISO sem hora; validade comparada por data, sem conversão de fuso |
| Concorrência | pipeline determinístico de processo único; sem estado compartilhado nem race aplicável |
