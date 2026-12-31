# Produto: Registro Com Limite MCP

Servidor MCP local com ferramentas de validar pacote npm, PyPI e NuGet com teto de bytes pos-descompressao, timeout, limite de redirecionamento, allowlist de host e auditoria por contagens, mais demo que simula README gigante e mostra a falha fechada.

Dor: Validacao de posse de pacote sem limite de recursos no MCP Registry permite a publicador autenticado esgotar memoria com metadados e README gigantes.

Fonte e data: Advisory do MCP Registry GHSA-mhxw-4xfx-4f28 e CVE-2026-162304, divulgados em 29 e 30/12/2026: versoes antes de 1.8.57 afetadas, correcao limita cada resposta a 5 MiB apos descompressao e falha em vez de truncar.

Limites: Nao acessa registro real sem configuracao explicita e nunca executa codigo do pacote validado. Nao substitui atualizar o MCP Registry para 1.8.57 ou superior.

## Árvore de oportunidade
Classes de Kano: Obrigatória, Unidimensional, Atrativa, Indiferente e Reversa. CD3 e Pré-mortem registrados. Hipótese registrada sem amostra, sem inventar numero de usuarios.
