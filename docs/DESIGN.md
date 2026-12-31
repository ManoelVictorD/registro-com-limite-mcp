# Design: Registro Com Limite MCP

Identidade de catraca de biblioteca tecnica: preto fosco, etiqueta amarela de limite e medidor de bytes. Diferente do modelo.

Dor: Validacao de posse de pacote sem limite de recursos no MCP Registry permite a publicador autenticado esgotar memoria com metadados e README gigantes.

Fonte e data: Advisory do MCP Registry GHSA-mhxw-4xfx-4f28 e CVE-2026-162304, divulgados em 29 e 30/12/2026: versoes antes de 1.8.57 afetadas, correcao limita cada resposta a 5 MiB apos descompressao e falha em vez de truncar.

Limites: Nao acessa registro real sem configuracao explicita e nunca executa codigo do pacote validado. Nao substitui atualizar o MCP Registry para 1.8.57 ou superior.

## Jornada da tarefa principal
Blueprint de serviço, Percurso cognitivo, Divulgação progressiva e tree testing como praticas de UX da jornada. Estados vazio, erro, carregando e sucesso, foco visivel e movimento reduzido.


## Arsenal aplicado (referencia, decisao, evidencia)

- Referencia estudada: apache/apisix (A103). Decisao sustentada: limite, timeout e allowlist na borda. Evidencia no produto: limite.py com teto de 5 MiB pos-descompressao e hosts permitidos.
- Referencia estudada: nanopb/nanopb (A103/A109). Decisao sustentada: leitura limitada e falha fechada. Evidencia no produto: ler_com_limite aborta sem truncar, com teste do caso CVE-2026-162304.
