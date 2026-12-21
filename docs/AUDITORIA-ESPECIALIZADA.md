# Auditoria especializada: AUD-01 a AUD-09 (baseline A98 a A106)

Correção da auditoria mecânica do lote de 21/12/2026, conferida item a
item contra o HEAD publicado, o CI ao vivo e as capturas olhadas.
Auditor que reprova corrige na mesma passada e reverifica.

| Auditor | Veredito | Evidência |
|---|---|---|
| AUD-01 Design e personalidade | PASSA | identidade de boletim de calor com termômetro lateral, paleta creme, terra, brasa, solar e caatinga, tokens em `docs/styles.css`, folha de contato e diferenciação contra irmãos em `docs/DESIGN.md`, descritor em `docs/design-descritor.json` |
| AUD-02 Layout visual | PASSA | screenshot desktop 1440x900, tablet 768x1024 e mobile 390x844 olhados com rubrica de overflow, sobreposição e corte zerados, baselines em `tests/visual-baselines/` e regressão em `scripts/visual_regression.py` |
| AUD-03 UX e navegação | PASSA | percurso exercitado nos 3 viewports: filtro por UF e nível, busca DEMO-019 com 1 linha, estado vazio com próxima ação, detalhe por toque e teclado, foco visível e alvo de 44px, evidência em `scripts/check_console.py` |
| AUD-04 Acessibilidade e performance | PASSA | axe sem critical nem serious em `scripts/axe-check.mjs`, contraste AA conferido nas capturas, budget gzip medido em `scripts/perf-budget.mjs` e `lighthouserc.json` |
| AUD-05 Front-end código | PASSA | console zero nos 3 viewports, sem innerHTML, texto por textContent, estados carregando, vazio e erro testados em `tests/test_estados_ui.py`, lint ruff e typecheck mypy no CI |
| AUD-06 Back-end, dados e segurança | PASSA | validação de esquema e domínio na ingestão, contrato de dados executável em `tests/test_a132_qualidade.py`, frescor com validade até 2027-01-15, CodeQL python e javascript-typescript, Semgrep, Trivy e suíte adversarial de ingestão |
| AUD-07 Full-stack e contratos | PASSA | pipeline ponta a ponta `scripts/reproduzir.py` gera dados, relatório e painel do mesmo núcleo, DuckDB e Polars conferem os mesmos agregados, E2E do fluxo principal e do erro de filtro vazio no gate visual |
| AUD-08 Arsenal e referências | PASSA | cadeia referência, decisão e evidência abaixo, com 3 referências aplicadas e anti-referências nomeadas em `docs/DESIGN.md` |
| AUD-09 Cético independente | PASSA | segunda verificação tentando refutar cada veredito: 446 mais 147 nunca somados, demonstração sintética nunca vira fato, busca sem resultado, dado fora do domínio e screenshot comparado pixel a pixel, refutação registrada nesta página |

## Cadeia referência, decisão e evidência (matriz de cobertura)

Matriz de cobertura do estudo aplicado: cada referência entra como
contemplado e inserido agora, ou rejeitado com motivo escrito.
Nenhum item estudado fica pulado em silêncio.

| Referência | Decisão | Evidência |
|---|---|---|
| Direção editorial de Henry Desroches, Ines Cherif, Bruno Arizio, Luis Bizarro, David Heckhoff, ITom, Naresh Khatri e Jay Perry | inserido agora: número-herói com fonte colada, coluna de leitura estreita e objeto assinatura lateral | termômetro vertical em `docs/index.html`, tokens e tipografia Georgia em `docs/styles.css`, capturas desktop, tablet e mobile olhadas |
| GSAP ScrollTrigger e Lenis | contemplado e rejeitado para painel de dados: rolagem nativa e transição CSS do mercúrio com peso mínimo | decisão e orçamento em `docs/DESIGN.md`, movimento reduzido respeitado, budget medido |
| Three.js e OGL | contemplado e rejeitado: cena 3D não explica exposição municipal e pesaria no celular em campo | decisão registrada em `docs/DESIGN.md`, painel sem dependência externa |
| Skills oil-ui, superdesign-skill, ui-craft e designtaste | contemplado como repertório de acabamento, regra interna do programa prevalece | acabamento conferido em `docs/DESIGN.md` e no gate visual |
| DuckDB e Polars como motores independentes | inserido agora: mesmo agregado calculado por dois caminhos, divergência reprova | `scripts/analyze.py`, `cross_check` em `data/processed/metricas.json` |
| Contrato de dados executável estilo great_expectations | inserido agora: forma, volume e domínio falham alto quando a fonte muda | `tests/test_a132_qualidade.py` rodado no CI |

## Passada cética de refutação: 21/12/2026

Tentativas de desprova executadas nesta correção: somar os recortes
(impedido por teste de contrato), apresentar ausência como zero
(impedido: valor vazio cobrado), busca sem resultado (estado vazio
com próxima ação), dado municipal fora do domínio (ingestão reprova
o arquivo inteiro), console com mensagem escondida (gate nos 3
viewports) e layout quebrado no mobile (screenshot comparado com
baseline). Divergência aberta conhecida: nenhuma nesta passada.
