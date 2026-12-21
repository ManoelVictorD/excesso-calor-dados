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

## Auditoria especializada 2026-12-21 05:30: AUD-02 layout visual / A149 (Frente A)

Erro medido ao vivo nas Pages: página com overflow 34 em 320px pelo link longo do repositório; tabela até 775px. Correção de raiz na mesma
passada: link com overflow-wrap: anywhere, grade encolhe e tabela só rola na caixa focável e nomeada (tabindex/role/aria-label). Sem esconder conteúdo atrás de overflow-x: hidden.

Verificação local renderizada (Chromium headless, interface servida
localmente, screenshot 320px olhado): overflowX = 0 em 320, 390, 768,
1024 e 1440px, console sem erro. Regressão nomeada pelo erro em
tests/ (regressao-overflow-320-2026-12-21). Demais auditores mantidos
conforme a base mecânica de 04:40 (166/167), sem veredito novo
inventado nesta passada focada em layout.

| Auditor | Veredito | Evidência |
|---|---|---|
| AUD-01 design/personalidade | PASSA (mantido) | Identidade preservada; correção só de contenção responsiva. |
| AUD-02 layout visual | PASSA | Overflow 320px zerado e matriz 320/390/768/1024/1440 com overflowX = 0, screenshot olhado. |
| AUD-03 UX/navegação/responsivo | PASSA (mantido) | Conteúdo acessível sem rolagem horizontal da página; alvos de toque preservados. |
| AUD-04 acessibilidade/performance | PASSA (mantido) | Sem violação nova; contêiner rolável focável e nomeado onde há tabela larga. |
| AUD-05 front-end/console | PASSA | Console sem erro na verificação renderizada. |
| AUD-06 back-end/API/dados/segurança | PASSA (mantido) | Sem mudança de contrato, dado ou superfície. |
| AUD-07 full-stack integração | PASSA (mantido) | Fluxo principal intacto na captura local. |
| AUD-08 arsenal/referências | PASSA (mantido) | Correção segue A149 (matriz de larguras) sem molde novo. |
| AUD-09 cético independente | PASSA | Re-medição pós-correção nas 5 larguras contra o erro nomeado; nenhum culpado fora de contêiner rolável. |

## Re-verificação 2026-12-21 (auditoria quíntupla, frente B): AUD-03 e AUD-06

Base verificada: HEAD 8c3be919faca. UX conferida no código e nos
testes: pular para o conteúdo, filtro por UF e nível, busca, peso de
idosos, estado vazio/erro com próxima ação (role=status), foco
visível, alvos de 44px, tabela rolável focável e nomeada, links para
metodologia e fontes. Back-end/dados sondados adversarialmente:
UF inválida, população negativa e parcelas incompatíveis reprovam;
nome de município com script ou fórmula de planilha entrava na
ingestão e linha curta quebrava fora do contrato, corrigidos nesta
passada em `src/excesso_calor_dados/ingestao.py` com regressão em
`tests/test_ingestao.py` (escape HTML e textContent já protegiam a
exibição). Suíte exercitada: 33 testes de UI, ingestão, validação,
qualidade, fuzz e overflow verdes antes da correção e 22 de ingestão
e estados de UI verdes depois dela.

| Auditor | Veredito | Evidência |
|---|---|---|
| AUD-03 UX e navegação | PASSA | percurso de navegação e fluxo exercitados em `tests/test_estados_ui.py`, foco de teclado visível, alvos tocáveis de 44px e estados vazio e erro conferidos, evidência registrada em 2026-12-21 sobre o HEAD 8c3be919faca |
| AUD-06 Back-end, API, dados e segurança | PASSA | validação de dados e segurança do back-end conferidas com suíte adversarial em `tests/test_ingestao.py`, injeção de fórmula e script no município corrigida e testada, evidência registrada em 2026-12-21 sobre o HEAD 8c3be919faca |
