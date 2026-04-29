from __future__ import annotations
import random

from .carta import Carta
from .deck import Deck
from .enums import CorReino, NomeTribo
from .ficha_gloria import FichaGloria
from .jogo import Jogo
from .jogador import Jogador
from .reino import Reino
from .tribo import Tribo
from .habilidade import HabilidadeNula


# Valores dos Glory Tokens embaralhados e distribuídos (RF02)
VALORES_FICHAS_GLORIA = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18]
CARTAS_POR_TRIBO = 12  # quantidade de cartas por tribo no deck base


class FabricaJogo:
    """Monta todos os componentes e entrega um Jogo pronto para configurar."""

    @staticmethod
    def montar(nomes_jogadores: list[str]) -> Jogo:
        reinos = FabricaJogo._criar_reinos()
        deck = FabricaJogo._criar_deck()
        jogadores = FabricaJogo._criar_jogadores(nomes_jogadores)

        jogo = Jogo()
        jogo.configurar_partida(jogadores, deck, reinos)
        return jogo

    @staticmethod
    def _criar_reinos() -> list[Reino]:
        # RF02 — embaralha fichas e distribui 3 por reino em ordem crescente
        fichas_pool = VALORES_FICHAS_GLORIA.copy()
        random.shuffle(fichas_pool)

        reinos = []
        for i, cor in enumerate(CorReino):
            valores = sorted(fichas_pool[i * 3: i * 3 + 3])
            fichas = [
                FichaGloria(valor=valores[j], espaco=j + 1)
                for j in range(3)
            ]
            reinos.append(Reino(cor=cor, fichas_gloria=fichas))
        return reinos

    @staticmethod
    def _criar_deck() -> Deck:
        # RF04 — 4 tribos fixas
        tribos = [Tribo(nome, HabilidadeNula()) for nome in list(NomeTribo) if nome != NomeTribo.DRAGAO]

        cartas: list[Carta] = []
        id_counter = 1
        for tribo in tribos:
            for cor in CorReino:
                for _ in range(CARTAS_POR_TRIBO // len(list(CorReino))):
                    cartas.append(Carta(id=id_counter, tribo=tribo, cor_reino=cor))
                    id_counter += 1

        deck = Deck(cartas)
        deck.embaralhar()
        return deck

    @staticmethod
    def _criar_jogadores(nomes: list[str]) -> list[Jogador]:
        cores = list(CorReino)
        random.shuffle(cores)
        return [
            Jogador(id=i + 1, nome=nome, cor=cores[i])
            for i, nome in enumerate(nomes)
        ]
