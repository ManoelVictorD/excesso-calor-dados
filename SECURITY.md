# Segurança

Projeto estático de análise de dados públicos agregados. Não há backend, conta,
coleta de dado pessoal nem segredo no repositório.

## Reportar vulnerabilidade

Use o canal privado do GitHub: Security, Report a vulnerability, neste
repositório. Não abra issue pública com detalhe explorável. Resposta inicial em
até 7 dias.

## Medidas vigentes

- Actions fixadas por SHA, permissões mínimas por job, timeout em todo job.
- Gitleaks com configuração que não anula a detecção, pip-audit, Trivy, CodeQL
  security-extended, Semgrep, SBOM CycloneDX e zizmor no CI.
- Dependabot com cooldown de 7 dias; alertas e atualizações de segurança ativos.
- Secret scanning com push protection e Private Vulnerability Reporting ativos.
- Branch main protegida com checks obrigatórios, sem force-push nem deleção.
- Página com CSP restritiva, sem innerHTML, sem console, frame-buster.
- Ingestão valida esquema, domínio e limites antes de qualquer cálculo.
