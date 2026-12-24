# Produto

Para jornalista, gestor municipal, defesa civil e quem planeja cuidado com
idoso e trabalhador externo no verão. A pergunta que o produto responde: onde o
calor severo encontra mais gente vulnerável, com que fonte, de que data e com o
que ainda falta publicar. Fora de escopo: previsão do tempo, orientação médica
e decisão operacional de defesa civil.

## Produto, persona e métricas (ESP-01)

Jobs-to-be-done (JTBD): Quando o alerta de calor sai, quero saber em
quais municípios o calor severo encontra mais população idosa e
vulnerável, com fonte e data por número, para priorizar cuidado,
cobertura jornalística e resposta sem chutar pelo mapa do alerta.

Métrica North Star: consultas em que a pessoa abre o recorte de um
município e lê exposição, população e faixa etária com fonte e data
na mesma tela, saindo com uma prioridade defensável.

Métrica de guarda: nenhum número sem fonte, data e recorte
declarados; município sem dado publicado aparece como falta de
publicação, nunca como risco zero, e o índice nunca é vendido como
previsão nem como orientação médica.

Critério de aceite: fluxo principal funciona como documentado, com
estados de erro claros, acessível por teclado com foco visível e
movimento reduzido, e regressão coberta por teste automatizado no CI.

## Árvore de oportunidade e solução (OST) e North Star (ESP-01, 2026-12-24)

North Star (definição registrada, sem telemetria afirmada; nenhuma coleta nova é prometida nem medida aqui): consultas em que a pessoa abre o recorte de um município e lê exposição, população e faixa etária com fonte e data na mesma tela, saindo com uma prioridade defensável.

Oportunidades (dor real, antes de solução):
1. Jornalista e gestor só têm o mapa do dia e a manchete com o total (446 municípios em calor severo ou extremo em 14/12/2026; 147 sob alerta vermelho em 19/12/2026) e não sabem onde o calor encontra mais idoso e criança.
2. Os dois recortes oficiais têm fontes e datas diferentes e a sobreposição não foi publicada; somar os totais gera número falso com cara de oficial.
3. Município sem dado publicado e lido como risco zero, quando o correto e falta de publicação declarada.
4. Índice de exposição sem pesos declarados vira caixa-preta que ninguém consegue defender numa pauta ou numa reunião de defesa civil.

Soluções comparadas para essas oportunidades:
- Painel reproduzível com DuckDB e Polars conferindo cada agregado, índice com pesos declarados e ajustáveis, e fonte e data por fato: adotada. Motivo: responde onde priorizar com método auditável e sem somar recortes incompatíveis.
- Mapa de calor simples com os totais oficiais somados num número único: descartada. Motivo: número único esconde fonte, data e sobreposição não publicada; é exatamente o erro que o produto existe para evitar.
- Previsão de calor por município com modelo próprio: descartada. Motivo: fora de escopo declarado: não é previsão do tempo nem orientação médica; prometer isso quebra a confiança no dado publicado.
- Ingestão automática diária dos painéis oficiais: adiada. Motivo: depende de microdado municipal publicado; a ingestão já está pronta e testada para quando a lista sair, sem mudar a regra.

Teste de suposição: Hipótese: se pelo menos 7 em cada 10 leitores de teste conseguirem dizer, a partir do painel, qual município priorizar e citar fonte e data do número, o recorte está legível; abaixo disso, simplificar a tela do município antes de adicionar dado novo. Limiar é hipótese, sem amostra medida.

## Kano (ESP-01, 2026-12-24)

Classificação como hipótese de produto, sem amostra de usuários e sem nenhum coeficiente inventado (nada de satisfação ou insatisfação numérica sem pesquisa). Regras: funcionalidade Obrigatória incompleta reprova o lançamento; item Indiferente ou Reversa só entra com justificativa registrada na tabela, nunca por inércia.

| Funcionalidade real ou candidata | Classe Kano | Justificativa |
|---|---|---|
| Fonte, data e recorte declarados em cada número | Obrigatória | Número sem procedência e manchete, não evidência; sem isso o produto não existe. |
| Município sem dado aparece como falta de publicação, nunca risco zero | Obrigatória | Confundir ausência com segurança pode custar cuidado a quem precisa. |
| Recortes de fontes diferentes separados, totais nunca somados | Obrigatória | Somar 446 com 147 criaria fato falso. |
| Demonstração sintética rotulada DEMO em toda linha e tela | Obrigatória | Ranking fictício sem rótulo viraria desinformação sobre município real. |
| Índice de exposição com pesos declarados e ajustáveis | Unidimensional | Quanto mais transparente o peso, mais defensável a prioridade. |
| Conferência em dois motores, DuckDB e Polars, divergência reprova | Unidimensional | Mais conferência, menos erro silencioso de agregação. |
| Notebook reproduzível e relatório sem JavaScript | Atrativa | Pesquisador e jornalista de dados se encantam por reproduzir tudo. |
| Detalhe por município com faixa etária na mesma tela | Atrativa | A resposta completa num lugar só supera a expectativa de ranking seco. |
| Animação de transição entre rankings | Indiferente | Não muda a prioridade defensável; só entra com justificativa de leitura, nunca por enfeite. |
| Ranking apresentado como previsão de risco futuro | Reversa | Gestor e jornalista rejeitam, com razão, número histórico vendido como previsão; proibido sem justificativa que não existe. |

## CD3: custo de atraso dividido pela duração (ESP-01, 2026-12-24)

Custo de atraso por semana em ordem de grandeza declarada como estimativa de trabalho (pontos relativos de dor, retrabalho ou risco por semana de espera; não é receita medida nem promessa). Duração é o tempo até resultado utilizável, em semanas. Razão é custo dividido pela duração. Fila ordenada da maior razão para a menor:

| Ordem | Item candidato | Custo de atraso por semana (estimativa) | Duração até resultado utilizável (semanas) | Razão CD3 |
|---|---|---|---|---|
| 1 | Renovar a coleta antes do vencimento do recorte em 15/01/2027 | 80 | 1 | 80,0 |
| 2 | Ingerir o microdado municipal real assim que publicado, trocando a demonstração | 100 | 2 | 50,0 |
| 3 | Aviso de frescor visível no painel quando o recorte envelhecer | 50 | 1 | 50,0 |
| 4 | Exportação do ranking com procedência para pauta e relatório | 30 | 2 | 15,0 |
| 5 | Série histórica de recortes para comparar ondas de calor | 40 | 4 | 10,0 |

## Pré-mortem (ESP-01, 2026-12-24)

Premissa: daqui a um ano este produto fracassou de forma espetacular e virou exemplo do que não fazer. Causas plausíveis e específicas, cada uma convertida em mitigação, sinal precoce ou decisão com dono:

1. Causa: Leitor cita o ranking de demonstração como se fosse município real. Resposta: Mitigação: rótulo DEMO e origem em toda linha do CSV e do Parquet e na tela; dono: mantenedor.
2. Causa: Recorte vence em 15/01/2027 e o painel continua no ar como atual. Resposta: Sinal precoce: check_frescor e workflow de frescor falhando; decisão: renovar coleta ou declarar vencimento; dono: mantenedor.
3. Causa: Imprensa soma os dois totais oficiais e atribui a soma ao projeto. Resposta: Mitigação: separação visual e texto explícito de que sobreposição não foi publicada; dono: mantenedor.
4. Causa: Peso do índice e lido como verdade científica e não como escolha declarada. Resposta: Mitigação: pesos a vista e ajustáveis, com metodologia publicada; dono: mantenedor.
5. Causa: Microdado real chega com formato diferente do contrato e a ingestão quebra em silêncio. Resposta: Mitigação: contrato codigo_ibge e colunas testado, erro alto em vez de zero; dono: mantenedor.
