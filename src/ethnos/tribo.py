from __future__ import annotations
from .enums import NomeTribo
from .habilidade import Habilidade, HabilidadeNula


class Tribo:
    """RF04 — 4 tribos fixas em todas as partidas."""

    def __init__(self, nome: NomeTribo, habilidade: Habilidade | None = None) -> None:
        self.nome: NomeTribo = nome
        self.habilidade: Habilidade = habilidade if habilidade else HabilidadeNula()

    def __repr__(self) -> str:
        return f"Tribo({self.nome.value})"
