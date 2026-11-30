"""Lista 07 — figuras do capítulo 15 (Seções 15.8, 15.9 e 15.12), redesenhadas a partir dos dados técnicos do livro."""

import math
import re

from esquemas import AZUL, TAM, TRACO, Esquema, _num, rich


# ---------------------------------------------------------------------- auxiliares locais
def _texto_it(d: Esquema, x, y, s, ancora="middle", cor=TRACO, tam=TAM):
    """Texto com trechos em itálico marcados por ``~...~`` (o restante aceita a marcação de ``rich``)."""
    partes = re.split(r"~([^~]+)~", s)
    corpo = "".join(f'<tspan font-style="italic">{rich(p)}</tspan>' if i % 2 else rich(p)
                    for i, p in enumerate(partes))
    d._add(f'<text x="{_num(x)}" y="{_num(y)}" text-anchor="{ancora}" fill="{cor}" stroke="none" '
           f'font-size="{tam}">{corpo}</text>')


def _seta_curva(d: Esquema, a, c, b, cor=AZUL, largura=2):
    """Seta curva (Bézier quadrática a → b com controle c) e ponta cheia em b."""
    dx, dy = b[0] - c[0], b[1] - c[1]
    n = math.hypot(dx, dy) or 1.0
    ux, uy = dx / n, dy / n
    fim = (b[0] - ux * 6, b[1] - uy * 6)
    d.caminho(f"M{_num(a[0])} {_num(a[1])} Q{_num(c[0])} {_num(c[1])} {_num(fim[0])} {_num(fim[1])}",
              cor=cor, largura=largura)
    d._ponta(b, ux, uy, cor)


def _seta_fonte(d: Esquema, x, y, rotulo, comprimento=40):
    """Seta preta de corrente da fonte (acima do fio) com o rótulo acima dela, alinhado à esquerda."""
    d.corrente(x + comprimento / 2, y, "direita", comprimento=comprimento, cor=TRACO)
    _texto_it(d, x, y - 12, rotulo, ancora="start")


def _paralelo_basico(d: Esquema, xe, yt, yb, xs):
    """Fios de cima e de baixo de um circuito em paralelo com a fonte em ``xe`` e ramos em ``xs``."""
    d.fio((xe, yt), (xs[-1], yt))
    d.fio((xe, yb), (xs[-1], yb))
    for x in xs[:-1]:
        d.no(x, yt), d.no(x, yb)
    d.no(xe, yb)
    d.terra(xe, yb)


# ---------------------------------------------------------------------- figuras
def fig_15_144() -> Esquema:
    """Problema 27 (p. 588): fonte E; Is = 2 A ∠ 0°; R = 10 Ω ∥ X_L = 20 Ω; I_R, I_L; Y_T."""
    d = Esquema(640, 330, "Figura 15.144")
    xe, xr, xl, yt, yb = 120, 340, 550, 90, 270
    ym = (yt + yb) / 2
    d.fonte_ca((xe, yt), (xe, yb), sinais=False)
    d.tensao((xe - 32, ym - 42), (xe - 32, ym + 42))
    d.texto(xe - 36, ym + 6, "**E**", cor=AZUL, italico=True)
    _seta_fonte(d, xe + 12, yt - 16, "~**I**~_s = 2 A ∠ 0°")
    d.seta_impedancia(xe + 30, ym - 44, "Y_T", rotulo_abaixo=True)
    d.resistor((xr, yt), (xr, yb), rot=["10 Ω"], lado="direita", oposto=["R"])
    d.indutor((xl, yt), (xl, yb), rot=["20 Ω"], lado="direita", oposto=["X_L"])
    _paralelo_basico(d, xe, yt, yb, [xr, xl])
    d.corrente(xr + 14, yt + 32, "baixo", "**I**_R", lado="direita", dist=8)
    d.corrente(xl + 14, yt + 32, "baixo", "**I**_L", lado="direita", dist=8)
    return d


def fig_15_145() -> Esquema:
    """Problema 28 (p. 588): fonte E; Is = 2 mA ∠ 20°; R = 10 kΩ ∥ C = 0,13 µF; f = 60 Hz; I_R, I_C."""
    d = Esquema(660, 330, "Figura 15.145")
    xe, xr, xc, yt, yb = 120, 340, 550, 90, 270
    ym = (yt + yb) / 2
    d.fonte_ca((xe, yt), (xe, yb), sinais=False)
    d.tensao((xe - 32, ym - 42), (xe - 32, ym + 42))
    d.texto(xe - 36, ym + 6, "**E**", cor=AZUL, italico=True)
    _seta_fonte(d, xe + 12, yt - 16, "~**I**~_s = 2 mA ∠ 20°")
    d.resistor((xr, yt), (xr, yb), rot=["10 kΩ"], lado="direita", oposto=["R"])
    d.capacitor((xc, yt), (xc, yb), rot=["0,13 µF"], lado="direita", oposto=["C"])
    _paralelo_basico(d, xe, yt, yb, [xr, xc])
    _texto_it(d, xe - 20, yb + 4, "~f~ = 60 Hz", ancora="end")
    d.corrente(xr + 14, yt + 32, "baixo", "**I**_R", lado="direita", dist=8)
    d.corrente(xc + 14, yt + 32, "baixo", "**I**_C", lado="direita", dist=8)
    return d


def _paralelo_rlc_fonte_corrente(d, xe, xs, yt, yb, rotulo_fonte, rotulos):
    """Fonte de corrente (seta para cima) com tensão e (+ em cima) e três ramos R, L, C com i_R, i_L, i_C."""
    ym = (yt + yb) / 2
    d.fonte_corrente((xe, yt), (xe, yb), para="p1")
    _texto_it(d, xe - 28, ym + 6, rotulo_fonte, ancora="end")
    d.tensao((xe + 52, yt + 24), (xe + 52, yb - 24))
    _texto_it(d, xe + 30, ym + 6, "~e~", ancora="start", cor=AZUL)
    xr, xl, xc = xs
    (nr, vr), (nl, vl), (nc, vc) = rotulos
    d.resistor((xr, yt), (xr, yb), rot=[vr], lado="direita", oposto=[nr])
    d.indutor((xl, yt), (xl, yb), rot=[vl], lado="direita", oposto=[nl])
    d.capacitor((xc, yt), (xc, yb), rot=[vc], lado="direita", oposto=[nc])
    _paralelo_basico(d, xe, yt, yb, list(xs))
    for x, nome in zip(xs, ("R", "L", "C")):
        _texto_seta = f"~i~_{nome}"
        d.corrente(x + 14, yt + 30, "baixo")
        _texto_it(d, x + 24, yt + 34, _texto_seta, ancora="start", cor=AZUL)


def fig_15_146() -> Esquema:
    """Problema 29 (p. 589): is = 3 sen(377t + 60°); R = 1,2 Ω ∥ X_L = 2 Ω ∥ X_C = 5 Ω; e; i_R, i_L, i_C."""
    d = Esquema(720, 320, "Figura 15.146")
    _paralelo_rlc_fonte_corrente(d, 220, (370, 510, 650), 80, 260, "~i~_s = 3 sen(377~t~ + 60°)",
                                 (("R", "1,2 Ω"), ("X_L", "2 Ω"), ("X_C", "5 Ω")))
    return d


def fig_15_147() -> Esquema:
    """Problema 30 (p. 589): is = 5 × 10⁻³ sen(1.000t − 20°); R = 3 kΩ ∥ L = 3,9 H ∥ C = 0,12 µF; e; i_R, i_L, i_C."""
    d = Esquema(770, 320, "Figura 15.147")
    _paralelo_rlc_fonte_corrente(d, 265, (410, 540, 670), 80, 260, "~i~_s = 5 × 10^{−3} sen(1.000~t~ − 20°)",
                                 (("R", "3 kΩ"), ("L", "3,9 H"), ("C", "0,12 µF")))
    return d


def fig_15_148() -> Esquema:
    """Problema 31 (p. 589): divisores de corrente (a) R ∥ X_L; (b) X_L ∥ (R + X_C); (c) X_L1 ∥ (X_C + X_L2), + R."""
    d = Esquema(770, 560, "Figura 15.148")
    # (a) terminais à esquerda; I = 20 A ∠ 40°; R = 22 Ω ∥ X_L = 60 Ω; I1 e I2 para baixo
    x0, xr, xl, yt, yb = 36, 186, 306, 50, 230
    d.terminal(x0, yt), d.terminal(x0, yb)
    d.fio((x0 + 4.5, yt), (xl, yt))
    d.fio((x0 + 4.5, yb), (xl, yb))
    d.resistor((xr, yt), (xr, yb), rot=["22 Ω"], lado="direita", oposto=["R"])
    d.indutor((xl, yt), (xl, yb), rot=["60 Ω"], lado="direita", oposto=["X_L"])
    d.no(xr, yt), d.no(xr, yb)
    d.corrente(x0 + 38, yt + 16, "direita", cor=TRACO)
    d.texto(x0 - 6, yt + 44, "**I** = 20 A ∠ 40°", ancora="start")
    d.corrente(xr + 14, yt + 32, "baixo", "**I**_1", lado="direita", dist=8)
    d.corrente(xl + 14, yt + 32, "baixo", "**I**_2", lado="direita", dist=8)
    d.texto((x0 + xl) / 2, yb + 36, "(a)")

    # (b) I = 6 A ∠ 30°; X_L = 4 Ω ∥ (R = 12 Ω + X_C = 6 Ω); I1 no ramo de cima, I2 no de baixo
    xi, xa, xb, xo, ym = 390, 496, 704, 756, 140
    ys, yi = ym - 66, ym + 66
    d.fio((xi, ym), (xa, ym))
    d.corrente(xi + 30, ym - 12, "direita", cor=TRACO)
    d.texto(xi, ym - 30, "**I** = 6 A ∠ 30°", ancora="start")
    d.fio((xa, ys), (xa, yi))
    d.fio((xb, ys), (xb, yi))
    d.fio((xb, ym), (xo, ym))
    d.no(xa, ym), d.no(xb, ym)
    d.indutor((xa, ys), (xb - 60, ys), rot=["X_L"], oposto=["4 Ω"])
    d.fio((xb - 60, ys), (xb, ys))
    d.corrente(xb - 34, ys - 16, "direita", "**I**_1", lado="acima", dist=13)
    d.resistor((xa, yi), (xa + 100, yi), rot=["R"], oposto=["12 Ω"])
    d.capacitor((xa + 150, yi), (xb, yi), rot=["X_C"], oposto=["6 Ω"])
    d.fio((xa + 100, yi), (xa + 150, yi))
    d.corrente(xa + 124, yi - 14, "direita", "**I**_2", lado="acima", dist=12, comprimento=26)
    d.texto((xi + xo) / 2, yb + 36, "(b)")

    # (c) I = 4 A ∠ 0°; X_L1 = 20 Ω ∥ (X_C = 10 Ω + X_L2 = 40 Ω), em série com R = 1,2 kΩ; I2 sobe no fim do ramo de baixo
    xi, xa, xb, xo, ym = 130, 240, 500, 660, 400
    ys, yi = ym - 66, ym + 66
    d.fio((xi, ym), (xa, ym))
    d.corrente(xi + 30, ym - 12, "direita", cor=TRACO)
    d.texto(xi, ym - 30, "**I** = 4 A ∠ 0°", ancora="start")
    d.fio((xa, ys), (xa, yi))
    d.fio((xb, ys), (xb, yi))
    d.no(xa, ym), d.no(xb, ym)
    d.indutor((xa + 40, ys), (xb - 80, ys), rot=["X_{L1}"], oposto=["20 Ω"])
    d.fio((xa, ys), (xa + 40, ys))
    d.fio((xb - 80, ys), (xb, ys))
    d.corrente(xb - 40, ys - 16, "direita", "**I**_1", lado="acima", dist=13)
    d.capacitor((xa, yi), (xa + 110, yi), rot=["X_C"], oposto=["10 Ω"])
    d.indutor((xa + 110, yi), (xb, yi), rot=["X_{L2}"], oposto=["40 Ω"])
    _seta_curva(d, (xb - 10, yi + 18), (xb + 16, yi + 16), (xb + 16, yi - 24))
    d.texto(xb + 26, yi + 22, "**I**_2", ancora="start", cor=AZUL)
    d.resistor((xb, ym), (xo, ym), rot=["R"], oposto=["1,2 kΩ"])
    d.texto((xi + xo) / 2, yi + 76, "(c)")
    return d


def fig_15_154() -> Esquema:
    """Problema 39 (p. 590): is = √2 sen 2π1.000t; fonte e; R = 220 Ω ∥ C = 1 µF ∥ L = 10 mH ∥ C = 1 µF; i_R, i_L."""
    d = Esquema(770, 340, "Figura 15.154")
    xe, xr, xc1, xl, xc2, yt, yb = 110, 260, 400, 540, 690, 90, 280
    ym = (yt + yb) / 2
    d.fonte_ca((xe, yt), (xe, yb), sinais=False)
    d.tensao((xe - 32, ym - 42), (xe - 32, ym + 42))
    _texto_it(d, xe - 36, ym + 6, "~e~", cor=AZUL)
    _seta_fonte(d, xe + 12, yt - 16, "~i~_s = √2 sen 2π 1.000~t~")
    d.resistor((xr, yt), (xr, yb), rot=["220 Ω"], lado="direita", oposto=["R"])
    d.capacitor((xc1, yt), (xc1, yb), rot=["1 µF"], lado="direita", oposto=["C"])
    d.indutor((xl, yt), (xl, yb), rot=["L = 10 mH"], lado="direita")
    d.capacitor((xc2, yt), (xc2, yb), rot=["1 µF"], lado="direita", oposto=["C"])
    _paralelo_basico(d, xe, yt, yb, [xr, xc1, xl, xc2])
    d.corrente(xr + 14, yt + 32, "baixo")
    _texto_it(d, xr + 24, yt + 36, "~i~_R", ancora="start", cor=AZUL)
    d.corrente(xl + 14, yt + 32, "baixo")
    _texto_it(d, xl + 24, yt + 36, "~i~_L", ancora="start", cor=AZUL)
    return d


def fig_15_155() -> Esquema:
    """Problema 40 (p. 590): E = 100 V ∠ 0°; I = 40 A ∠ θ; 20 Ω ∥ caixa "?"."""
    d = Esquema(620, 340, "Figura 15.155")
    xe, xr, xbx, yt, yb = 180, 310, 440, 100, 260
    ym = (yt + yb) / 2
    d.fonte_ca((xe, yt), (xe, yb), mais="p1")
    _texto_it(d, xe - 34, ym + 6, "~**E**~ = 100 V ∠ 0°", ancora="end")
    _seta_fonte(d, xe + 12, yt - 16, "**I** = 40 A ∠ θ")
    d.resistor((xr, yt), (xr, yb), rot=["20 Ω"], lado="direita")
    d.fio((xe, yt), (xbx, yt))
    d.fio((xe, yb), (xbx, yb))
    d.no(xr, yt), d.no(xr, yb), d.no(xe, yb)
    d.terra(xe, yb)
    d.caixa(xbx, yt - 44, 140, yb - yt + 88, ["**?**"], tam=30)
    return d


FIGURAS = {
    "15.144": fig_15_144,
    "15.145": fig_15_145,
    "15.146": fig_15_146,
    "15.147": fig_15_147,
    "15.148": fig_15_148,
    "15.154": fig_15_154,
    "15.155": fig_15_155,
}
