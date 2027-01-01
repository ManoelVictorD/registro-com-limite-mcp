"""Leitura com teto de 5 MiB pos-descompressao (CVE-2026-162304).

Falha fechado ao passar do teto: nunca trunca em silencio, nunca
guarda a resposta inteira antes de contar.
"""

from __future__ import annotations

LIMITE_BYTES = 5 * 1024 * 1024
HOSTS_PERMITIDOS = frozenset({"registry.npmjs.org", "pypi.org", "files.pythonhosted.org", "api.nuget.org"})


class RespostaGrandeDemais(ValueError):
    """Resposta acima do teto; mensagem sem conteudo do pacote."""


def ler_com_limite(partes, limite: int = LIMITE_BYTES) -> bytes:
    if limite <= 0:
        raise ValueError("limite positivo obrigatorio")
    total = 0
    blocos: list[bytes] = []
    for parte in partes:
        total += len(parte)
        if total > limite:
            raise RespostaGrandeDemais(f"resposta acima do teto de {limite} bytes; leitura abortada")
        blocos.append(bytes(parte))
    return b"".join(blocos)


def host_permitido(host: str) -> bool:
    return host.strip().lower() in HOSTS_PERMITIDOS
