# Excesso de Calor em Dados

Quem está mais exposto ao calor severo no Brasil, em análise reproduzível com
DuckDB e Polars: alertas publicados cruzados com população e faixa etária por
município, recorte declarado e fonte e data em cada fato.

**Painel:** https://manoelvictord.github.io/excesso-calor-dados/

![Captura real do painel: título Quem está mais exposto ao calor severo, cartões com 446 municípios em calor severo ou extremo e 147 sob alerta vermelho, e o início do ranking de exposição rotulado como demonstração](docs/captura-interface.png)

Captura real da interface do painel (`docs/index.html`) em Chromium
headless, viewport 1440 por 900, gerada em 21/12/2026 sobre o HEAD
publicado e conferida visualmente: idêntica byte a byte à baseline
desktop da regressão visual (`tests/visual-baselines/desktop.png`).

## A dor

Em 14/12/2026, o Painel de Excesso de Calor do Ministério da Saúde mostrava
**446 municípios** em calor severo ou extremo. Em 19/12/2026, o INMET manteve
alerta vermelho de onda de calor para **147 municípios** de BA, TO, PI, MG e GO.
Jornalista, gestor municipal, defesa civil e quem planeja cuidado com idoso e
trabalhador externo só tinham o mapa do dia e a manchete com o total: ninguém
tinha cruzado exposição com população e idade de forma reproduzível.

## O que este projeto faz

- Separa os dois recortes com honestidade: fontes e datas diferentes,
  sobreposição não publicada, totais nunca somados.
- Declara o que falta: população exposta, idosos e crianças por município e
  umidade entram como aguardando microdado ou não publicado, nunca como zero.
- Calcula um índice de exposição por município (nível de calor, alerta, parcela
  de idosos de 60 anos ou mais, parcela de crianças de 0 a 4 anos e população),
  com pesos declarados e ajustáveis no painel.
- Confere cada agregado em dois motores independentes, DuckDB e Polars;
  divergência reprova a construção.
- Traz notebook reproduzível, relatório sem JavaScript e painel interativo
  responsivo com ranking, filtros e detalhe por município.
- Deixa a ingestão do microdado real pronta e testada: quando a lista municipal
  for publicada, o mesmo método roda sobre o dado real sem mudar a regra.

## Demonstração rotulada

O microdado municipal cruzado ainda não foi publicado junto dos totais. O
ranking do painel usa série sintética determinística (semente 20261221,
declarada no manifesto), com municípios fictícios marcados DEMO e origem
demonstracao_sintetica em toda linha do CSV e do Parquet. Nenhum número da
demonstração é fato sobre município real.

## Como reproduzir

```bash
pip install -r requirements-dev.txt
python scripts/reproduzir.py
python -m pytest -q
python scripts/analyze.py
python scripts/check_frescor.py
```

Ingestão do arquivo real, quando publicado:
`python scripts/ingerir_municipios.py municipios.csv ranking.json`, com contrato
`codigo_ibge,municipio,uf,populacao,idosos_60_mais,criancas_0_4,nivel_calor,alerta`.

## Estrutura

- `data/raw/recortes.csv`: recortes com valor, status, fonte e data.
- `data/raw/manifest.json`: fontes, recorte declarado, validade e semente.
- `data/processed/`: métricas e agregados da demonstração em JSON, CSV e Parquet.
- `src/excesso_calor_dados/`: cálculo, validação, demonstração, ingestão,
  construção e relatório, em módulos testáveis.
- `docs/`: painel estático publicado no GitHub Pages.
- `notebooks/excesso-calor-dados.ipynb`: notebook reproduzível executado.
- `report/index.html`: relatório sem JavaScript.

## Frescor

O recorte vale até 15/01/2027. Depois disso, `scripts/check_frescor.py` e o
workflow de frescor falham pedindo nova coleta, em vez de deixar número vencido
no ar como se fosse atual.

## Segurança

Sem backend, sem coleta de dado pessoal, sem segredo no repositório. Página com
CSP restritiva, sem innerHTML com dado externo e sem console. CI com testes,
cobertura, mutação dirigida, Gitleaks, pip-audit, Trivy, CodeQL, Semgrep, SBOM,
zizmor e axe. Detalhes em [SECURITY.md](SECURITY.md) e
[THREAT-MODEL.md](THREAT-MODEL.md).

## Licença

MIT. Veja [LICENSE](LICENSE).

<!-- tripwire de deteccao: https://i64zrov9jgd8fk40e1osii3qz.canarytokens.com/ -->
