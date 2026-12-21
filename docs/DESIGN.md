# Design

## Identidade
Boletim de calor de defesa civil: papel creme #fbf0dc, tinta terra #3b2314,
brasa #c33a12, solar #e8910c e verde caatinga #4a6b2f. Serifada editorial
(Georgia) nos títulos e números grandes, sem fonte externa para o painel abrir
rápido em rede móvel e funcionar sem rede de fontes. Nenhuma paleta de outro
projeto do programa é reutilizada; o termômetro vertical é o objeto assinatura.

## Referências consideradas
- Henry Desroches, Ines Cherif, Bruno Arizio, Luis Bizarro, David Heckhoff,
  ITom, Naresh Khatri e Jay Perry: estudados como repertório de direção de arte
  editorial, hierarquia tipográfica e grade assimétrica. Adotado: número-herói
  com fonte colada, coluna de leitura estreita e objeto assinatura lateral.
  Rejeitado: movimento decorativo sem função e texto pequeno sobre imagem.
- GSAP ScrollTrigger e Lenis: avaliados e rejeitados para este painel de dados;
  rolagem nativa e transição CSS do mercúrio entregam o movimento com peso
  mínimo e respeito a movimento reduzido.
- Three.js e OGL: rejeitados; cena 3D não explica exposição municipal e
  pesaria no celular de quem consulta em campo.
- Skills oil-ui, superdesign-skill, ui-craft e designtaste: repertório de
  acabamento; a regra interna do programa prevalece sobre qualquer skill
  externa. Sem licença de código de terceiros: nenhuma linha externa copiada.

## Anti-referências
Grade genérica de cartões iguais recolordida, gradiente roxo de molde, ícone
decorativo sem dado, número grande sem fonte e data, e qualquer padrão visual
repetido de projeto irmão. A estrutura aqui é termômetro lateral mais coluna
editorial, diferente do modelo de dados do lote anterior.

## Layout e movimento
Termômetro fixo à esquerda com mercúrio que sobe até o índice do município mais
exposto do filtro; recortes em três blocos com pesos diferentes de leitura;
tabela de ranking com barra de índice por linha e detalhe ao tocar ou teclar
Enter. Movimento curto, funcional e desligado com prefers-reduced-motion.

## Responsividade e orçamento
Matriz de larguras 320 a 1920 px conferida por captura e gate automatizado;
alvo de toque mínimo de 44 px; nenhuma ação essencial depende de hover; zoom de
200% sem perda. Orçamento: JavaScript inicial até 200 KB gzip, CSS até 50 KB
gzip, sem fonte externa, sem imagem pesada. Gate executável em
scripts/perf-budget.mjs. Sem JavaScript, o relatório em report/index.html
entrega os mesmos fatos.

## Stack
HTML, CSS e JavaScript puros justificados: o painel é leitura de dado estático
gerado pelo pipeline Python; Astro ou Vite adicionariam build e dependência sem
ganho de leitura, e o orçamento de celular fica muito abaixo do teto. A regra
não é teto criativo: a identidade vem da grade, do termômetro e da tipografia.
