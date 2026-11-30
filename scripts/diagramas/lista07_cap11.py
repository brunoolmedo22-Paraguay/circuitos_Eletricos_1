"""Lista 07 — figuras do capítulo 11 (Seção 11.12), redesenhadas a partir dos dados técnicos do livro."""

from esquemas import Esquema


def fig_11_108() -> Esquema:
    """Problema 43 (p. 427): E = 20 V; L1 = 1 H; R1 = 4 Ω em derivação; R2 = 6 Ω; L2 = 2 H; R3 = 4 Ω em derivação."""
    d = Esquema(690, 300, "Figura 11.108")
    xe, xn, xr, yt, yb = 110, 340, 600, 70, 240
    d.fonte_cc((xe, yt), (xe, yb), rot=["20 V"], lado="direita", mais="p1")
    d.texto(xe - 44, (yt + yb) / 2 + 6, "E", italico=True)
    d.indutor((xe, yt), (xn, yt), rot=["L_1"], oposto=["1 H"], nucleo=True)
    d.resistor((xn, yt), (470, yt), rot=["R_2"], oposto=["6 Ω"])
    d.indutor((470, yt), (xr, yt), rot=["L_2"], oposto=["2 H"], nucleo=True)
    d.resistor((xn, yt), (xn, yb), rot=["4 Ω"], lado="direita", oposto=["R_1"])
    d.resistor((xr, yt), (xr, yb), rot=["4 Ω"], lado="direita", oposto=["R_3"])
    d.fio((xe, yb), (xr, yb))
    d.no(xn, yt), d.no(xn, yb), d.no(xe, yb)
    d.terra(xe, yb)
    d.corrente(152, yt - 22, "direita", "I_1", lado="acima", dist=10)
    d.corrente(xr + 24, yt + 34, "baixo", "I_2", lado="direita", dist=10)
    return d


def fig_11_109() -> Esquema:
    """Problema 44 (p. 427): E = 60 V; 2 Ω e 2 H em série; 2 µF (V1); 8 Ω; 2 µF (V2)."""
    d = Esquema(690, 300, "Figura 11.109")
    xe, xn, xr, yt, yb = 110, 420, 620, 70, 240
    d.fonte_cc((xe, yt), (xe, yb), rot=["60 V"], lado="direita", mais="p1")
    d.texto(xe - 44, (yt + yb) / 2 + 6, "E", italico=True)
    d.resistor((xe, yt), (240, yt), rot=["2 Ω"])
    d.indutor((240, yt), (xn, yt), rot=["2 H"])
    d.resistor((xn, yt), (xr, yt), rot=["8 Ω"])
    d.capacitor((xn, yt), (xn, yb), rot=["2 µF"], lado="direita")
    d.capacitor((xr, yt), (xr, yb), rot=["2 µF"], lado="direita")
    d.fio((xe, yb), (xr, yb))
    d.no(xn, yt), d.no(xn, yb), d.no(xe, yb)
    d.terra(xe, yb)
    d.corrente(268, yt + 22, "direita", "I_1", lado="abaixo", dist=8)
    d.corrente(xr - 34, yt - 22, "direita", "I_2", lado="acima", dist=10)
    d.tensao((xn - 36, 128), (xn - 36, 192), "V_1", (xn - 36, 160))
    d.tensao((xr - 36, 128), (xr - 36, 192), "V_2", (xr - 36, 160))
    return d


def fig_11_111() -> Esquema:
    """Problema 46 (p. 427): E = 50 V; 20 Ω; ramo 5 Ω + 6 µF (V1); 3 Ω; ramo 100 µF + 4 H (I2); 6 Ω (V2); 0,5 H (I1)."""
    d = Esquema(720, 340, "Figura 11.111")
    xe, x1, x2, xr, yt, yb = 120, 320, 520, 660, 60, 270
    d.fonte_cc((xe, yt), (xe, 160), rot=["50 V"], lado="esquerda", dist=34, mais="p1", sinais=False)
    d.texto(xe - 15, 96, "+", tam=18)
    d.texto(xe - 15, 138, "−", tam=18)
    d.fio((xe, 160), (xe, yb))
    d.resistor((xe, yt), (x1, yt), rot=["20 Ω"], lado="abaixo")
    d.resistor((x1, yt), (x2, yt), rot=["3 Ω"], lado="abaixo")
    d.fio((x2, yt), (xr, yt))
    d.resistor((x1, yt), (x1, 160), rot=["5 Ω"], lado="direita")
    d.capacitor((x1, 160), (x1, yb), rot=["6 µF"], lado="direita")
    d.tensao((x1 - 36, 192), (x1 - 36, 252), "V_1", (x1 - 36, 222))
    d.capacitor((x2, yt), (x2, 150), rot=["100 µF"], lado="direita")
    d.indutor((x2, 150), (x2, yb), rot=["4 H"], lado="direita", dist=30, nucleo=True)
    d.corrente(x2 - 30, 210, "baixo", "I_2", lado="esquerda", dist=10)
    d.resistor((xr, yt), (xr, yb), rot=["6 Ω"], lado="esquerda")
    d.tensao((xr + 34, 128), (xr + 34, 202), "V_2", (xr + 34, 165))
    d.indutor((xe, yb), (x1, yb), oposto=["0,5 H"], lado="acima", nucleo=True)
    d.corrente(222, yb - 34, "esquerda", "I_1", lado="acima", dist=8)
    d.fio((x1, yb), (xr, yb))
    d.no(x1, yt), d.no(x2, yt), d.no(x1, yb), d.no(x2, yb), d.no(xe, yb)
    d.terra(xe, yb)
    return d


FIGURAS = {"11.108": fig_11_108, "11.109": fig_11_109, "11.111": fig_11_111}
