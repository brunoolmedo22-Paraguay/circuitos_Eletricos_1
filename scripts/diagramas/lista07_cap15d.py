"""Lista 07 — Figura 15.158 (medidas de fase em osciloscópio de duplo traço).

Parâmetros medidos nas coordenadas vetoriais do livro (grade 10 × 8; x em divisões a partir da borda esquerda):
(a) v1: amplitude 2,8 div, período 4 div, cruza o zero subindo em 0; v2: amplitude 1,2 div, período 4 div, em 0,8.
(b) v1: amplitude 1,4 div, período 6 div, cruza o zero subindo em 0,57; v2: amplitude 2 div, período 6 div, em 2,78.
"""

import math

from esquemas import Esquema, osciloscopio


def _sen(amp, per, x0):
    return lambda x: amp * math.sin(2 * math.pi * (x - x0) / per)


def fig_15_158() -> Esquema:
    d = Esquema(720, 380, "Figura 15.158")
    osciloscopio(d, 30, 26, div=30, tracos=[_sen(2.8, 4, 0), _sen(1.2, 4, 0.8)],
                 rotulos=[(1.55, 2.75, "v_1"), (2.55, 1.35, "v_2")],
                 legenda=["Sensibilidade vertical = 0,5 V/div.", "Sensibilidade horizontal = 0,2 ms/div.", "(a)"])
    osciloscopio(d, 390, 26, div=30, tracos=[_sen(1.4, 6, 0.57), _sen(2.0, 6, 2.78)],
                 rotulos=[(1.65, 1.75, "v_1"), (4.4, 2.35, "v_2")],
                 legenda=["Sensibilidade vertical = 2 V/div.", "Sensibilidade horizontal = 10 µs/div.", "(b)"])
    return d


FIGURAS = {"15.158": fig_15_158}
