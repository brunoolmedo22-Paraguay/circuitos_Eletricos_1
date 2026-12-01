"""Lista 07 — figuras do capítulo 16 (circuitos CA série-paralelo, Problemas p. 612–615), redesenhadas a partir
dos dados técnicos do livro (topologia, valores, rótulos, polaridades e sentidos)."""

from __future__ import annotations

import math
from html import escape

from esquemas import AZUL, TRACO, Esquema, _num


# ---------------------------------------------------------------------- auxiliares locais
def _seta_dobrada(d: Esquema, *pts):
    """Seta de corrente em “L” (azul): segue os pontos dados e termina com a ponta no último."""
    if len(pts) > 2:
        d.caminho(" ".join(f"{'M' if i == 0 else 'L'}{_num(x)} {_num(y)}" for i, (x, y) in enumerate(pts[:-1])),
                  cor=AZUL, largura=2)
    d.seta(pts[-2], pts[-1])


def _tensao_tracejada(d: Esquema, pa, pb, rotulo, italico=False, folga=20):
    """Tensão entre dois pontos indicada por seta tracejada de duas pontas, interrompida no rótulo (centro)."""
    ux, uy = pb[0] - pa[0], pb[1] - pa[1]
    n = math.hypot(ux, uy)
    ux, uy = ux / n, uy / n
    mx, my = (pa[0] + pb[0]) / 2, (pa[1] + pb[1]) / 2
    d.seta((mx - ux * folga, my - uy * folga), pa, tracejado=True)
    d.seta((mx + ux * folga, my + uy * folga), pb, tracejado=True)
    d.texto(mx, my + 6, rotulo, cor=AZUL, italico=italico)


def _texto_misto(d: Esquema, x, y, partes, ancora="end", cor=TRACO, tam=16):
    """Texto com trechos em itálico: ``partes`` = [(texto, italico), ...]."""
    spans = "".join(f'<tspan font-style="italic">{escape(s)}</tspan>' if it else escape(s) for s, it in partes)
    d._add(f'<text x="{_num(x)}" y="{_num(y)}" text-anchor="{ancora}" fill="{cor}" stroke="none" '
           f'font-size="{tam}">{spans}</text>')


def _ponto(p, q, t):
    return p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t


def _rotulo_em(d: Esquema, p, q, t, normal, dist, s, cor=TRACO, italico=False):
    """Texto centrado no ponto da fração ``t`` de p→q, afastado ``dist`` px na direção ``normal`` (unitária)."""
    x, y = _ponto(p, q, t)
    d.texto(x + normal[0] * dist, y + normal[1] * dist + 5.5, s, cor=cor, italico=italico)


def _sinais(d: Esquema, x, ymais, ymenos, cor=TRACO):
    d.texto(x, ymais + 6, "+", cor=cor, tam=18)
    d.texto(x, ymenos + 6, "−", cor=cor, tam=18)


# ---------------------------------------------------------------------- figuras
def fig_16_38() -> Esquema:
    """Problema 1 (p. 612): E = 14 V∠0°; X_L = 4 Ω em série com (X_C = 8 Ω ∥ R = 12 Ω)."""
    d = Esquema(720, 372, "Figura 16.38")
    xs, yt, yb = 150, 140, 312
    xa, xb, xr = 390, 570, 670
    ys = (yt + yb) / 2
    d.fonte_ca((xs, yt), (xs, yb), rot=["14 V ∠ 0°"], lado="direita", mais="p1")
    d.texto(xs - 32, ys + 6, "**E**", "end")
    d.indutor((xs, yt), (xa, yt), rot=["X_L"], dist=20, oposto=["4 Ω"])
    d.tensao((236, yt - 52), (304, yt - 52), "**V**_L")
    d.fio((xa, yt - 55), (xa, yt + 55))
    d.fio((xb, yt - 55), (xb, yt + 55))
    d.capacitor((xa, yt - 55), (xb, yt - 55), rot=["X_C"], dist=25, oposto=["8 Ω"])
    d.resistor((xa, yt + 55), (xb, yt + 55), rot=["R"], oposto=["12 Ω"])
    d.fio((xb, yt), (xr, yt), (xr, yb), (xs, yb))
    d.no(xa, yt), d.no(xb, yt), d.no(xs, yb)
    d.terra(xs, yb)
    _seta_dobrada(d, (xs + 13, yt + 48), (xs + 13, yt + 15), (xs + 58, yt + 15))  # Is: sobe e segue para a direita
    d.texto(xs + 38, yt + 42, "**I**_s", cor=AZUL)
    d.seta_impedancia(174, ys + 44, "Z_T", rotulo_abaixo=True)
    # I2: sai do ramo de R e sobe pelo lado direito do paralelo; I1: desce pelo fio da direita e volta pelo de baixo
    _seta_dobrada(d, (xb - 34, yt + 73), (xb + 16, yt + 73), (xb + 16, yt + 14))
    d.texto(xb + 12, yt + 100, "**I**_2", cor=AZUL)
    _seta_dobrada(d, (xr + 16, yb - 52), (xr + 16, yb + 16), (xr - 36, yb + 16))
    d.texto(xr - 2, yb + 42, "**I**_1", cor=AZUL)
    return d


def fig_16_39() -> Esquema:
    """Problemas 2 e 15 (p. 612): E = 30 V∠0°; R1 = 3 Ω; X_L = 6 Ω; (R2 = 2 Ω ∥ X_C = 8 Ω)."""
    d = Esquema(740, 352, "Figura 16.39")
    xs, yt, yb = 180, 140, 300
    xa, xb, xr = 480, 640, 700
    ys = (yt + yb) / 2
    d.fonte_ca((xs, yt), (xs, yb), rot=["**E** = 30 V ∠ 0°"], lado="esquerda", mais="p1")
    d.resistor((xs, yt), (350, yt), rot=["R_1"], oposto=["3 Ω"])
    d.indutor((350, yt), (xa, yt), rot=["X_L = 6 Ω"], lado="abaixo")
    d.tensao((385, yt - 30), (445, yt - 30), "**V**_L")
    d.fio((xa, yt - 50), (xa, yt + 50))
    d.fio((xb, yt - 50), (xb, yt + 50))
    d.resistor((xa, yt - 50), (xb, yt - 50), rot=["R_2"], oposto=["2 Ω"])
    d.capacitor((xa, yt + 50), (xb, yt + 50), rot=["X_C"], dist=25, oposto=["8 Ω"])
    d.corrente(xb - 34, yt + 68, "direita", "**I**_C", lado="abaixo", dist=8)
    d.fio((xb, yt), (xr, yt), (xr, yb), (xs, yb))
    d.no(xa, yt), d.no(xb, yt), d.no(xs, yb)
    d.terra(xs, yb)
    d.corrente(216, yt + 20, "direita", "**I**_s", lado="abaixo", dist=8)
    d.seta_impedancia(204, ys + 36, "Z_T", rotulo_abaixo=True)
    return d


def fig_16_40() -> Esquema:
    """Problema 3 (p. 612): E = 60 V∠0°; X_L = 12 Ω em paralelo com (R2 = 9,1 Ω + X_C = 12 Ω)."""
    d = Esquema(700, 370, "Figura 16.40")
    xs, x2, x3, yt, yb = 190, 380, 570, 60, 316
    ys = (yt + yb) / 2
    d.fonte_ca((xs, yt), (xs, yb), rot=["**E** = 60 V ∠ 0°"], lado="esquerda", mais="p1")
    d.indutor((x2, yt), (x2, yb), rot=["X_L = 12 Ω"], lado="direita", dist=20)
    d.resistor((x3, yt), (x3, 176), rot=["9,1 Ω"], lado="direita", oposto=["R_2"])
    d.capacitor((x3, 176), (x3, yb), rot=["X_C = 12 Ω"], lado="direita")
    d.tensao((x3 - 38, 214), (x3 - 38, 278), "**V**_C", (x3 - 38, 246))
    d.fio((xs, yt), (x3, yt))
    d.fio((xs, yb), (x3, yb))
    d.no(x2, yt), d.no(x2, yb), d.no(xs, yb)
    d.terra(xs, yb)
    d.corrente(226, yt + 20, "direita", "**I**_s", lado="abaixo", dist=8)
    d.seta_impedancia(216, ys - 12, "Z_T", rotulo_abaixo=True)
    d.corrente(x3 - 14, yt + 26, "baixo", "**I**_2", lado="esquerda", dist=10, comprimento=28)
    return d


def fig_16_41() -> Esquema:
    """Problema 4 (p. 612): I = 4 mA∠0°; R1 = 2 kΩ; (X_C = 4 kΩ ∥ X_L1 = 6 kΩ); (R2 ∥ R3 ∥ X_L2)."""
    d = Esquema(780, 352, "Figura 16.41")
    xs, yt, yb = 175, 140, 300
    xa, xb, xc, xd, xr = 320, 460, 530, 710, 750
    ys = (yt + yb) / 2
    d.fonte_corrente((xs, yt), (xs, yb), rot=["**I** = 4 mA ∠ 0°"], lado="esquerda", para="p1")
    _sinais(d, xs - 16, ys - 28, ys + 28)
    d.resistor((xs, yt), (xa, yt), rot=["R_1"], oposto=["2 kΩ"])
    # primeiro paralelo: X_C ∥ X_L1
    d.fio((xa, yt - 50), (xa, yt + 50))
    d.fio((xb, yt - 50), (xb, yt + 50))
    d.capacitor((xa, yt - 50), (xb, yt - 50), rot=["X_C"], dist=25, oposto=["4 kΩ"])
    d.indutor((xa, yt + 50), (xb, yt + 50), rot=["X_{L1}"], dist=20, oposto=["6 kΩ"])
    d.fio((xb, yt), (xc, yt))
    # segundo paralelo: R2 ∥ R3 ∥ X_L2
    d.fio((xc, yt - 72), (xc, yt + 72))
    d.fio((xd, yt - 72), (xd, yt + 72))
    d.resistor((xc, yt - 72), (xd, yt - 72), oposto=["R_2 = 6,8 kΩ"], lado="acima")
    d.tensao((588, yt - 102), (652, yt - 102), "**V**_2")
    d.resistor((xc, yt), (xd, yt), oposto=["R_3 = 6,8 kΩ"], lado="acima")
    d.indutor((xc, yt + 72), (670, yt + 72), oposto=["X_{L2} = 8 kΩ"], lado="acima")
    d.fio((670, yt + 72), (xd, yt + 72))
    d.corrente(688, yt + 90, "direita", "**I**_L", lado="abaixo", dist=8)
    d.fio((xd, yt), (xr, yt), (xr, yb), (xs, yb))
    d.no(xa, yt), d.no(xb, yt), d.no(xc, yt), d.no(xd, yt), d.no(xs, yb)
    d.terra(xs, yb)
    d.seta_impedancia(200, ys - 8, "Z_T", rotulo_abaixo=True)
    return d


def fig_16_42() -> Esquema:
    """Problema 5 (p. 612): E = 100 V∠0° no ramo central; ramo X_C3 + X_L; ramo R2 + (X_C1 ∥ X_C2)."""
    d = Esquema(760, 372, "Figura 16.42")
    xl, xs, xr, xr2, yt, yb = 170, 345, 500, 610, 60, 316
    ym = 186
    d.capacitor((xl, yt), (xl, ym), rot=["200 Ω"], lado="direita", oposto=["X_{C3}"])
    d.indutor((xl, ym), (xl, yb), rot=["600 Ω"], lado="direita", dist=20, oposto=["X_L"])
    d.fonte_ca((xs, yt), (xs, yb), rot=["**E** = 100 V ∠ 0°"], lado="esquerda", mais="p1")
    d.corrente(xs + 12, yt + 42, "cima", "**I**", lado="direita", dist=8)
    d.resistor((xr, yt), (xr, ym), rot=["100 Ω"], lado="direita", oposto=["R_2"])
    d.fio((xr, ym), (xr2, ym))
    d.capacitor((xr, ym), (xr, yb), rot=["X_{C1} = 400 Ω"], lado="esquerda")
    d.capacitor((xr2, ym), (xr2, yb), rot=["X_{C2} = 400 Ω"], lado="direita")
    d.tensao(((xr + xr2) / 2, 216), ((xr + xr2) / 2, 286), "**V**_C", ((xr + xr2) / 2, 251))
    d.fio((xl, yt), (xr, yt))
    d.fio((xl, yb), (xr2, yb))
    d.no(xs, yt), d.no(xr, ym), d.no(xr, yb), d.no(xs, yb)
    d.terra(xs, yb)
    return d


def fig_16_43() -> Esquema:
    """Problema 6 (p. 613): E = 120 V∠0°; ramo R1 = 3 Ω + X_L1 = 4 Ω (nó a); ramo X_C = 13 Ω + X_L2 = 7 Ω (nó b)."""
    d = Esquema(720, 372, "Figura 16.43")
    xs, x1, x2, yt, yb = 190, 390, 600, 60, 316
    ya = (yt + yb) / 2
    d.fonte_ca((xs, yt), (xs, yb), rot=["**E** = 120 V ∠ 0°"], lado="esquerda", mais="p1")
    d.resistor((x1, yt), (x1, ya), rot=["3 Ω"], lado="direita", oposto=["R_1"])
    d.indutor((x1, ya), (x1, yb), rot=["4 Ω"], lado="direita", dist=20, oposto=["X_{L1}"])
    d.capacitor((x2, yt), (x2, ya), rot=["13 Ω"], lado="direita", oposto=["X_C"])
    d.indutor((x2, ya), (x2, yb), rot=["7 Ω"], lado="direita", dist=20, oposto=["X_{L2}"])
    d.fio((xs, yt), (x2, yt))
    d.fio((xs, yb), (x2, yb))
    d.no(x1, yt), d.no(x1, yb), d.no(xs, yb)
    d.terra(xs, yb)
    d.corrente(x1 + 12, yt + 22, "baixo", "**I**_1", lado="direita", dist=8, comprimento=28)
    d.tensao((690, 98), (690, 170), "**V**_C", (690, 134))
    d.terminal(x1, ya, cor=AZUL)
    d.terminal(x2, ya, cor=AZUL)
    d.texto(x1 - 12, ya + 6, "a", "end", cor=AZUL, italico=True)
    d.texto(x2 + 12, ya + 6, "b", "start", cor=AZUL, italico=True)
    _tensao_tracejada(d, (x1 + 7, ya), (x2 - 7, ya), "**V**_{ab}", folga=24)
    return d


def fig_16_44() -> Esquema:
    """Problemas 7 e 16 (p. 613): E = 40 V∠0°; X_C = 60 Ω; R1 = 10 Ω; R2 = 20 Ω; X_L = 80 Ω."""
    d = Esquema(660, 392, "Figura 16.44")
    xs, xm, xr = 180, 390, 600
    y0, y1, yb = 60, 170, 336
    d.capacitor((xs, y0), (xr, y0), rot=["X_C"], dist=25, oposto=["60 Ω"])
    d.fio((xs, y0), (xs, y1))
    d.fonte_ca((xs, y1), (xs, yb), rot=["**E** = 40 V ∠ 0°"], lado="esquerda", mais="p1")
    d.resistor((xs, y1), (xm, y1), rot=["R_1"], oposto=["10 Ω"])
    d.resistor((xm, y1), (xr, y1), rot=["R_2"], oposto=["20 Ω"])
    d.indutor((xm, y1), (xm, yb), rot=["X_L = 80 Ω"], lado="direita", dist=20)
    d.tensao((xm - 34, 220), (xm - 34, 286), "**V**_1", (xm - 34, 253))
    d.fio((xr, y0), (xr, yb), (xs, yb))
    d.no(xs, y1), d.no(xm, y1), d.no(xr, y1), d.no(xm, yb), d.no(xs, yb)
    d.terra(xs, yb)
    d.corrente(xs + 12, yb - 30, "cima", "**I**_1", lado="direita", dist=8, comprimento=28)
    return d


def fig_16_45() -> Esquema:
    """Problema 8 (p. 613): E = 60 V∠0°; ramo X_L1 + R1; ramo R2; ramo R3 + X_C + X_L2."""
    d = Esquema(740, 392, "Figura 16.45")
    xs, x1, x2, x3, yt, yb = 180, 340, 490, 660, 60, 320
    ys = (yt + yb) / 2
    d.fonte_ca((xs, yt), (xs, yb), rot=["**E** = 60 V ∠ 0°"], lado="esquerda", mais="p1")
    d.indutor((x1, yt), (x1, 198), rot=["1 Ω"], lado="direita", dist=20, oposto=["X_{L1}"])
    d.resistor((x1, 198), (x1, yb), rot=["2 Ω"], lado="direita", oposto=["R_1"])
    d.resistor((x2, yt), (x2, yb), rot=["3 Ω"], lado="direita", oposto=["R_2"])
    d.resistor((x3, yt), (x3, 186), rot=["16 Ω"], lado="direita", oposto=["R_3"])
    d.capacitor((x3, 186), (x3, yb), rot=["7 Ω"], lado="direita", oposto=["X_C"])
    d.indutor((x2, yb), (x3, yb), rot=["X_{L2}"], dist=20, oposto=["15 Ω"])
    d.fio((xs, yt), (x3, yt))
    d.fio((xs, yb), (x2, yb))
    d.no(x1, yt), d.no(x2, yt), d.no(x1, yb), d.no(x2, yb), d.no(xs, yb)
    d.terra(xs, yb)
    d.corrente(216, yt + 20, "direita", "**I**_s", lado="abaixo", dist=8)
    d.seta_impedancia(206, ys - 46, "Z_T", rotulo_abaixo=True)
    d.seta_impedancia(206, ys + 40, "Y_T", rotulo_abaixo=True)
    d.corrente(x1 + 12, yt + 22, "baixo", "**I**_1", lado="direita", dist=8, comprimento=28)
    d.corrente(x2 + 12, yt + 22, "baixo", "**I**_2", lado="direita", dist=8, comprimento=28)
    d.corrente(x3 - 26, yb + 20, "esquerda", "**I**_3", lado="abaixo", dist=8)
    return d


def fig_16_46() -> Esquema:
    """Problema 9 (p. 613): e = √2(50) sen 2π1000t; R1 = 300 Ω; L1 = 0,1 H; C = 1 µF; L2 = 0,2 H; v_ab entre a e b."""
    d = Esquema(760, 372, "Figura 16.46")
    xs, xa, xc, xr, yt, yb = 240, 385, 525, 645, 70, 320
    ys = (yt + yb) / 2
    d.fonte_ca((xs, yt), (xs, yb), mais="p1")
    _texto_misto(d, xs - 32, ys + 6, [("e", True), (" = √2(50) sen 2π 1000", False), ("t", True)])
    d.resistor((xs, yt), (xa, yt), rot=["300 Ω"], oposto=["R_1"])
    d.indutor((xa, yt), (xc, yt), rot=["L_1 = 0,1 H"], dist=20)
    d.capacitor((xc, yt), (xc, yb), rot=["1 µF"], lado="direita", oposto=["C"])
    d.indutor((xr, yt), (xr, yb), rot=["L_2 = 0,2 H"], lado="direita", dist=20)
    d.fio((xs, yt), (xr, yt))
    d.fio((xs, yb), (xr, yb))
    d.no(xa, yt), d.no(xa, yb), d.no(xc, yt), d.no(xc, yb), d.no(xs, yb)
    d.terra(xs, yb)
    d.texto(xa, yt - 12, "a", cor=AZUL, italico=True)
    d.texto(xa, yb + 24, "b", cor=AZUL, italico=True)
    _tensao_tracejada(d, (xa, yt + 6), (xa, yb - 6), "v_{ab}", italico=True, folga=20)
    # correntes instantâneas (i minúsculo, itálico)
    d.corrente(xs + 26, yt + 18, "direita")
    d.texto(xs + 26, yt + 44, "i_s", cor=AZUL, italico=True)
    d.seta_impedancia(xs + 9, yt + 62, "Z_T", rotulo_abaixo=True)
    d.corrente(xc + 13, yt + 24, "baixo", comprimento=28)
    d.texto(xc + 22, yt + 30, "i_1", "start", cor=AZUL, italico=True)
    d.corrente(xr + 13, yt + 24, "baixo", comprimento=28)
    d.texto(xr + 22, yt + 30, "i_2", "start", cor=AZUL, italico=True)
    _sinais(d, xr - 34, ys - 32, ys + 32, cor=AZUL)
    d.texto(xr - 34, ys + 6, "v_1", cor=AZUL, italico=True)
    return d


def fig_16_47(simbolo_r2: str = "indutor") -> Esquema:
    """Problema 10 (p. 613–614): I = 20 mA∠0°; R1 = 1,2 kΩ; (R2 = 1,2 kΩ ∥ X_C = 1,8 kΩ); X_L1 ∥ X_L2 (2,4 kΩ).

    No livro o elemento rotulado “R2 / 1,2 kΩ” está desenhado com o símbolo de indutor; por fidelidade o símbolo
    é mantido (``simbolo_r2="indutor"``). Passe ``"resistor"`` se a coordenação decidir corrigir o desenho."""
    d = Esquema(780, 392, "Figura 16.47")
    xs, yt, yb = 180, 132, 336
    xa, xb, x1, x2 = 300, 440, 490, 600
    ys = (yt + yb) / 2
    d.fonte_corrente((xs, yt), (xs, yb), rot=["**I** = 20 mA ∠ 0°"], lado="esquerda", para="p1")
    d.tensao((xs + 32, ys - 34), (xs + 32, ys + 34), "**V**_s", (xs + 32, ys))
    d.resistor((xs, yt), (xa, yt), rot=["R_1"], oposto=["1,2 kΩ"])
    d.tensao((210, yt - 46), (270, yt - 46), "**V**_1")
    d.fio((xa, yt - 56), (xa, yt + 46))
    d.fio((xb, yt - 56), (xb, yt + 46))
    if simbolo_r2 == "resistor":
        d.resistor((xa, yt - 56), (xb, yt - 56), rot=["R_2"], oposto=["1,2 kΩ"])
    else:
        d.indutor((xa, yt - 56), (xb, yt - 56), rot=["R_2"], dist=20, oposto=["1,2 kΩ"])
    d.fio((xa, yt + 46), (xa + 50, yt + 46))
    d.capacitor((xa + 50, yt + 46), (xb, yt + 46), rot=["X_C"], dist=25, oposto=["1,8 kΩ"])
    d.corrente(xa + 30, yt + 32, "direita", "**I**_1", lado="acima", dist=15)
    d.fio((xb, yt), (x2, yt), (x2, yb), (xs, yb))
    d.indutor((x1, yt), (x1, yb), rot=["2,4 kΩ"], lado="direita", dist=18, oposto=["X_{L1}"])
    d.indutor((x2, yt), (x2, yb), rot=["X_{L2} = 2,4 kΩ"], lado="direita", dist=18)
    d.tensao((744, ys - 40), (744, ys + 40), "**V**_2", (744, ys))
    d.no(xa, yt), d.no(xb, yt), d.no(x1, yt), d.no(x1, yb), d.no(xs, yb)
    d.terra(xs, yb)
    return d


def fig_16_48() -> Esquema:
    """Problemas 11 e 17 (p. 614): E = 60 V∠0°; R3 = 10 Ω; diagonais R1 = 2 Ω + X_C2 = 2 Ω e X_L = 6 Ω + X_C1 = 9 Ω +
    R2 = 3 Ω, que se cruzam SEM conexão (salto)."""
    d = Esquema(720, 372, "Figura 16.48")
    xs, xl, xr, yt, yb = 180, 300, 640, 60, 316
    ys = (yt + yb) / 2
    TL, TR, BL, BR = (xl, yt), (xr, yt), (xl, yb), (xr, yb)
    d.fonte_ca((xs, yt), (xs, yb), rot=["**E** = 60 V ∠ 0°"], lado="esquerda", mais="p1")
    d.fio((xs, yt), TR)
    d.fio((xs, yb), BR)
    d.resistor(TR, BR, rot=["10 Ω"], lado="direita", oposto=["R_3"])
    # diagonal 1 (TL → BR): R1, salto sobre a outra diagonal, X_C2
    L1 = math.hypot(xr - xl, yb - yt)
    u1 = ((xr - xl) / L1, (yb - yt) / L1)
    n1_cd, n1_be = (u1[1], -u1[0]), (-u1[1], u1[0])  # normal para cima/direita e para baixo/esquerda
    cx, cy = (xl + xr) / 2, (yt + yb) / 2
    r = 8
    d.resistor(TL, _ponto(TL, BR, 0.42))
    h0, h1 = (cx - u1[0] * r, cy - u1[1] * r), (cx + u1[0] * r, cy + u1[1] * r)
    d.fio(_ponto(TL, BR, 0.42), h0)
    d.caminho(f"M{_num(h0[0])} {_num(h0[1])} A {r} {r} 0 0 1 {_num(h1[0])} {_num(h1[1])}")
    d.fio(h1, _ponto(TL, BR, 0.58))
    d.capacitor(_ponto(TL, BR, 0.58), BR)
    _rotulo_em(d, TL, BR, 0.21, n1_cd, 24, "2 Ω")
    _rotulo_em(d, TL, BR, 0.21, n1_be, 24, "R_1")
    _rotulo_em(d, TL, BR, 0.79, n1_cd, 30, "2 Ω")
    _rotulo_em(d, TL, BR, 0.79, n1_be, 32, "X_{C2}")
    # V1 sobre R1 (+ na extremidade superior esquerda, − na extremidade voltada para o cruzamento)
    for t, k, s in ((0.08, 40, "+"), (0.33, 30, "−")):
        x, y = _ponto(TL, BR, t)
        d.texto(x + n1_be[0] * k, y + n1_be[1] * k + 6, s, cor=AZUL, tam=18)
    _rotulo_em(d, TL, BR, 0.20, n1_be, 62, "**V**_1", cor=AZUL)
    # diagonal 2 (BL → TR): X_L, X_C1, cruzamento, R2
    L2 = math.hypot(xr - xl, yt - yb)
    u2 = ((xr - xl) / L2, (yt - yb) / L2)
    n2_ce, n2_bd = (u2[1], -u2[0]), (-u2[1], u2[0])  # normal para cima/esquerda e para baixo/direita
    d.indutor(BL, _ponto(BL, TR, 0.26))
    d.capacitor(_ponto(BL, TR, 0.26), _ponto(BL, TR, 0.44))
    d.fio(_ponto(BL, TR, 0.44), _ponto(BL, TR, 0.58))
    d.resistor(_ponto(BL, TR, 0.58), TR)
    _rotulo_em(d, BL, TR, 0.13, n2_ce, 30, "6 Ω")
    _rotulo_em(d, BL, TR, 0.17, n2_bd, 24, "X_L")
    _rotulo_em(d, BL, TR, 0.35, n2_ce, 30, "9 Ω")
    _rotulo_em(d, BL, TR, 0.35, n2_bd, 32, "X_{C1}")
    _rotulo_em(d, BL, TR, 0.79, n2_ce, 24, "3 Ω")
    _rotulo_em(d, BL, TR, 0.79, n2_bd, 26, "R_2")
    # I1 no ramo de R2, descendo para a esquerda
    px, py = _ponto(BL, TR, 0.6)
    ang = math.degrees(math.atan2(-u2[1], -u2[0]))
    d.corrente(px + n2_bd[0] * 14, py + n2_bd[1] * 14, ang)
    d.texto(px + n2_bd[0] * 34, py + n2_bd[1] * 34 + 6, "**I**_1", cor=AZUL)
    d.no(*TL), d.no(*TR), d.no(*BL), d.no(*BR), d.no(xs, yb)
    d.terra(xs, yb)
    d.corrente(216, yt + 20, "direita", "**I**_s", lado="abaixo", dist=8)
    d.seta_impedancia(200, yt + 66, "Z_T", rotulo_abaixo=True)
    return d


def fig_16_49() -> Esquema:
    """Problema 12 (p. 614): E = 100 V∠0°; R1 = R3 = R5 = 12 Ω (série); R2 = R4 = 20 Ω e X_C = 20 Ω (derivação)."""
    d = Esquema(700, 352, "Figura 16.49")
    xs, x1, x2, x3, yt, yb = 180, 320, 460, 600, 80, 296
    d.fonte_ca((xs, yt), (xs, yb), rot=["**E** = 100 V ∠ 0°"], lado="esquerda", mais="p1")
    d.resistor((xs, yt), (x1, yt), rot=["R_1"], oposto=["12 Ω"])
    d.resistor((x1, yt), (x2, yt), rot=["R_3"], oposto=["12 Ω"])
    d.resistor((x2, yt), (x3 - 40, yt), rot=["R_5"], oposto=["12 Ω"])
    d.fio((x3 - 40, yt), (x3, yt))
    d.corrente(x3 - 22, yt - 14, "direita", "**I**_5", lado="acima", dist=16, comprimento=28)
    d.resistor((x1, yt), (x1, yb), rot=["20 Ω"], lado="direita", oposto=["R_2"])
    d.resistor((x2, yt), (x2, yb), rot=["20 Ω"], lado="direita", oposto=["R_4"])
    d.capacitor((x3, yt), (x3, yb), rot=["20 Ω"], lado="direita", oposto=["X_C"])
    d.fio((xs, yb), (x3, yb))
    d.no(x1, yt), d.no(x2, yt), d.no(x1, yb), d.no(x2, yb), d.no(xs, yb)
    d.terra(xs, yb)
    return d


def fig_16_50() -> Esquema:
    """Problema 13 (p. 614): I = 20 mA∠0°; R1 = 40 kΩ; X_C = 10 Ω; R2 = 3 kΩ; R3 = 2,7 kΩ; R4 = 4,3 kΩ."""
    d = Esquema(700, 332, "Figura 16.50")
    xs, x1, x2, x3, yt, yb = 180, 320, 460, 600, 80, 276
    ys = (yt + yb) / 2
    d.fonte_corrente((xs, yt), (xs, yb), rot=["**I** = 20 mA ∠ 0°"], lado="esquerda", para="p1")
    d.fio((xs, yt), (x1, yt))
    d.capacitor((x1, yt), (x2, yt), rot=["X_C"], dist=25, oposto=["10 Ω"])
    d.resistor((x2, yt), (x3, yt), rot=["R_3"], oposto=["2,7 kΩ"])
    d.resistor((x1, yt), (x1, yb), rot=["40 kΩ"], lado="direita", oposto=["R_1"])
    d.resistor((x2, yt), (x2, yb), rot=["3 kΩ"], lado="direita", oposto=["R_2"])
    d.resistor((x3, yt), (x3, yb), rot=["4,3 kΩ"], lado="direita")
    d.texto(x3 - 16, ys + 5.5, "R_4", "end", cor=AZUL)  # em azul, como no livro
    d.fio((xs, yb), (x3, yb))
    d.no(x1, yt), d.no(x2, yt), d.no(x1, yb), d.no(x2, yb), d.no(xs, yb)
    d.terra(xs, yb)
    return d


def fig_16_51() -> Esquema:
    """Problemas 14 e 18 (p. 615): I = 0,5 A∠0°; X_L1 = X_L2 = 8 Ω (série); X_C1 = X_C2 = 2 Ω e R1 = 1 Ω (derivação)."""
    d = Esquema(680, 332, "Figura 16.51")
    xs, x1, x2, x3, yt, yb = 180, 330, 470, 600, 80, 276
    d.fonte_corrente((xs, yt), (xs, yb), rot=["**I** = 0,5 A ∠ 0°"], lado="esquerda", para="p1")
    d.indutor((xs, yt), (x1, yt), rot=["X_{L1}"], dist=20, oposto=["8 Ω"])
    d.indutor((x1, yt), (x2, yt), rot=["X_{L2}"], dist=20, oposto=["8 Ω"])
    d.fio((x2, yt), (x3, yt))
    d.capacitor((x1, yt), (x1, yb), rot=["2 Ω"], lado="direita", oposto=["X_{C1}"])
    d.capacitor((x2, yt), (x2, yb), rot=["2 Ω"], lado="direita", oposto=["X_{C2}"])
    d.resistor((x3, yt), (x3, yb), rot=["1 Ω"], lado="direita", oposto=["R_1"])
    d.corrente(x3 + 12, yt + 22, "baixo", "**I**_1", lado="direita", dist=8, comprimento=28)
    d.fio((xs, yb), (x3, yb))
    d.no(x1, yt), d.no(x2, yt), d.no(x1, yb), d.no(x2, yb), d.no(xs, yb)
    d.terra(xs, yb)
    return d


FIGURAS = {
    "16.38": fig_16_38, "16.39": fig_16_39, "16.40": fig_16_40, "16.41": fig_16_41, "16.42": fig_16_42,
    "16.43": fig_16_43, "16.44": fig_16_44, "16.45": fig_16_45, "16.46": fig_16_46, "16.47": fig_16_47,
    "16.48": fig_16_48, "16.49": fig_16_49, "16.50": fig_16_50, "16.51": fig_16_51,
}
