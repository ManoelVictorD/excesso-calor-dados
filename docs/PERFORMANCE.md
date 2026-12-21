# Performance

Orçamento de celular: LCP até 2,5 s, CLS até 0,1 e INP até 200 ms em aparelho
intermediário em rede móvel lenta; JavaScript inicial até 200 KB gzip, CSS até
50 KB gzip, fontes externas zero, imagem principal nenhuma. Gate executável:
node scripts/perf-budget.mjs soma HTML, CSS e JavaScript do painel em gzip e
reprova acima de 60 KB, bem abaixo do teto do programa.
