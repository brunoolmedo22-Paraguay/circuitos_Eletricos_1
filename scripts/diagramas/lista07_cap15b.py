"""Lista 07 — figuras do capítulo 15 (Seções 15.3, 15.4 e 15.7), redesenhadas a partir dos dados técnicos do livro.

Circuitos CA em série (Figuras 15.126–15.129, 15.133, 15.135 e 15.136) e circuitos para o cálculo da admitância
total (Figuras 15.142 e 15.143). Cada figura é descrita por coordenadas, componentes e rótulos.
"""

from esquemas import AZUL, TAM, TRACO, Esquema, rich

# ---------------------------------------------------------------------- auxiliares locais


def _texto(d: Esquema, x, y, partes, ancora="start", cor=TRACO, tam=TAM):
    """Texto com trechos em itálico ('i') ou com traço superior ('o', para o radical): partes = [(texto, estilo)]."""
    estilos = {"": "", "i": ' font-style="italic"', "o": ' text-decoration="overline"'}
    corpo = "".join(f"<tspan{estilos[e]}>{rich(s)}</tspan>" if e else rich(s) for s, e in partes)
    d._add(f'<text x="{x}" y="{y}" text-anchor="{ancora}" fill="{cor}" stroke="none" font-size="{tam}">'
           f"{corpo}</text>")


def _tensao(d: Esquema, xc, y, rotulo, italico=False, meia=28):
    """Polaridade horizontal “+ rótulo −” centrada em xc (linha de base do rótulo em y + 6)."""
    d.tensao((xc - meia, y), (xc + meia, y))
    d.texto(xc, y + 6, rotulo, cor=AZUL, italico=italico)


def _malha(d: Esquema, xe, xr, yt, yb, x_fim_topo=None):
    """Fonte CA vertical à esquerda (+ em cima), lado direito e fio inferior; terra no canto inferior esquerdo."""
    d.fonte_ca((xe, yt), (xe, yb), mais="p1")
    if x_fim_topo is not None:
        d.fio((x_fim_topo, yt), (xr, yt))
    d.fio((xr, yt), (xr, yb), (xe, yb))
    d.no(xe, yb)
    d.terra(xe, yb)


def _corrente_abaixo(d: Esquema, x, y, rotulo, italico=False):
    """Seta de corrente para baixo no lado direito da malha, com o rótulo à esquerda (como no livro)."""
    d.corrente(x, y, "baixo", comprimento=44)
    d.texto(x - 10, y + 6, rotulo, ancora="end", cor=AZUL, italico=italico)


# ---------------------------------------------------------------------- Seção 15.3 — configuração em série


def fig_15_126() -> Esquema:
    """Problemas 7 e 48 (p. 584): E = 100 V ∠ 0°; R = 8 Ω e X_L = 6 Ω em série; V_R, V_L, I e Z_T."""
    d = Esquema(640, 300, "Figura 15.126")
    xe, xr, yt, yb = 130, 570, 70, 250
    ym = (yt + yb) / 2
    _malha(d, xe, xr, yt, yb)
    d.texto(xe + 28, ym + 6, "**E** = 100 V ∠ 0°", ancora="start")
    d.resistor((xe, yt), (350, yt), rot=["R = 8 Ω"], lado="acima", dist=20)
    d.indutor((350, yt), (xr, yt), rot=["X_L = 6 Ω"], lado="acima", dist=20)
    _tensao(d, 240, yt + 30, "**V**_R")
    _tensao(d, 460, yt + 30, "**V**_L")
    _corrente_abaixo(d, xr - 22, ym, "**I**")
    d.seta_impedancia(xe + 14, yb - 40, "Z_T", rotulo_abaixo=True)
    return d


def fig_15_127() -> Esquema:
    """Problema 8 (p. 584): E = 120 V ∠ 20°, f = 60 Hz; R = 18 Ω e C = 91 µF em série; V_R, V_C, I e Z_T."""
    d = Esquema(640, 300, "Figura 15.127")
    xe, xr, yt, yb = 130, 570, 70, 250
    ym = (yt + yb) / 2
    _malha(d, xe, xr, yt, yb)
    d.texto(xe + 28, ym + 6, "**E** = 120 V ∠ 20°", ancora="start")
    _texto(d, xe + 60, yb - 34, [("f", "i"), (" = 60 Hz", "")])
    d.resistor((xe, yt), (350, yt), rot=["R = 18 Ω"], lado="acima", dist=20)
    d.capacitor((350, yt), (xr, yt), rot=["C = 91 µF"], lado="acima", dist=26)
    _tensao(d, 240, yt + 30, "**V**_R")
    _tensao(d, 460, yt + 30, "**V**_C")
    _corrente_abaixo(d, xr - 22, ym, "**I**")
    d.seta_impedancia(xe + 14, yb - 40, "Z_T", rotulo_abaixo=True)
    return d


def fig_15_128() -> Esquema:
    """Problema 9 (p. 584): e = 70,7 sen 377t; R = 4 Ω, X_L = 6 Ω, X_C = 10 Ω em série; v_R, v_L, v_C, i e Z_T."""
    d = Esquema(740, 300, "Figura 15.128")
    xe, xr, yt, yb = 200, 700, 70, 250
    ym = (yt + yb) / 2
    _malha(d, xe, xr, yt, yb, x_fim_topo=640)
    _texto(d, xe - 28, ym + 6, [("e", "i"), (" = 70,7 sen 377", ""), ("t", "i")], ancora="end")
    d.resistor((xe, yt), (360, yt), rot=["R = 4 Ω"], lado="acima", dist=20)
    d.indutor((360, yt), (500, yt), rot=["X_L = 6 Ω"], lado="acima", dist=20)
    d.capacitor((500, yt), (640, yt), rot=["X_C = 10 Ω"], lado="acima", dist=26)
    _tensao(d, 280, yt + 30, "v_R", italico=True)
    _tensao(d, 430, yt + 30, "v_L", italico=True)
    _tensao(d, 570, yt + 30, "v_C", italico=True)
    _corrente_abaixo(d, xr - 22, ym + 10, "i", italico=True)
    d.seta_impedancia(xe + 14, yb - 40, "Z_T", rotulo_abaixo=True)
    return d


def fig_15_129() -> Esquema:
    """Problema 10 (p. 584): e = 6 sen(20.000t + 60°); R = 1,2 kΩ, L = 0,1 H, C = 8.200 pF; v_R, v_L, v_C, i, Z_T."""
    d = Esquema(770, 300, "Figura 15.129")
    xe, xr, yt, yb = 232, 730, 70, 250
    ym = (yt + yb) / 2
    _malha(d, xe, xr, yt, yb, x_fim_topo=672)
    _texto(d, xe - 28, ym + 6, [("e", "i"), (" = 6 sen(20.000", ""), ("t", "i"), (" + 60°)", "")], ancora="end")
    d.resistor((xe, yt), (392, yt), rot=["R = 1,2 kΩ"], lado="acima", dist=20)
    d.indutor((392, yt), (532, yt), rot=["L = 0,1 H"], lado="acima", dist=20)
    d.capacitor((532, yt), (672, yt), rot=["C = 8.200 pF"], lado="acima", dist=26)
    _tensao(d, 312, yt + 30, "v_R", italico=True)
    _tensao(d, 462, yt + 30, "v_L", italico=True)
    _tensao(d, 602, yt + 30, "v_C", italico=True)
    _corrente_abaixo(d, xr - 22, ym + 10, "i", italico=True)
    d.seta_impedancia(xe + 14, yb - 40, "Z_T", rotulo_abaixo=True)
    return d


# ---------------------------------------------------------------------- Seção 15.4 — regra dos divisores de tensão


def fig_15_133() -> Esquema:
    """Problema 14 (p. 585): (a) E = 120 V ∠ 60°, 2 kΩ (V1) e 8 kΩ indutivo (V2);
    (b) E = 60 V ∠ 5°, 6,8 Ω, 40 Ω indutivo (V1) e 22 Ω (V2)."""
    d = Esquema(700, 600, "Figura 15.133")
    xe = 190
    # (a)
    yt, yb = 60, 220
    _malha(d, xe, 580, yt, yb)
    d.texto(xe - 28, (yt + yb) / 2 + 6, "**E** = 120 V ∠ 60°", ancora="end")
    d.resistor((xe, yt), (360, yt), rot=["2 kΩ"], lado="acima", dist=20)
    d.indutor((360, yt), (580, yt), rot=["8 kΩ"], lado="acima", dist=20)
    _tensao(d, 275, yt + 30, "**V**_1")
    _tensao(d, 470, yt + 30, "**V**_2")
    d.texto(385, yb + 60, "(a)")
    # (b)
    yt, yb = 360, 520
    _malha(d, xe, 660, yt, yb, x_fim_topo=610)
    d.texto(xe - 28, (yt + yb) / 2 + 6, "**E** = 60 V ∠ 5°", ancora="end")
    d.resistor((xe, yt), (330, yt), rot=["6,8 Ω"], lado="acima", dist=20)
    d.indutor((330, yt), (470, yt), rot=["40 Ω"], lado="acima", dist=20)
    d.resistor((470, yt), (610, yt), rot=["22 Ω"], lado="acima", dist=20)
    _tensao(d, 400, yt + 30, "**V**_1")
    _tensao(d, 540, yt + 30, "**V**_2")
    d.texto(425, yb + 60, "(b)")
    return d


def fig_15_135() -> Esquema:
    """Problemas 16 e 47 (p. 586): e = √2(20) sen(1000t + 40°); 30 Ω (v_R), L = 20 mH, C = 39 µF (v_C); i."""
    d = Esquema(764, 300, "Figura 15.135")
    xe, xr, yt, yb = 248, 728, 80, 250
    ym = (yt + yb) / 2
    _malha(d, xe, xr, yt, yb, x_fim_topo=668)
    _texto(d, xe - 28, ym + 6, [("e", "i"), (" = √", ""), ("2", "o"), ("(20) sen(1000", ""), ("t", "i"),
                                (" + 40°)", "")], ancora="end")
    d.resistor((xe, yt), (388, yt), rot=["30 Ω"], lado="abaixo", dist=16)
    d.indutor((388, yt), (528, yt), rot=["L = 20 mH"], lado="abaixo", dist=16)
    d.capacitor((528, yt), (668, yt), rot=["C = 39 µF"], lado="abaixo", dist=24)
    _tensao(d, 318, yt - 36, "v_R", italico=True)
    _tensao(d, 598, yt - 36, "v_C", italico=True)
    _corrente_abaixo(d, xr - 22, ym + 10, "i", italico=True)
    return d


def fig_15_136() -> Esquema:
    """Problema 18 (p. 586): E = 120 V ∠ 0°; I = 3 A ∠ θ; 2 Ω em série com a caixa “?”."""
    d = Esquema(700, 300, "Figura 15.136")
    xe, xr, yt, yb = 200, 660, 90, 250
    ym = (yt + yb) / 2
    _malha(d, xe, xr, yt, yb)
    d.texto(xe - 28, ym + 6, "**E** = 120 V ∠ 0°", ancora="end")
    d.corrente(xe + 42, yt - 16, "direita", "**I** = 3 A ∠ θ", lado="acima", dist=12, comprimento=40)
    d.resistor((xe, yt), (420, yt), rot=["2 Ω"], lado="abaixo", dist=16)
    d.fio((420, yt), (440, yt))
    d.caixa(440, yt - 40, 160, 80, ["**?**"], tam=26)
    d.fio((600, yt), (xr, yt))
    return d


# ---------------------------------------------------------------------- Seção 15.7 — admitância e susceptância


def _terminais(d: Esquema, x0, yt, yb):
    """Par de terminais abertos à esquerda e seta Y_T entre eles (rótulo abaixo da seta)."""
    d.terminal(x0, yt)
    d.terminal(x0, yb)
    d.seta_impedancia(x0 - 14, yt + 46, "Y_T", comprimento=40, rotulo_abaixo=True)


def _paralelo(d: Esquema, x0, yt, yb, ramos, legenda, passo=110):
    """Ramos verticais em paralelo entre os fios superior e inferior que partem dos terminais em x0.
    ``ramos`` = [(tipo, rótulo)], tipo em {'R', 'L', 'C'}; o primeiro ramo fica em x0 + passo."""
    _terminais(d, x0, yt, yb)
    xs = [x0 + passo * (i + 1) for i in range(len(ramos))]
    d.fio((x0 + 4.5, yt), (xs[-1], yt))
    d.fio((x0 + 4.5, yb), (xs[-1], yb))
    for x, (tipo, rot) in zip(xs, ramos):
        if tipo == "R":
            d.resistor((x, yt), (x, yb), rot=[rot], lado="direita", dist=16)
        elif tipo == "L":
            d.indutor((x, yt), (x, yb), rot=[rot], lado="direita", dist=18)
        else:
            d.capacitor((x, yt), (x, yb), rot=[rot], lado="direita", dist=22)
    for x in xs[:-1]:
        d.no(x, yt)
        d.no(x, yb)
    d.texto((x0 + xs[-1]) / 2, yb + 36, legenda)


def fig_15_142() -> Esquema:
    """Problema 24 (p. 588): (a) 10 Ω ∥ 60 Ω (indutor); (b) 22 Ω ∥ 6 Ω (capacitor) ∥ 2,2 Ω;
    (c) 3 kΩ ∥ 6 kΩ (indutor) ∥ 9 kΩ (capacitor); Y_T nos terminais."""
    d = Esquema(780, 490, "Figura 15.142")
    _paralelo(d, 50, 40, 190, [("R", "10 Ω"), ("L", "60 Ω")], "(a)")
    _paralelo(d, 370, 40, 190, [("R", "22 Ω"), ("C", "6 Ω"), ("R", "2,2 Ω")], "(b)")
    _paralelo(d, 230, 280, 430, [("R", "3 kΩ"), ("L", "6 kΩ"), ("C", "9 kΩ")], "(c)")
    return d


def fig_15_143() -> Esquema:
    """Problema 25 (p. 588): (a) R = 4,7 Ω + X_L = 8 Ω; (b) 33 Ω + 70 Ω (capacitor) + 20 Ω;
    (c) 0,2 kΩ + 0,5 kΩ (indutor) + 0,6 kΩ (capacitor); todos em série, Y_T nos terminais."""
    d = Esquema(700, 520, "Figura 15.143")
    # (a)
    x0, yt, yb = 50, 70, 210
    _terminais(d, x0, yt, yb)
    xc = x0 + 160
    d.resistor((x0 + 4.5, yt), (xc, yt), rot=["R = 4,7 Ω"], lado="acima", dist=20)
    d.indutor((xc, yt), (xc, yb), rot=["X_L = 8 Ω"], lado="direita", dist=18)
    d.fio((xc, yb), (x0 + 4.5, yb))
    d.texto((x0 + xc) / 2, yb + 36, "(a)")
    # (b)
    x0 = 350
    _terminais(d, x0, yt, yb)
    xc = x0 + 250
    d.resistor((x0 + 4.5, yt), (x0 + 125, yt), rot=["33 Ω"], lado="acima", dist=20)
    d.capacitor((x0 + 125, yt), (xc, yt), rot=["70 Ω"], lado="acima", dist=26)
    d.resistor((xc, yt), (xc, yb), rot=["20 Ω"], lado="direita", dist=16)
    d.fio((xc, yb), (x0 + 4.5, yb))
    d.texto((x0 + xc) / 2, yb + 36, "(b)")
    # (c)
    x0, yt, yb = 190, 320, 460
    _terminais(d, x0, yt, yb)
    xc = x0 + 270
    d.resistor((x0 + 4.5, yt), (x0 + 135, yt), rot=["0,2 kΩ"], lado="acima", dist=20)
    d.indutor((x0 + 135, yt), (xc, yt), rot=["0,5 kΩ"], lado="acima", dist=20)
    d.capacitor((xc, yt), (xc, yb), rot=["0,6 kΩ"], lado="direita", dist=22)
    d.fio((xc, yb), (x0 + 4.5, yb))
    d.texto((x0 + xc) / 2, yb + 36, "(c)")
    return d


FIGURAS = {
    "15.126": fig_15_126,
    "15.127": fig_15_127,
    "15.128": fig_15_128,
    "15.129": fig_15_129,
    "15.133": fig_15_133,
    "15.135": fig_15_135,
    "15.136": fig_15_136,
    "15.142": fig_15_142,
    "15.143": fig_15_143,
}
