"""Teto de 5 MiB pos-descompressao: falha fechado, sem truncar."""

import pytest

from registro_com_limite_mcp.limite import (
    LIMITE_BYTES,
    RespostaGrandeDemais,
    host_permitido,
    ler_com_limite,
)


def test_leitura_abaixo_do_teto_junta_partes():
    assert ler_com_limite([b"ab", b"cd", b""]) == b"abcd"
    assert ler_com_limite([]) == b""


def test_leitura_no_teto_exato_passa():
    assert ler_com_limite([b"x" * 10], limite=10) == b"x" * 10


def test_acima_do_teto_aborta_sem_truncar():
    with pytest.raises(RespostaGrandeDemais, match="acima do teto"):
        ler_com_limite([b"x" * 6, b"y" * 6], limite=10)


def test_caso_cve_resposta_gigante_em_partes():
    partes = (b"z" * (1024 * 1024) for _ in range(6))
    with pytest.raises(RespostaGrandeDemais):
        ler_com_limite(partes)


def test_limite_invalido_reprova():
    with pytest.raises(ValueError, match="limite positivo"):
        ler_com_limite([b"a"], limite=0)


def test_hosts_permitidos_allowlist():
    assert host_permitido("registry.npmjs.org")
    assert host_permitido(" PyPI.org ")
    assert not host_permitido("exemplo.invalid")
    assert LIMITE_BYTES == 5 * 1024 * 1024
