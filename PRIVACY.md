# Privacidade

O painel é estático e não coleta dado pessoal: sem conta, sem cookie de
rastreamento, sem formulário. Os dados são agregados públicos publicados e
demonstração sintética rotulada. Nenhum município real aparece no ranking de
demonstração.

## Programa de governança em privacidade (LGPD, art. 50, 2026-12-27)

Ausência fundamentada: o fluxo real cruza alerta de calor publicado,
população e faixa etária agregadas por município. Não há nome, CPF,
endereço, conta, formulário nem cookie de rastreamento; o painel é
estático e a demonstração usa municípios sintéticos rotulados, sem
município real no ranking de demonstração. Sem dado pessoal, não há
titular para atender nem base para vazar.

Programa proporcional mesmo assim: regra de boas práticas é só entrar
agregado público com fonte e data declaradas, e qualquer recorte novo
passa pela validação de manifesto antes de publicar. Salvaguarda da
avaliação de riscos: o risco aqui é reidentificação por recorte
pequeno demais, tratado mantendo a granularidade municipal agregada e
recusando recorte abaixo dela na ingestão. Plano de incidente: se um
arquivo com dado pessoal entrar por engano no repositório, ele é
removido do histórico, a fonte é avisada e o painel volta ao último
recorte íntegro. Efetividade demonstrável: validação de recorte no
CI, cartão do conjunto de dados versionado e revisão a cada rotação.
