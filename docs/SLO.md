# SLO

Painel no GitHub Pages com verificação de disponibilidade no workflow de
uptime; recorte com validade declarada e gate de frescor; CI verde no HEAD
publicado como condição de declaração de pronto.

## Decisão de limitação adaptativa no cliente (2026-12-27, A183)

Não há cliente de serviço com cota: a ingestão lê os arquivos do
recorte já versionados, o cálculo roda local em DuckDB e Polars e o
painel publicado faz zero chamadas de API por visita. Contar tentados
e aceitos de um cliente inexistente não protegeria nada. Gatilho de
revisão: se a ingestão passar a baixar alerta direto da fonte a cada
execução, o baixador nasce com janela de 60 segundos, K igual a 2,
recusa local sem rede sob recusa da fonte e cache do último recorte
bom, e esta decisão é substituída na mesma passada.

## Quando chamar uma pessoa (ESP-20, 2026-12-28)

O chamado humano exige urgência, ação possível e impacto visível ao
mesmo tempo. Urgência é município sob alerta vermelho de calor
aparecendo como tranquilo, ou o contrário, enquanto o alerta está
vigente; ação possível é corrigir o dado publicado, republicar as
páginas ou retirar o recorte vencido do ar; impacto visível é o
ranking de exposição enganando quem consulta hoje. Recorte perto de
vencer, link quebrado e conferência visual falhando viram issue da
rotina, sem chamado, porque ainda não enganam ninguém.
