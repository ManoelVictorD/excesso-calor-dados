# Modelo de ameaças

## Ativos
Integridade dos recortes publicados, do índice de exposição e da página pública.
Não há dado pessoal, credencial ou dinheiro no sistema.

## Superfícies e mitigações
- **Dado de entrada adulterado:** recortes e manifesto validados por esquema,
  status, fonte e data; ausência nunca vira número; ingestão municipal reprova
  arquivo inteiro fora do domínio.
- **Número vencido apresentado como atual:** validade declarada e gate de
  frescor que falha ao vencer.
- **Demonstração confundida com fato:** municípios fictícios DEMO, origem
  sintética em toda linha, aviso na página, no relatório e no notebook.
- **XSS na página:** CSP restritiva, DOM com textContent, nenhum innerHTML.
- **Cadeia de suprimentos:** dependências fixadas, pip-audit, Trivy, Semgrep,
  CodeQL, Gitleaks, SBOM, actions por SHA e zizmor.
- **Conta e repositório:** branch protegida, checks obrigatórios, secret
  scanning com push protection, PVR ativo, CODEOWNERS.
- **Clickjacking:** frame-buster no painel e relatório sem script.

## Fora de escopo
Previsão meteorológica, recomendação médica e decisão de defesa civil: o
projeto mede exposição com o publicado e declara o que falta.

## Catálogo A57 a A64 aplicado a esta superfície

- **A57 cobertura por catálogo:** ameaças mapeadas por ativo e
  fronteira acima; superfície nova entra nesta matriz na mesma
  passada, sem declarar cobertura absoluta.
- **A58 ASVS por risco:** painel estático sem sessão nem dado
  pessoal; controles proporcionais são CSP, frame-buster, ZAP
  baseline e console zero.
- **A59 LLM, agente e MCP:** sem modelo, agente ou ferramenta MCP
  neste repo; N/A por superfície inexistente. O índice é regra
  declarada, nunca decisão automatizada sobre pessoa.
- **A60 KEV e inventário:** dependências fixadas com pip-audit,
  Trivy, Dependabot e Socket; alerta aberto reprova a passada.
- **A61 SLSA e proveniência:** SBOM CycloneDX gerado no CI, actions
  por SHA com actions.lock verificado e branch protegida.
- **A62 superfícies cloud, mobile e desktop:** somente GitHub Pages
  e Actions, custo zero; mobile é o painel responsivo, desktop e
  IoT são N/A por superfície inexistente.
- **A63 humano:** CODEOWNERS cobre workflows e pastas de agente,
  segredo nunca entra no repo, canário de detecção plantado.
- **A64 detecção e resposta exercitada:** `INCIDENT-RESPONSE.md`,
  uptime, frescor agendado e scanners bloqueantes no CI.

## Matriz de testes A65

A matriz de testes por camada, com comando e evidência de cada
camada aplicável e N/A somente por superfície inexistente, está em
`docs/MATRIZ-TESTES.md` e roda no CI a cada push.

<!-- tripwire de deteccao: https://i64zrov9jgd8fk40e1osii3qz.canarytokens.com/ -->
