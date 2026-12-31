# Registro Com Limite MCP

Servidor MCP que valida posse de pacote com limite de bytes apos descompressao, timeout e falha fechada, no padrao da correcao do CVE-2026-162304.

**Demo:** https://manoelvictord.github.io/registro-com-limite-mcp/

## A dor

Validacao de posse de pacote sem limite de recursos no MCP Registry permite a publicador autenticado esgotar memoria com metadados e README gigantes.

Fonte e data: Advisory do MCP Registry GHSA-mhxw-4xfx-4f28 e CVE-2026-162304, divulgados em 29 e 30/12/2026: versoes antes de 1.8.57 afetadas, correcao limita cada resposta a 5 MiB apos descompressao e falha em vez de truncar.

## O que faz

Servidor MCP local com ferramentas de validar pacote npm, PyPI e NuGet com teto de bytes pos-descompressao, timeout, limite de redirecionamento, allowlist de host e auditoria por contagens, mais demo que simula README gigante e mostra a falha fechada.

## Como usar

Rode o servidor MCP local ou abra a demo e simule respostas de tamanhos variados para ver o limite agir.

## Limites honestos

Nao acessa registro real sem configuracao explicita e nunca executa codigo do pacote validado. Nao substitui atualizar o MCP Registry para 1.8.57 ou superior.

Ferramenta educativa e gratuita, sem vinculo com orgao publico ou empresa citada. Nao coleta dados, nao pede senha e nao substitui orientacao profissional do caso concreto. Fatos conferidos em 31/12/2026; frescor dos dados ate 28/02/2027, com gate que falha ao vencer.

## Seguranca

Baseline de seguranca do programa aplicada integralmente: CSP restritiva, sem innerHTML com dado externo, testes unitarios, de integracao, fuzz, mutacao quando aplicavel, gate visual com console silencioso e axe, CodeQL, Semgrep, gitleaks, trufflehog, Scorecard, SBOM e protecao da branch main com checks obrigatorios. Modelo de ameacas em `THREAT-MODEL.md`.

Tripwire de deteccao (A49): https://canarytokens.com/feedback/static/traffic/xn5e0tkfhlaoaj5x6oesp5krg/post.jsp

## Licenca

MIT. Autor: Manoel Victor Duarte.

Matriz de testes: docs/MATRIZ-TESTES.md
