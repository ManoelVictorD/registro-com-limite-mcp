# Operacao do registro MCP com limite de recursos

## Subida

Conferencia local antes de publicar: `python3 -m pytest tests -q` e leitura de `src/registro_com_limite_mcp/caso.py`.
Servidor MCP local documentado no README e demonstracao pelo Pages. Antes
de publicar, a suite Python precisa provar o teto de bytes apos
descompressao, o timeout de validacao e a falha fechada quando o metadado
passa do limite, no padrao da correcao do CVE-2026-162304.

## Saude
Uptime da demonstracao e do security.txt. Saude do validador e recusar
pacote gigante sem consumir memoria proporcional ao tamanho declarado:
metadado de README enorme nao pode virar alocacao enorme. Tempo de validacao
crescendo com entrada hostil e sinal de regressao.

## Diagnostico
Reproduza com pacote sintetico comprimido que expande alem do teto e com
metadado lento, sempre em teste local. Confira a ordem das defesas: limite
antes de descomprimir tudo, contagem durante a leitura, timeout total e
erro fechado sem publicar posse parcial.

## Rollback
Rollback volta a versao anterior do validador somente mantendo teto e
timeout; relaxar limite para destravar publicacao nao e rollback, e
reabertura da falha. A demonstracao volta pelo Pages com a regra anterior
declarada.

## Escalacao
Responsavel: Manoel Victor Duarte. Bypass de limite ou de timeout escala no
mesmo dia, porque publicador autenticado nao pode esgotar memoria do
registro com um unico pacote.
