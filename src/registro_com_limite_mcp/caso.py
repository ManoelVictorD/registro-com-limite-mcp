"""Base versionada do caso e dos valores públicos de exemplo.

Somente fatos registrados na fonte aprovada do lote entram aqui. O que
a fonte não informa fica null e declarado, nunca preenchido por chute.
A validade e conferida por script e workflow agendado de frescor.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

# Dado versionado dentro do proprio pacote, lido por caminho relativo ao
# modulo: funciona instalado e no repositorio, sem depender de
# importlib.resources (alerta Semgrep python37-compatibility-importlib2).
_CASO_JSON = Path(__file__).resolve().parent / "data" / "caso.json"


def carregar_caso() -> dict[str, Any]:
    texto = _CASO_JSON.read_text(encoding="utf-8")
    dados: dict[str, Any] = json.loads(texto)
    return dados


def valores_publicos() -> dict[str, Any]:
    caso = carregar_caso()
    valores: dict[str, Any] = caso.get("valores_publicos", {})
    return valores
