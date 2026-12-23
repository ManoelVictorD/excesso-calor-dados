# Runbook

Nova coleta: atualizar data/raw/recortes.csv e manifest.json com fonte e data,
rodar python scripts/reproduzir.py, conferir testes e publicar. Frescor
vencido reprova de propósito: coletar antes de republicar. Ingestão real:
scripts/ingerir_municipios.py com o contrato documentado no README.

## Subida do painel

Instalar o ambiente Python do `pyproject.toml`, reproduzir a análise
com `python3 scripts/reproduzir.py` e servir o painel local com
`python3 scripts/servidor_painel.py`, que entrega somente a pasta
`docs/` em 127.0.0.1 com porta efêmera. Publicação é o commit do
painel versionado; coleta nova entra por `data/raw/recortes.csv` com
fonte e data no manifesto antes de qualquer republicação.

## Saúde e sinais

Saúde é frescor dentro da validade, testes verdes e painel abrindo sem
erro de console: `python3 scripts/check_frescor.py` e
`python3 scripts/check_console.py` são os sinais mínimos. Frescor
vencido reprova de propósito, porque alerta de calor velho apresentado
como atual induz decisão errada; coletar antes de republicar.

## Diagnóstico de falha

Número que não bate: conferir primeiro o recorte declarado e o
manifesto da coleta, depois reproduzir com
`python3 scripts/reproduzir.py` e comparar com o relatório gerado.
Ingestão quebrada: `scripts/ingerir_municipios.py` segue o contrato do
README; município fora do contrato entra como falha nomeada, nunca
descartado em silêncio.

## Rollback

Página estática versionada: voltar o commit do painel restaura a
versão anterior. Dado errado não espera rollback: corrige o recorte,
reconstrói, republica na mesma passada e registra no CHANGELOG com a
fonte que sustenta a correção.

## Escalação e papéis

Quem mantém é o dono do repositório. Erro de dado vai para issue com
fonte e data; vulnerabilidade segue o canal privado do SECURITY.md.
Incidente relevante fechado ganha postmortem sem culpa com dono e
prazo registrados.
