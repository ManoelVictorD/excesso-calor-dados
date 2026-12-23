# Especialistas por disciplina: excesso-calor-dados (ESP-01 a ESP-21)

Veredito por especialista em 21/12/2026: PASSA com evidência ou N/A
por superfície inexistente com motivo. Cadeia referência, decisão e
evidência em `docs/AUDITORIA-ESPECIALIZADA.md` e `docs/DESIGN.md`,
amarrada ao HEAD publicado e ao CI ao vivo.

| Especialista | Disciplina | Veredito | Evidência ou motivo |
|---|---|---|---|
| ESP-01 | Produto e requisitos | PASSA | dor do cruzamento alerta, população e faixa etária, produto em `docs/PRODUTO.md`, recortes com fonte e data |
| ESP-02 | Arquitetura de software | PASSA | cálculo, validação, demonstração, ingestão, construção e relatório em módulos, decisão em `docs/architecture.md` e ADR 0001 |
| ESP-03 | UX, UI e design system | PASSA | identidade boletim de calor com tokens em `docs/styles.css`, hierarquia e contraste AA, `docs/DESIGN.md` |
| ESP-04 | Front-end | PASSA | painel sem innerHTML, CSP restritiva, estados carregando, vazio e erro, console zero nos 3 viewports |
| ESP-05 | Back-end e API | N/A | sem servidor nem API pública: superfície inexistente, pipeline local e painel estático no Pages |
| ESP-06 | Dados e BI | PASSA | recortes, manifesto e agregados versionados, dicionário em `docs/DICIONARIO-DE-DADOS.md`, contrato em `tests/test_a132_qualidade.py`, frescor até 2027-01-15 |
| ESP-07 | Mobile e PWA | PASSA | painel responsivo desktop, tablet e mobile, toque de 44px, matriz em `docs/MOBILE.md`; app nativo N/A por superfície inexistente |
| ESP-08 | Desktop | N/A | sem aplicativo desktop empacotado: superfície inexistente |
| ESP-09 | IoT e embarcados | N/A | sem firmware nem hardware: superfície inexistente |
| ESP-10 | Cloud, DevOps e SRE | PASSA | workflows por SHA com actions.lock, SLO em `docs/SLO.md`, rollback em `docs/ROLLBACK.md`, uptime do painel |
| ESP-11 | Segurança ofensiva | PASSA | ingestão adversarial, fuzz, canário A49 plantado sem acesso à URL, TruffleHog e Gitleaks no CI |
| ESP-12 | Segurança defensiva e AppSec | PASSA | CSP, frame-buster, ZAP baseline no painel, Socket, Trivy, Semgrep, CodeQL e dependency review |
| ESP-13 | Privacidade, LGPD e governança de IA Aplicada | PASSA | sem dado pessoal, sem telemetria, demonstração sintética rotulada, `PRIVACY.md` |
| ESP-14 | QA e testes | PASSA | unidade, integração DuckDB contra Polars, fuzz, mutação, coverage com fail_under 90, visual e axe, matriz em `docs/MATRIZ-TESTES.md` |
| ESP-15 | Performance | PASSA | orçamento gzip executável em `scripts/perf-budget.mjs`, `lighthouserc.json`, sem fonte externa |
| ESP-16 | Acessibilidade | PASSA | axe sem critical nem serious, skip link, foco visível, aria-live, alvo de 44px e movimento reduzido |
| ESP-17 | Código limpo e higiene | PASSA | ruff e mypy no CI, pre-commit com ruff, gitleaks e hooks básicos, módulos pequenos |
| ESP-18 | Documentação e DX | PASSA | README com dor, método, reprodução e captura real da interface (`docs/captura-interface.png`, Chromium headless 1440 por 900 em 21/12/2026, idêntica à baseline visual desktop), matriz, design, dicionário, dataset card e runbook |
| ESP-19 | Release e supply chain | PASSA | pins por versão e SHA, actions.lock verificado, SBOM CycloneDX, Dependabot com cooldown de 7 dias |
| ESP-20 | Observabilidade e incidente | PASSA | `INCIDENT-RESPONSE.md`, runbook em `docs/RUNBOOK.md`, uptime e frescor agendados, canário A49 |
| ESP-21 | Dados, ML e IA Aplicada | PASSA | índice com pesos declarados e ajustáveis, cartão do conjunto em `docs/DATASET-CARD.md`, viés da demonstração declarado, humano decide |

## ESP-20, runbook no detector endurecido (2026-12-23)

Veredito: aprovado após correção. O `docs/RUNBOOK.md` foi completado
na passada especialistas ESP-15 a ESP-21 de 2026-12-23 com os cinco
temas de operação, subida, saúde, diagnóstico, rollback e escalação,
com comandos e caminhos reais desta stack, preservando o conteúdo
válido anterior. Verificação local pela função `runbook_operacao_ok`
do detector endurecido antes do push, sem tema faltante.
