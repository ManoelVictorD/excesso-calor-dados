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

## Arvore de oportunidade e solucao (OST) e North Star (ESP-01, 2026-12-24)

North Star (definicao registrada, sem telemetria afirmada; nenhuma coleta nova e prometida nem medida aqui): consultas em que a pessoa abre o recorte de um municipio e le exposicao, populacao e faixa etaria com fonte e data na mesma tela, saindo com uma prioridade defensavel.

Oportunidades (dor real, antes de solucao):
1. Jornalista e gestor so tem o mapa do dia e a manchete com o total (446 municipios em calor severo ou extremo em 14/12/2026; 147 sob alerta vermelho em 19/12/2026) e nao sabem onde o calor encontra mais idoso e crianca.
2. Os dois recortes oficiais tem fontes e datas diferentes e a sobreposicao nao foi publicada; somar os totais gera numero falso com cara de oficial.
3. Municipio sem dado publicado e lido como risco zero, quando o correto e falta de publicacao declarada.
4. Indice de exposicao sem pesos declarados vira caixa-preta que ninguem consegue defender numa pauta ou numa reuniao de defesa civil.

Solucoes comparadas para essas oportunidades:
- Painel reproduzivel com DuckDB e Polars conferindo cada agregado, indice com pesos declarados e ajustaveis, e fonte e data por fato: adotada. Motivo: responde onde priorizar com metodo auditavel e sem somar recortes incompativeis.
- Mapa de calor simples com os totais oficiais somados num numero unico: descartada. Motivo: numero unico esconde fonte, data e sobreposicao nao publicada; e exatamente o erro que o produto existe para evitar.
- Previsao de calor por municipio com modelo proprio: descartada. Motivo: fora de escopo declarado: nao e previsao do tempo nem orientacao medica; prometer isso quebra a confianca no dado publicado.
- Ingestao automatica diaria dos paineis oficiais: adiada. Motivo: depende de microdado municipal publicado; a ingestao ja esta pronta e testada para quando a lista sair, sem mudar a regra.

Teste de suposicao: Hipotese: se pelo menos 7 em cada 10 leitores de teste conseguirem dizer, a partir do painel, qual municipio priorizar e citar fonte e data do numero, o recorte esta legivel; abaixo disso, simplificar a tela do municipio antes de adicionar dado novo. Limiar e hipotese, sem amostra medida.

## Kano (ESP-01, 2026-12-24)

Classificacao como hipotese de produto, sem amostra de usuarios e sem nenhum coeficiente inventado (nada de satisfacao ou insatisfacao numerica sem pesquisa). Regras: funcionalidade Obrigatória incompleta reprova o lancamento; item Indiferente ou Reversa so entra com justificativa registrada na tabela, nunca por inercia.

| Funcionalidade real ou candidata | Classe Kano | Justificativa |
|---|---|---|
| Fonte, data e recorte declarados em cada numero | Obrigatória | Numero sem procedencia e manchete, nao evidencia; sem isso o produto nao existe. |
| Municipio sem dado aparece como falta de publicacao, nunca risco zero | Obrigatória | Confundir ausencia com seguranca pode custar cuidado a quem precisa. |
| Recortes de fontes diferentes separados, totais nunca somados | Obrigatória | Somar 446 com 147 criaria fato falso. |
| Demonstracao sintetica rotulada DEMO em toda linha e tela | Obrigatória | Ranking ficticio sem rotulo viraria desinformacao sobre municipio real. |
| Indice de exposicao com pesos declarados e ajustaveis | Unidimensional | Quanto mais transparente o peso, mais defensavel a prioridade. |
| Conferencia em dois motores, DuckDB e Polars, divergencia reprova | Unidimensional | Mais conferencia, menos erro silencioso de agregacao. |
| Notebook reproduzivel e relatorio sem JavaScript | Atrativa | Pesquisador e jornalista de dados se encantam por reproduzir tudo. |
| Detalhe por municipio com faixa etaria na mesma tela | Atrativa | A resposta completa num lugar so supera a expectativa de ranking seco. |
| Animacao de transicao entre rankings | Indiferente | Nao muda a prioridade defensavel; so entra com justificativa de leitura, nunca por enfeite. |
| Ranking apresentado como previsao de risco futuro | Reversa | Gestor e jornalista rejeitam, com razao, numero historico vendido como previsao; proibido sem justificativa que nao existe. |

## CD3: custo de atraso dividido pela duracao (ESP-01, 2026-12-24)

Custo de atraso por semana em ordem de grandeza declarada como estimativa de trabalho (pontos relativos de dor, retrabalho ou risco por semana de espera; nao e receita medida nem promessa). Duracao e o tempo ate resultado utilizavel, em semanas. Razao e custo dividido pela duracao. Fila ordenada da maior razao para a menor:

| Ordem | Item candidato | Custo de atraso por semana (estimativa) | Duracao ate resultado utilizavel (semanas) | Razao CD3 |
|---|---|---|---|---|
| 1 | Renovar a coleta antes do vencimento do recorte em 15/01/2027 | 80 | 1 | 80,0 |
| 2 | Ingerir o microdado municipal real assim que publicado, trocando a demonstracao | 100 | 2 | 50,0 |
| 3 | Aviso de frescor visivel no painel quando o recorte envelhecer | 50 | 1 | 50,0 |
| 4 | Exportacao do ranking com procedencia para pauta e relatorio | 30 | 2 | 15,0 |
| 5 | Serie historica de recortes para comparar ondas de calor | 40 | 4 | 10,0 |

## Pre-mortem (ESP-01, 2026-12-24)

Premissa: daqui a um ano este produto fracassou de forma espetacular e virou exemplo do que nao fazer. Causas plausiveis e especificas, cada uma convertida em mitigacao, sinal precoce ou decisao com dono:

1. Causa: Leitor cita o ranking de demonstracao como se fosse municipio real. Resposta: Mitigacao: rotulo DEMO e origem em toda linha do CSV e do Parquet e na tela; dono: mantenedor.
2. Causa: Recorte vence em 15/01/2027 e o painel continua no ar como atual. Resposta: Sinal precoce: check_frescor e workflow de frescor falhando; decisao: renovar coleta ou declarar vencimento; dono: mantenedor.
3. Causa: Imprensa soma os dois totais oficiais e atribui a soma ao projeto. Resposta: Mitigacao: separacao visual e texto explicito de que sobreposicao nao foi publicada; dono: mantenedor.
4. Causa: Peso do indice e lido como verdade cientifica e nao como escolha declarada. Resposta: Mitigacao: pesos a vista e ajustaveis, com metodologia publicada; dono: mantenedor.
5. Causa: Microdado real chega com formato diferente do contrato e a ingestao quebra em silencio. Resposta: Mitigacao: contrato codigo_ibge e colunas testado, erro alto em vez de zero; dono: mantenedor.
