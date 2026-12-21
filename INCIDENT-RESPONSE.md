# Resposta a incidentes

1. Confirmar o fato na fonte primária (página ao vivo, CI, API do GitHub).
2. Se número publicado estiver errado ou vencido, corrigir recorte e manifesto
   na mesma passada, reconstruir e republicar; nunca deixar número errado no ar.
3. Se houver segredo exposto, revogar na origem antes de qualquer limpeza de
   histórico e registrar o ocorrido sem reproduzir o segredo.
4. Registrar causa, correção e verificação no CHANGELOG.
