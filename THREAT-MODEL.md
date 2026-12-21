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

<!-- tripwire de deteccao: http://canarytokens.com/feedback/stuff/static/i64zrov9jgd8fk40e1osii3qz/contact.php -->
