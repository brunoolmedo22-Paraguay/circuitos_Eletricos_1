"""Lista 07 — figuras do capítulo 15 (Seções 15.2 e 15.3), redesenhadas a partir dos dados técnicos do livro."""

from esquemas import Esquema


def fig_15_120() -> Esquema:
    """Problema 1 (p. 583): seis componentes isolados entre dois terminais, (a)–(f), com valores e ω ou f."""
    d = Esquema(720, 320, "Figura 15.120")
    itens = [
        ("resistor", None, "R = 6,8 Ω", "(a)"),
        ("indutor", "L = 1,2 H", "ω = 377 rad/s", "(b)"),
        ("indutor", "L = 4,7 mH", "f = 50 Hz", "(c)"),
        ("capacitor", "C = 10 µF", "ω = 100 rad/s", "(d)"),
        ("capacitor", "C = 0,47 µF", "f = 10 kHz", "(e)"),
        ("resistor", "R = 220 Ω", "ω = 157 rad/s", "(f)"),
    ]
    for k, (tipo, acima, abaixo, sub) in enumerate(itens):
        cx, y = 125 + 235 * (k % 3), 72 + 160 * (k // 3)
        x0, x1 = cx - 95, cx + 95
        getattr(d, tipo)((x0, y), (x1, y))
        d.terminal(x0, y), d.terminal(x1, y)
        if acima:
            d.texto(cx, y - 26, acima)
        d.texto(cx, y + 36, abaixo)
        d.texto(cx, y + 64, sub)
    return d


def _elemento_vertical(d: Esquema, x0, xc, ya, yb, tipo, esquerda, direita, v, extra=None):
    """Elemento vertical entre os fios que saem de dois terminais à esquerda; i entrando pelo terminal de cima.

    ``esquerda``/``direita``: rótulos junto ao elemento; ``v``: expressão da tensão, com + em cima e − embaixo.
    Devolve o x central do conjunto (para a legenda da subfigura)."""
    ym = (ya + yb) / 2
    d.fio((x0, ya), (xc, ya))
    d.fio((xc, yb), (x0, yb))
    getattr(d, tipo)((xc, ya), (xc, yb))
    d.terminal(x0, ya), d.terminal(x0, yb)
    d.corrente(x0 + 48, ya - 16, "direita", "i", lado="acima", dist=8)
    d.texto(xc - (24 if tipo == "capacitor" else 16), ym + 6, esquerda, ancora="end")
    xt = xc + (24 if tipo == "capacitor" else 18)
    if direita:
        w = 26 if direita == "3 Ω" else 39
        d.texto(xt, ym + 6, direita, ancora="start")
        xs = xt + w / 2
        xt += w + 16
    else:
        xs = xt + 15
    d.tensao((xs, ym - 34), (xs, ym + 34))
    d.texto(xt, ym + 6, v, ancora="start")
    if extra:
        d.texto(xt + 105 + 30, ym + 6, extra, ancora="start")


def fig_15_121() -> Esquema:
    """Problema 2 (p. 583): (a) R = 3 Ω, v = 15 sen(ωt + 10°); (b) X_L, 2 mH, v = 6 sen(500t + 10°);
    (c) C = 2 µF, v = 120 sen ωt, f = 5 kHz; corrente i entrando pelo terminal superior."""
    d = Esquema(760, 524, "Figura 15.121")
    _elemento_vertical(d, 40, 150, 64, 204, "resistor", "R", "3 Ω", "v = 15 sen(ωt + 10°)")
    d.texto(190, 248, "(a)")
    _elemento_vertical(d, 400, 510, 64, 204, "indutor", "X_L", "2 mH", "v = 6 sen(500t + 10°)")
    d.texto(560, 248, "(b)")
    _elemento_vertical(d, 215, 325, 320, 460, "capacitor", "C = 2 µF", None, "v = 120 sen ωt", "f = 5 kHz")
    d.texto(380, 504, "(c)")
    return d


def fig_15_124() -> Esquema:
    """Problema 5 (p. 583): três circuitos série vistos dos terminais (Z_T).
    (a) R = 3 Ω, X_L = 4 Ω, X_C = 5 Ω; (b) R = 1 kΩ, X_L1 = 2 kΩ, X_L2 = 6 kΩ, X_C = 4 kΩ;
    (c) R = 470 Ω, L1 = 47 mH, C = 0,1 µF, L2 = 200 mH, f = 1 kHz."""
    d = Esquema(720, 560, "Figura 15.124")
    # (a)
    x0, xr, yt, yb = 50, 220, 64, 204
    d.resistor((x0, yt), (xr, yt), rot=["R = 3 Ω"], lado="acima", dist=20)
    d.indutor((xr, yt), (xr, yb), rot=["X_L"], lado="esquerda", oposto=["4 Ω"])
    d.capacitor((x0, yb), (xr, yb), rot=["X_C = 5 Ω"], lado="abaixo", dist=24)
    d.terminal(x0, yt), d.terminal(x0, yb)
    d.seta_impedancia(x0 - 4, yt + 36, "Z_T", rotulo_abaixo=True)
    d.texto(140, 268, "(a)")
    # (b)
    x0, xm, xr = 340, 480, 610
    d.resistor((x0, yt), (xm, yt), rot=["R = 1 kΩ"], lado="acima", dist=22)
    d.indutor((xm, yt), (xr, yt), rot=["X_{L1} = 2 kΩ"], lado="acima", dist=22)
    d.indutor((xr, yt), (xr, yb), rot=["X_{L2}"], lado="esquerda", oposto=["6 kΩ"])
    d.capacitor((x0, yb), (xr, yb), rot=["X_C = 4 kΩ"], lado="abaixo", dist=24)
    d.terminal(x0, yt), d.terminal(x0, yb)
    d.seta_impedancia(x0 - 4, yt + 36, "Z_T", rotulo_abaixo=True)
    d.texto(490, 268, "(b)")
    # (c)
    x0, xm, xr, yt, yb = 170, 310, 440, 340, 480
    d.resistor((x0, yt), (xm, yt), rot=["R = 470 Ω"], lado="acima", dist=22)
    d.indutor((xm, yt), (xr, yt), rot=["L_1 = 47 mH"], lado="acima", dist=22)
    d.capacitor((xr, yt), (xr, yb), rot=["C = 0,1 µF"], lado="direita", dist=24)
    d.indutor((x0, yb), (xr, yb), rot=["L_2 = 200 mH"], lado="abaixo", dist=16)
    d.terminal(x0, yt), d.terminal(x0, yb)
    d.seta_impedancia(x0 - 4, yt + 36, "Z_T", rotulo_abaixo=True)
    d.texto(x0 - 8, yt + 92, "f = 1 kHz", ancora="start")
    d.texto(340, 544, "(c)")
    return d


def fig_15_125() -> Esquema:
    """Problemas 6 e 26 (p. 584): caixas “?” alimentadas por E (+ no terminal de cima) com I entrando por cima.
    (a) I = 60 A∠70°, E = 120 V∠0°; (b) I = 20 mA∠40°, E = 80 V∠320°; (c) I = 0,2 A∠−60°, E = 8 kV∠0°."""
    d = Esquema(760, 320, "Figura 15.125")
    yc0, yc1, ya, yb = 40, 260, 80, 220
    dados = [
        (150, "**I** = 60 A ∠ 70°", "**E** = 120 V ∠ 0°", "(a)"),
        (400, "**I** = 20 mA ∠ 40°", "**E** = 80 V ∠ 320°", "(b)"),
        (650, "**I** = 0,2 A ∠ −60°", "**E** = 8 kV ∠ 0°", "(c)"),
    ]
    for bx, i_txt, e_txt, sub in dados:
        xt = bx - 80
        d.fio((xt, ya), (bx, ya))
        d.fio((xt, yb), (bx, yb))
        d.caixa(bx, yc0, 90, yc1 - yc0, ["**?**"], tam=28)
        d.terminal(xt, ya), d.terminal(xt, yb)
        d.texto(bx - 8, yc0 + 5, i_txt, ancora="end")
        d.corrente(xt + 22, ya - 18, "direita", comprimento=40)
        d.texto(bx - 14, (ya + yb) / 2 + 6, e_txt, ancora="end")
        d.tensao((xt, ya + 20), (xt, yb - 20))
        d.texto(bx - 20, 296, sub)
    return d


FIGURAS = {"15.120": fig_15_120, "15.121": fig_15_121, "15.124": fig_15_124, "15.125": fig_15_125}
