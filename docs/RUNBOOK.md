# Operação do excesso-calor-dados

Painel estático e reproduzível, em DuckDB e Polars, que cruza alertas
de calor severo com população e faixa etária por município. O risco
operacional é apresentar alerta velho como se fosse de hoje: quem lê o
ranking de exposição decide com o número que está na tela.

## Coleta nova e subida do painel

Coleta nova entra por `data/raw/recortes.csv`, com fonte e data
registradas no manifesto, e a análise se reproduz com
`python3 scripts/reproduzir.py` no ambiente do `pyproject.toml`. Para
olhar o resultado antes de publicar, sirva a pasta `docs/` com
`python3 scripts/servidor_painel.py`, que escuta só em 127.0.0.1 com
porta efêmera. Publicar é commitar o painel versionado já conferido,
com os testes verdes.

## Saúde: frescor, testes e console

Três sinais mínimos: `python3 scripts/check_frescor.py` dentro da
validade, suíte verde e `python3 scripts/check_console.py` sem erro ao
abrir o painel. Frescor vencido reprova de propósito, porque alerta de
calor de semana passada exibido como atual induz decisão errada de
quem está sob calor severo. Venceu, coleta-se de novo antes de
republicar; não se renova validade no papel.

## Diagnóstico de número que não bate

Município a mais ou a menos no ranking se investiga pelo recorte
declarado e pelo manifesto da coleta, nessa ordem, e depois
reproduzindo a análise com `python3 scripts/reproduzir.py` para
comparar com o relatório gerado. Ingestão quebrada em
`scripts/ingerir_municipios.py` segue o contrato documentado no README:
município fora do contrato aparece como falha nomeada no relatório,
nunca some descartado em silêncio.

## Rollback do painel

O painel é página estática versionada: voltar o commit restaura a
versão anterior inteira, dado e desenho juntos. Dado errado, porém, não
espera rollback: corrige-se o recorte na fonte, reconstrói-se o painel,
republica-se na mesma passada e o CHANGELOG registra qual fonte
sustenta a correção, para o leitor saber por que o número mudou.

## Escalação e postmortem

Quem mantém é o dono do repositório. Erro de dado vai para issue com
fonte e data do fato contestado; vulnerabilidade segue o canal privado
do SECURITY.md. Incidente relevante fechado, como ranking publicado com
coleta vencida, ganha postmortem sem culpa, com dono e prazo
registrados e a trava que impede repetir.
