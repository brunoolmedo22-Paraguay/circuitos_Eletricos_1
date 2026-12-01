"""Lista 07 — figuras do capítulo 17 (Seções 17.3 a 17.7), redesenhadas a partir dos dados técnicos do livro."""

import math

from esquemas import AZUL, CAIXA, TRACO, Esquema


# ---------------------------------------------------------------------- auxiliares locais
def _fundo(d: Esquema, x, y, w, h) -> None:
    """Região de fundo claro (sem contorno) atrás dos componentes — o bloco a converter, como no livro."""
    d._add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{CAIXA}" stroke="none"/>')


def _ponto(p1, p2, t, n=0.0):
    """Ponto na fração ``t`` do segmento p1→p2, deslocado ``n`` px na normal à esquerda do sentido p1→p2
    (na tela: para cima quando p1→p2 aponta para a direita)."""
    dx, dy = p2[0] - p1[0], p2[1] - p1[1]
    L = math.hypot(dx, dy)
    ux, uy = dx / L, dy / L
    return p1[0] + dx * t + uy * n, p1[1] + dy * t - ux * n


def _rotulo_diag(d: Esquema, p1, p2, t, n, s, cor=TRACO, italico=False) -> None:
    """Rótulo junto a um componente diagonal: âncora escolhida pelo lado em que o texto fica."""
    x, y = _ponto(p1, p2, t, n)
    cx, _ = _ponto(p1, p2, t, 0)
    anc = "start" if x > cx + 4 else ("end" if x < cx - 4 else "middle")
    d.texto(x, y + 5.5, s, anc, cor=cor, italico=italico)


def _sinais_diag(d: Esquema, centro, mais_para, n_externa, ao_longo=33, afast=12) -> None:
    """'+' e '−' de uma fonte diagonal: '+' do lado do ponto ``mais_para``; ambos deslocados para fora."""
    dx, dy = mais_para[0] - centro[0], mais_para[1] - centro[1]
    L = math.hypot(dx, dy)
    ux, uy = dx / L, dy / L
    nx, ny = n_externa
    px, py = centro[0] + ux * ao_longo + nx * afast, centro[1] + uy * ao_longo + ny * afast
    qx, qy = centro[0] - ux * ao_longo + nx * afast, centro[1] - uy * ao_longo + ny * afast
    d.texto(px, py + 6, "+", tam=18)
    d.texto(qx, qy + 6, "−", tam=18)


# ---------------------------------------------------------------------- figuras
def fig_17_58() -> Esquema:
    """Problema 2 (p. 641): E = 60 V∠30°; 2 Ω ∥ X_L 5 Ω no ramo superior; X_C 5 Ω no inferior; terminais à direita."""
    d = Esquema(640, 330, "Figura 17.58")
    xe, x1, x2, xt, yt, yb = 210, 300, 460, 570, 110, 270
    _fundo(d, xe - 28, 34, x2 + 52 - (xe - 28), 270)
    d.fonte_ca((xe, yt), (xe, yb), rot=["**E** = 60 V ∠ 30°"], lado="esquerda", dist=38, mais="p1")
    d.fio((xe, yt), (x1, yt))
    d.fio((x1, yt - 38), (x1, yt + 38))
    d.fio((x2, yt - 38), (x2, yt + 38))
    d.resistor((x1, yt - 38), (x2, yt - 38), rot=["2 Ω"], lado="abaixo")
    d.indutor((x1, yt + 38), (x2, yt + 38), rot=["5 Ω"], lado="abaixo")
    d.fio((x2, yt), (xt, yt))
    d.fio((xe, yb), (x1, yb))
    d.capacitor((x1, yb), (x2, yb))
    d.texto((x1 + x2) / 2 + 12, yb - 14, "5 Ω", "start")
    d.fio((x2, yb), (xt, yb))
    d.no(x1, yt), d.no(x2, yt)
    d.terminal(xt, yt), d.terminal(xt, yb)
    return d


def fig_17_59() -> Esquema:
    """Problema 3 (p. 641): I = 2 A∠120° em paralelo com 10 Ω e X_L 6 Ω; terminais à direita."""
    d = Esquema(620, 300, "Figura 17.59")
    xr, xl, xi, xt, yt, yb = 130, 250, 370, 570, 70, 240
    _fundo(d, 58, 40, 450, 230)
    d.fio((xr, yt), (xt, yt))
    d.fio((xr, yb), (xt, yb))
    d.resistor((xr, yt), (xr, yb), rot=["10 Ω"], lado="esquerda")
    d.indutor((xl, yt), (xl, yb), rot=["6 Ω"], lado="esquerda")
    d.fonte_corrente((xi, yb), (xi, yt), rot=["2 A ∠ 120°"], lado="direita", para="p2")
    d.texto(xi - 30, (yt + yb) / 2 + 5.5, "**I**", "end")
    d.no(xl, yt), d.no(xi, yt), d.no(xl, yb), d.no(xi, yb)
    d.terminal(xt, yt), d.terminal(xt, yb)
    return d


def fig_17_66() -> Esquema:
    """Problema 10 (p. 642): rede triangular. Lado esquerdo: R1 = 5 Ω e E1 = 20 V∠0°; lado direito: 4 Ω e
    E2 = 40 V∠60°; vértice superior ao nó central por X_L 5 Ω; nó central aos vértices inferiores por X_C 6 Ω
    (esquerdo) e 4 Ω (direito); base: 6 Ω e X_L 8 Ω em série; terra no vértice inferior esquerdo."""
    d = Esquema(770, 530, "Figura 17.66")
    T, BL, BR, C = (390, 64), (130, 464), (650, 464), (390, 326)
    PL = _ponto(T, BL, 0.5)
    PR = _ponto(T, BR, 0.5)
    # lado esquerdo: R1 (5 Ω) junto ao vértice superior, E1 junto ao vértice inferior (+ para cima)
    d.resistor(T, PL)
    _rotulo_diag(d, T, PL, 0.5, -22, "5 Ω")
    _rotulo_diag(d, T, PL, 0.5, 22, "R_1", cor=AZUL, italico=True)
    e1 = d.fonte_ca(PL, BL, sinais=False)
    _sinais_diag(d, e1, T, (-0.84, -0.54))
    d.texto(e1[0] - 32, e1[1] + 5.5, "**E**_1 = 20 V ∠ 0°", "end")
    # lado direito: 4 Ω junto ao vértice superior, E2 junto ao vértice inferior (+ para cima)
    d.resistor(T, PR)
    _rotulo_diag(d, T, PR, 0.5, 22, "4 Ω")
    e2 = d.fonte_ca(PR, BR, sinais=False)
    _sinais_diag(d, e2, T, (0.84, -0.54))
    d.texto(e2[0] + 32, e2[1] + 5.5, "**E**_2 = 40 V ∠ 60°", "start")
    # ramo central e diagonais internas
    d.indutor(T, C, rot=["5 Ω"], lado="direita", dist=20)
    d.capacitor(C, BL)
    _rotulo_diag(d, C, BL, 0.5, 30, "6 Ω")
    d.resistor(C, BR)
    _rotulo_diag(d, C, BR, 0.5, -26, "4 Ω")
    # base
    d.resistor(BL, (390, BL[1]), rot=["6 Ω"], lado="abaixo")
    d.indutor((390, BL[1]), BR, rot=["8 Ω"], lado="abaixo")
    for p in (T, BL, BR, C):
        d.no(*p)
    d.terra(*BL)
    return d


def fig_17_67() -> Esquema:
    """Problema 11 (p. 642): malha 3 × 3 nós com E1 = 25 V∠0°, E2 = 75 V∠20°, R1 = 80 Ω e demais elementos."""
    d = Esquema(730, 470, "Figura 17.67")
    x1, x2, x3 = 210, 380, 550
    y1, y2, y3 = 70, 230, 400
    # linha superior
    d.indutor((x1, y1), (x2, y1), rot=["20 Ω"], lado="abaixo")
    d.resistor((x2, y1), (x3, y1), rot=["80 Ω"], lado="abaixo")
    d.texto((x2 + x3) / 2, y1 - 18, "R_1", cor=AZUL, italico=True)
    # coluna esquerda
    d.resistor((x1, y1), (x1, y2), rot=["10 Ω"], lado="direita")
    d.fonte_ca((x1, y2), (x1, y3), rot=["**E**_1 = 25 V ∠ 0°"], lado="esquerda", dist=32, mais="p1")
    # coluna central
    d.capacitor((x2, y1), (x2, y2), rot=["20 Ω"], lado="direita")
    d.resistor((x2, y2), (x2, y3), rot=["10 Ω"], lado="direita")
    # coluna direita
    d.fonte_ca((x3, y1), (x3, y2), rot=["**E**_2 = 75 V ∠ 20°"], lado="direita", dist=32, mais="p1",
               lado_sinais="direita")
    d.capacitor((x3, y2), (x3, y3), rot=["20 Ω"], lado="direita")
    # linha do meio
    d.resistor((x1, y2), (x2, y2), rot=["6 Ω"], lado="abaixo")
    d.indutor((x2, y2), (x3, y2), rot=["15 Ω"], lado="abaixo")
    # linha inferior
    d.resistor((x1, y3), (x2, y3), rot=["5 Ω"], lado="abaixo")
    d.resistor((x2, y3), (x3, y3), rot=["5 Ω"], lado="abaixo")
    for p in ((x2, y1), (x1, y2), (x2, y2), (x3, y2), (x2, y3)):
        d.no(*p)
    d.terra(x2, y3)
    return d


def fig_17_73() -> Esquema:
    """Problema 17 (p. 643): I1 = 3 A∠0° (para cima), 4 Ω, X_L 5 Ω em série no fio superior, X_C 2 Ω,
    I2 = 5 A∠30° (para baixo); terra no nó inferior."""
    d = Esquema(740, 290, "Figura 17.73")
    x1, x2, x3, x4, yt, yb = 170, 290, 450, 570, 60, 220
    d.fonte_corrente((x1, yb), (x1, yt), rot=["**I**_1 = 3 A ∠ 0°"], lado="esquerda", para="p2")
    d.fio((x1, yt), (x2, yt))
    d.resistor((x2, yt), (x2, yb), rot=["4 Ω"], lado="direita")
    d.indutor((x2, yt), (x3, yt), rot=["5 Ω"], lado="abaixo")
    d.capacitor((x3, yt), (x3, yb), rot=["2 Ω"], lado="esquerda")
    d.fio((x3, yt), (x4, yt))
    d.fonte_corrente((x4, yt), (x4, yb), rot=["**I**_2 = 5 A ∠ 30°"], lado="direita", para="p2")
    d.fio((x1, yb), (x4, yb))
    for p in ((x2, yt), (x3, yt), (x2, yb), (x3, yb)):
        d.no(*p)
    d.terra(x2, yb)
    return d


def fig_17_76() -> Esquema:
    """Problema 20 (p. 643): E = 50 V∠120° em série com 10 Ω; 10 Ω; 2 Ω; I = 0,8 A∠70° (para baixo);
    X_C 8 Ω (fio superior) em paralelo com X_L 4 Ω (fio do meio); terra no nó inferior."""
    d = Esquema(770, 430, "Figura 17.76")
    xl, xm, xr, xi = 190, 310, 490, 600
    yt, y2, ys, yb = 60, 140, 250, 380
    d.fio((xl, y2), (xl, yt))
    d.capacitor((xl, yt), (xi, yt), rot=["8 Ω"], lado="acima")
    d.fio((xi, yt), (xi, y2))
    d.fio((xl, y2), (xm, y2))
    d.indutor((xm, y2), (xr, y2), rot=["4 Ω"], lado="abaixo")
    d.fio((xr, y2), (xi, y2))
    d.resistor((xl, y2), (xl, ys), rot=["10 Ω"], lado="direita")
    d.fonte_ca((xl, ys), (xl, yb), rot=["**E** = 50 V ∠ 120°"], lado="esquerda", dist=32, mais="p1")
    d.resistor((xm, y2), (xm, yb), rot=["10 Ω"], lado="direita")
    d.resistor((xr, y2), (xr, yb), rot=["2 Ω"], lado="esquerda")
    d.fonte_corrente((xi, y2), (xi, yb), rot=["**I** = 0,8 A ∠ 70°"], lado="direita", para="p2")
    d.fio((xl, yb), (xi, yb))
    for p in ((xl, y2), (xm, y2), (xr, y2), (xi, y2), (xm, yb), (xr, yb)):
        d.no(*p)
    d.terra(xm, yb)
    return d


def fig_17_90() -> Esquema:
    """Problema 37 (p. 645): E = 60 V∠0°, corrente I pelo 2 Ω até o vértice superior de um Δ cujos três lados
    têm 12 Ω em série com X_C 9 Ω; vértices inferiores ao fio de retorno por X_L 3 Ω; terminais abertos."""
    d = Esquema(740, 500, "Figura 17.90")
    xe, xt, yt, yb = 170, 250, 70, 450
    T, BL, BR = (500, yt), (350, 290), (650, 290)
    d.fonte_ca((xe, yt), (xe, yb), rot=["**E** = 60 V ∠ 0°"], lado="esquerda", dist=32, mais="p1")
    d.fio((xe, yt), (xt, yt))
    d.resistor((xt, yt), T, rot=["2 Ω"], lado="acima")
    d.corrente(300, yt - 18, "direita", "**I**", lado="acima", dist=10)
    # lados do Δ: 12 Ω junto ao vértice de origem e 9 Ω capacitivo junto ao outro vértice
    PL, PR = _ponto(T, BL, 0.5), _ponto(T, BR, 0.5)
    d.resistor(T, PL)
    _rotulo_diag(d, T, PL, 0.5, -22, "12 Ω")
    d.capacitor(PL, BL)
    _rotulo_diag(d, PL, BL, 0.5, -26, "9 Ω")
    d.resistor(T, PR)
    _rotulo_diag(d, T, PR, 0.5, 22, "12 Ω")
    d.capacitor(PR, BR)
    _rotulo_diag(d, PR, BR, 0.5, 26, "9 Ω")
    d.resistor(BL, (500, 290), rot=["12 Ω"], lado="abaixo")
    d.capacitor((500, 290), BR, rot=["9 Ω"], lado="abaixo")
    # ramos indutivos e retorno
    d.indutor(BL, (BL[0], yb), rot=["3 Ω"], lado="direita", dist=20)
    d.indutor(BR, (BR[0], yb), rot=["3 Ω"], lado="direita", dist=20)
    d.fio((xe, yb), (BR[0], yb))
    for p in (T, BL, BR, (BL[0], yb), (xe, yb)):
        d.no(*p)
    d.terra(xe, yb)
    d.terminal(xt, yt), d.terminal(xt, yb)
    return d


def fig_17_92() -> Esquema:
    """Problema 39 (p. 645): E = 100 V∠0° aplicada aos terminais (+ em cima), corrente I; X_L 6 Ω no fio superior;
    5 Ω e 5 Ω no fio do meio; X_C 5 Ω nas laterais e 5 Ω no centro; terra no fio inferior."""
    d = Esquema(720, 430, "Figura 17.92")
    xt, xg, xa, xm, xb = 170, 240, 300, 470, 640
    yt, ym, yb = 80, 170, 380
    d.fio((xt, yt), (xa, yt))
    d.indutor((xa, yt), (xb, yt), rot=["6 Ω"], lado="acima")
    d.fio((xa, yt), (xa, ym))
    d.fio((xb, yt), (xb, ym))
    d.resistor((xa, ym), (xm, ym), rot=["5 Ω"], lado="acima")
    d.resistor((xm, ym), (xb, ym), rot=["5 Ω"], lado="acima")
    d.capacitor((xa, ym), (xa, yb), rot=["5 Ω"], lado="direita")
    d.resistor((xm, ym), (xm, yb), rot=["5 Ω"], lado="direita")
    d.capacitor((xb, ym), (xb, yb), rot=["5 Ω"], lado="direita")
    d.fio((xt, yb), (xb, yb))
    for p in ((xa, yt), (xa, ym), (xm, ym), (xb, ym), (xg, yb), (xa, yb), (xm, yb)):
        d.no(*p)
    d.terra(xg, yb)
    d.terminal(xt, yt), d.terminal(xt, yb)
    d.texto(xt - 12, yt + 6, "+", "end", tam=18)
    d.texto(xt - 12, yb + 6, "−", "end", tam=18)
    d.texto(xt + 8, (yt + yb) / 2 + 5.5, "**E** = 100 V ∠ 0°", "end")
    d.corrente(xt + 50, yt - 18, "direita", "**I**", lado="acima", dist=10)
    return d


FIGURAS = {
    "17.58": fig_17_58,
    "17.59": fig_17_59,
    "17.66": fig_17_66,
    "17.67": fig_17_67,
    "17.73": fig_17_73,
    "17.76": fig_17_76,
    "17.90": fig_17_90,
    "17.92": fig_17_92,
}
