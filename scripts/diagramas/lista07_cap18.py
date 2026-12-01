"""Lista 07 — figuras do capítulo 18 (Seções 18.2 a 18.5), redesenhadas a partir dos dados técnicos do livro.

O livro destaca em azul os elementos entre os terminais a e b (e as cargas Z_L) e, em algumas figuras, marca em
azul-claro a região dos nós a/b ou da carga. Aqui: elementos destacados em ``AZUL`` e regiões como retângulo claro.
"""

from contextlib import contextmanager
from html import escape

from esquemas import AZUL, CAIXA, TRACO, Esquema, _num


@contextmanager
def _azul(d: Esquema):
    """Tudo o que for desenhado dentro do bloco sai em azul (traços, rótulos e nós), como o destaque do livro."""
    n = len(d.el)
    yield d
    d.el[n:] = [s.replace(TRACO, AZUL) for s in d.el[n:]]


def _regiao(d: Esquema, x, y, w, h):
    """Região destacada (retângulo claro, sem contorno). Chamar antes dos fios para ficar ao fundo."""
    d._add(f'<rect x="{_num(x)}" y="{_num(y)}" width="{_num(w)}" height="{_num(h)}" fill="{CAIXA}" stroke="none"/>')


def _carga_zl(d: Esquema, x, y_cima, y_baixo, w=56):
    """Caixa da carga Z_L (fundo claro, contorno e texto azuis) entre as ordenadas dadas."""
    with _azul(d):
        d.caixa(x - w / 2, y_cima, w, y_baixo - y_cima, ["**Z**_L"])


def _ponto(p, q, t):
    return (p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t)


def _rot_diag(d: Esquema, p1, p2, s, normal, dist):
    """Rótulo de componente diagonal (p1–p2): texto com o canto mais próximo a ``dist`` px do centro, na direção
    ``normal`` ("NE", "NO", "SE", "SO")."""
    cx, cy = (p1[0] + p2[0]) / 2, (p1[1] + p2[1]) / 2
    sx = 1 if "E" in normal else -1
    sy = -1 if normal.startswith("N") else 1
    x, y = cx + sx * dist * 0.7071, cy + sy * dist * 0.7071
    d.texto(x, y + (12 if sy > 0 else 0), s, ancora="start" if sx > 0 else "end")


def _texto_italico(d: Esquema, x, y, partes, ancora="middle"):
    """Texto com trechos em itálico: ``partes`` = [(trecho, italico), ...]."""
    spans = "".join(f'<tspan font-style="italic">{escape(t)}</tspan>' if it else escape(t) for t, it in partes)
    d._add(f'<text x="{_num(x)}" y="{_num(y)}" text-anchor="{ancora}" fill="{TRACO}" stroke="none" '
           f'font-size="16">{spans}</text>')


# ---------------------------------------------------------------------------------------------- Seção 18.2
def fig_18_107() -> Esquema:
    """Problema 3 (p. 677): E = 10 V∠90°, I = 0,6 A∠120°, R = 4 Ω, X_L = 3 Ω, X_C1 = 6 Ω, X_C2 = 7 Ω; I_L."""
    d = Esquema(760, 360, "Figura 18.107")
    xl, xm, xr = 180, 390, 590
    yt, ym, yb = 60, 150, 310
    d.resistor((xl, yt), (xr, yt), rot=["R"], oposto=["4 Ω"])
    d.fio((xl, ym), (xl, yt))
    d.fio((xr, yt), (xr, ym))
    d.indutor((xl, ym), (xm, ym), rot=["X_L"], oposto=["3 Ω"])
    d.capacitor((xm, ym), (xr, ym), rot=["X_{C1}"], oposto=["6 Ω"], dist=24)
    d.capacitor((xm, ym), (xm, yb), rot=["X_{C2}"], lado="esquerda", oposto=["7 Ω"])
    d.fonte_ca((xl, ym), (xl, yb), rot=["**E** = 10 V ∠ 90°"], lado="esquerda", mais="p1")
    d.fonte_corrente((xr, yb), (xr, ym), rot=["**I** = 0,6 A ∠ 120°"], lado="direita", para="p2")
    d.fio((xl, yb), (xr, yb))
    d.corrente(xl + 42, ym + 13, "direita", "**I**_L", lado="abaixo", dist=8)
    for p in ((xl, ym), (xm, ym), (xr, ym), (xm, yb)):
        d.no(*p)
    d.terra(xm, yb)
    return d


def fig_18_108() -> Esquema:
    """Problema 4 (p. 677): e = 20 sen(1000t + 60°), bateria de 5 V (− à esquerda, + à direita), C = 4,7 µF,
    R1 = 47 Ω, L = 47 mH, R2 = 22 Ω; corrente i em R1."""
    d = Esquema(700, 380, "Figura 18.108")
    xl, xm, xr = 150, 380, 600
    yt, yb = 80, 280
    d.fonte_ca((xl, yt), (xl, yb), mais="p1")
    d.texto(xl - 34, (yt + yb) / 2 + 6, "e", ancora="end", italico=True)
    d.capacitor((xl, yt), (xm, yt), rot=["C"], oposto=["4,7 µF"], dist=24)
    d.fonte_cc((xm, yt), (xr, yt), rot=["5 V"], lado="acima", dist=40, mais="p2")
    d.resistor((xm, yt), (xm, yb), rot=["R_1"], lado="esquerda", oposto=["47 Ω"])
    d.indutor((xr, yt), (xr, yb), rot=["L"], lado="esquerda", oposto=["47 mH"])
    d.resistor((xm, yb), (xr, yb), rot=["R_2"], oposto=["22 Ω"])
    d.fio((xl, yb), (xm, yb))
    d.corrente(xm + 14, yt + 32, "baixo")
    d.texto(xm + 26, yt + 38, "i", ancora="start", cor=AZUL, italico=True)
    for p in ((xm, yt), (xm, yb), (xl, yb)):
        d.no(*p)
    d.terra(xl, yb)
    _texto_italico(d, (xl + xr) / 2, yb + 62,
                   [("e", True), (" = 20 sen (1000", False), ("t", True), (" + 60°)", False)])
    return d


# ---------------------------------------------------------------------------------------------- Seção 18.3
def fig_18_119() -> Esquema:
    """Problemas 15 e 31 (p. 679): I = 0,1 A∠0°, R1 = 20 Ω, X_L = 20 Ω, X_C = 32 Ω entre a e b, R2 = 68 Ω."""
    d = Esquema(700, 340, "Figura 18.119")
    xs, x1, x2, x3 = 185, 315, 455, 575
    yt, yb, ym = 60, 290, 175
    ya, yb_ = 102, 248
    d.fonte_corrente((xs, yb), (xs, yt), rot=["**I** = 0,1 A ∠ 0°"], lado="esquerda", para="p2")
    d.fio((xs, yt), (x3, yt))
    d.resistor((x1, yt), (x1, ym), rot=["R_1"], lado="esquerda", oposto=["20 Ω"])
    d.indutor((x1, ym), (x1, yb), rot=["X_L"], lado="esquerda", oposto=["20 Ω"])
    d.resistor((x3, yt), (x3, yb), rot=["R_2 = 68 Ω"], lado="direita")
    d.fio((xs, yb), (x3, yb))
    d.fio((x2, yt), (x2, ya))
    d.fio((x2, yb_), (x2, yb))
    xg = (xs + x1) / 2
    for p in ((x1, yt), (x2, yt), (x1, yb), (x2, yb), (xg, yb)):
        d.no(*p)
    d.terra(xg, yb)
    with _azul(d):
        d.capacitor((x2, ya), (x2, yb_), rot=["X_C"], lado="esquerda", oposto=["32 Ω"])
        d.terminal(x2, ya)
        d.terminal(x2, yb_)
        d.texto(x2 + 12, ya + 6, "a", ancora="start", italico=True)
        d.texto(x2 + 12, yb_ + 6, "b", ancora="start", italico=True)
    return d


def fig_18_120() -> Esquema:
    """Problema 16 (p. 679): ponte; E = 50 V∠0°, R1 = 2 Ω, X_C1 = 8 Ω, R2 = 10 Ω, X_L = 4 Ω, X_C2 = 6 Ω (a–b)."""
    d = Esquema(700, 440, "Figura 18.120")
    xs = 190
    T, L, R, B = (470, 60), (310, 220), (630, 220), (470, 380)
    d.fonte_ca((xs, T[1]), (xs, B[1]), rot=["**E** = 50 V ∠ 0°"], lado="esquerda", mais="p1",
               lado_sinais="direita")
    d.fio((xs, T[1]), T)
    d.fio((xs, B[1]), B)
    d.resistor(L, T)
    _rot_diag(d, L, T, "R_1", "NO", 16)
    _rot_diag(d, L, T, "2 Ω", "SE", 16)
    d.capacitor(T, R)
    _rot_diag(d, T, R, "X_{C1}", "NE", 24)
    _rot_diag(d, T, R, "8 Ω", "SO", 24)
    d.resistor(L, R, rot=["R_2"], oposto=["10 Ω"])
    d.indutor(L, B, inverter=True)
    _rot_diag(d, L, B, "X_L", "NE", 16)
    _rot_diag(d, L, B, "4 Ω", "SO", 26)
    a, b = _ponto(R, B, 0.2), _ponto(R, B, 0.8)
    d.fio(R, a)
    d.fio(b, B)
    for p in (T, L, R, B, (xs, B[1])):
        d.no(*p)
    d.terra(xs, B[1])
    with _azul(d):
        d.capacitor(a, b)
        d.terminal(*a)
        d.terminal(*b)
        _rot_diag(d, a, b, "X_{C2}", "NO", 24)
        _rot_diag(d, a, b, "6 Ω", "SE", 24)
        d.texto(a[0] + 10, a[1] + 20, "a", ancora="start", italico=True)
        d.texto(b[0] + 10, b[1] + 20, "b", ancora="start", italico=True)
    return d


def fig_18_121() -> Esquema:
    """Problemas 17 e 32 (p. 679): E1 = 120 V∠0°, R = 10 Ω, X_L = 8 Ω, X_C = 8 Ω, I = 0,5 A∠60°, Z_L entre a e b."""
    d = Esquema(740, 350, "Figura 18.121")
    xs, x1, x2, x3 = 200, 340, 480, 670
    yt, yb = 70, 290
    ya, yb_ = 108, 252
    d.fonte_ca((xs, yt), (xs, yb), rot=["**E**_1 = 120 V ∠ 0°"], lado="esquerda", mais="p1")
    d.resistor((xs, yt), (x1, yt), rot=["R"], oposto=["10 Ω"])
    d.indutor((x1, yt), (x1, yb), rot=["X_L"], lado="esquerda", oposto=["8 Ω"])
    d.capacitor((x1, yt), (x2, yt), rot=["X_C"], oposto=["8 Ω"], dist=24)
    d.fonte_corrente((x2, yb), (x2, yt), rot=["**I** =", "0,5 A ∠ 60°"], lado="direita", para="p2")
    d.fio((x2, yt), (x3, yt), (x3, ya))
    d.fio((x3, yb_), (x3, yb), (xs, yb))
    for p in ((x1, yt), (x2, yt), (x1, yb), (x2, yb)):
        d.no(*p)
    d.terra(x1, yb)
    with _azul(d):
        d.fio((x3, ya), (x3, 135))
        d.fio((x3, 225), (x3, yb_))
    _carga_zl(d, x3, 135, 225)
    with _azul(d):
        d.terminal(x3, ya)
        d.terminal(x3, yb_)
        d.texto(x3 + 12, ya + 6, "a", ancora="start", italico=True)
        d.texto(x3 + 12, yb_ + 6, "b", ancora="start", italico=True)
    return d


# ---------------------------------------------------------------------------------------------- Seção 18.4
def fig_18_126() -> Esquema:
    """Problema 33 (p. 680): E = 20 V∠0°, R1 = 6 Ω, X_L = 8 Ω, Z_L entre a e b, R2 = 9 Ω, X_C = 12 Ω,
    I2 = 0,4 A∠20°."""
    d = Esquema(760, 370, "Figura 18.126")
    xs, xm, xa, x2, x3 = 130, 255, 380, 500, 620
    yt, yb, ym = 70, 320, 195
    ya, yb_ = 110, 280
    d.fonte_ca((xs, yt), (xs, yb), rot=["**E**"], lado="esquerda", mais="p1")
    d.texto(xs + 30, (yt + yb) / 2 + 5.5, "20 V ∠ 0°", ancora="start")
    d.resistor((xs, yt), (xm, yt), rot=["R_1"], oposto=["6 Ω"])
    d.indutor((xm, yt), (xa, yt), rot=["X_L"], oposto=["8 Ω"])
    d.fio((xa, yt), (x3, yt))
    d.resistor((x2, yt), (x2, ym), rot=["R_2"], lado="esquerda", oposto=["9 Ω"])
    d.capacitor((x2, ym), (x2, yb), rot=["X_C"], lado="esquerda", oposto=["12 Ω"])
    d.fonte_corrente((x3, yb), (x3, yt), rot=["**I**_2 =", "0,4 A ∠ 20°"], lado="direita", para="p2")
    d.fio((xs, yb), (x3, yb))
    d.fio((xa, yt), (xa, ya))
    d.fio((xa, yb_), (xa, yb))
    for p in ((xa, yt), (x2, yt), (xa, yb), (x2, yb), (xs, yb)):
        d.no(*p)
    d.terra(xs, yb)
    with _azul(d):
        d.fio((xa, ya), (xa, 150))
        d.fio((xa, 240), (xa, yb_))
    _carga_zl(d, xa, 150, 240)
    with _azul(d):
        d.terminal(xa, ya)
        d.terminal(xa, yb_)
        d.texto(xa - 12, ya + 6, "a", ancora="end", italico=True)
        d.texto(xa - 12, yb_ + 6, "b", ancora="end", italico=True)
    return d


def fig_18_127() -> Esquema:
    """Problema 34 (p. 680): E1 = 120 V∠30°, R1 = 3 Ω, X_C = 8 Ω, R2 = 8 Ω, X_L = 4 Ω; entre a e b (destacados):
    R3 = 68 Ω e o ramo R4 = 40 Ω + E2 = 108 V∠0°."""
    d = Esquema(740, 400, "Figura 18.127")
    xs, x1, x2, x3 = 185, 310, 450, 570
    yt, yb = 70, 330
    _regiao(d, x2 - 14, yt - 9, x3 - x2 + 28, 18)
    _regiao(d, x2 - 14, yb - 9, x3 - x2 + 28, 18)
    d.resistor((xs, yt), (xs, 160), rot=["R_1 = 3 Ω"], lado="esquerda")
    d.fonte_ca((xs, 160), (xs, yb), rot=["**E**_1 = 120 V ∠ 30°"], lado="esquerda", mais="p1")
    d.fio((xs, yt), (x1, yt))
    d.capacitor((x1, yt), (x1, 180), rot=["X_C"], lado="esquerda", oposto=["8 Ω"])
    d.resistor((x1, 180), (x1, yb), rot=["R_2"], lado="esquerda", oposto=["8 Ω"])
    d.indutor((x1, yt), (x2, yt), rot=["X_L"], oposto=["4 Ω"])
    d.fio((xs, yb), (x2, yb))
    for p in ((x1, yt), (x1, yb)):
        d.no(*p)
    d.terra(x1, yb)
    with _azul(d):
        d.fio((x2, yt), (x3, yt))
        d.fio((x2, yb), (x3, yb))
        d.resistor((x2, yt), (x2, yb), rot=["R_3"], lado="esquerda", oposto=["68 Ω"])
        d.resistor((x3, yt), (x3, 165), rot=["R_4"], lado="esquerda", oposto=["40 Ω"])
        d.fonte_ca((x3, 165), (x3, yb), rot=["**E**_2 = 108 V ∠ 0°"], lado="direita", mais="p1",
                   lado_sinais="direita")
        d.texto((x2 + x3) / 2, yt - 18, "a", italico=True)
        d.texto((x2 + x3) / 2, yb + 32, "b", italico=True)
    d.no(x2, yt)
    d.no(x2, yb)
    return d


# ---------------------------------------------------------------------------------------------- Seção 18.5
def fig_18_130() -> Esquema:
    """Problema 45 (p. 681): R1 = 3 Ω, X_L = 4 Ω, I = 2 A∠30°, R2 = 2 Ω, carga Z_L."""
    d = Esquema(650, 350, "Figura 18.130")
    x1, xs, x2, x3 = 150, 330, 460, 580
    yt, yb = 70, 300
    d.indutor((x1, yt), (xs, yt), rot=["X_L"], oposto=["4 Ω"])
    d.fio((xs, yt), (x3, yt), (x3, 140))
    d.resistor((x1, yt), (x1, yb), rot=["R_1"], lado="esquerda", oposto=["3 Ω"])
    d.fonte_corrente((xs, yb), (xs, yt), para="p2")
    d.texto(xs - 9, 252, "**I** =", ancora="end")
    d.texto(xs + 9, 252, "2 A ∠ 30°", ancora="start")
    d.resistor((x2, yt), (x2, yb), rot=["R_2"], lado="esquerda", oposto=["2 Ω"])
    d.fio((x3, 230), (x3, yb), (x1, yb))
    _carga_zl(d, x3, 140, 230)
    xg = (xs + x2) / 2
    for p in ((xs, yt), (x2, yt), (xs, yb), (x2, yb), (xg, yb)):
        d.no(*p)
    d.terra(xg, yb)
    return d


def fig_18_132() -> Esquema:
    """Problema 47 (p. 681): E1 = 100 V∠0°, R1 = 3 Ω, X_L1 = 4 Ω, Z_L em série com X_C = 8 Ω, X_L2 = 9 Ω,
    R2 = 12 Ω, E2 = 200 V∠90°."""
    d = Esquema(780, 400, "Figura 18.132")
    xl, xm, xr = 180, 385, 590
    yt, yb = 60, 340
    d.indutor((xl, yt), (xm, yt), rot=["X_{L1}"], oposto=["4 Ω"])
    d.indutor((xm, yt), (xr, yt), rot=["X_{L2}"], oposto=["9 Ω"])
    d.resistor((xl, yt), (xl, 165), rot=["R_1"], lado="esquerda", oposto=["3 Ω"])
    d.fonte_ca((xl, 165), (xl, yb), rot=["**E**_1 = 100 V ∠ 0°"], lado="esquerda", mais="p1")
    d.resistor((xr, yt), (xr, 165), rot=["R_2"], lado="esquerda", oposto=["12 Ω"])
    d.fonte_ca((xr, 165), (xr, yb), rot=["**E**_2 = 200 V ∠ 90°"], lado="direita", mais="p1",
               lado_sinais="direita")
    d.fio((xm, yt), (xm, 110))
    _carga_zl(d, xm, 110, 200)
    d.capacitor((xm, 200), (xm, yb), rot=["X_C"], lado="esquerda", oposto=["8 Ω"])
    d.fio((xl, yb), (xr, yb))
    d.no(xm, yt)
    d.no(xm, yb)
    d.terra(xm, yb)
    return d


def fig_18_134() -> Esquema:
    """Problema 52 (p. 681): E = 50 V∠0°, R = 2 kΩ em paralelo com X_C = 2 kΩ; CARGA: R_L variável e X_L = 2 kΩ."""
    d = Esquema(720, 420, "Figura 18.134")
    xs, p1, p2, xr = 170, 300, 480, 620
    yr, yw, yc, yb = 70, 140, 210, 360
    yl = 245  # junção R_L–X_L
    _regiao(d, xr - 72, yw - 36, 160, yb - yw + 72)
    d.texto(xr + 8, yw - 48, "CARGA")
    d.fonte_ca((xs, yw), (xs, yb), rot=["**E** = 50 V ∠ 0°"], lado="esquerda", mais="p1")
    d.fio((xs, yw), (p1, yw))
    d.fio((p1, yr), (p1, yc))
    d.fio((p2, yr), (p2, yc))
    d.resistor((p1, yr), (p2, yr), rot=["R"], oposto=["2 kΩ"])
    d.capacitor((p1, yc), (p2, yc), rot=["X_C"], oposto=["2 kΩ"], dist=24)
    d.fio((p2, yw), (xr, yw))
    d.resistor((xr, yw), (xr, yl), rot=["R_L"], lado="esquerda", dist=28)
    cy = (yw + yl) / 2
    d.seta((xr - 13, cy + 18), (xr + 17, cy - 20), cor=TRACO, largura=1.8)  # resistor variável
    d.indutor((xr, yl), (xr, yb), rot=["X_L"], lado="esquerda", oposto=["2 kΩ"])
    d.fio((xr, yb), (xs, yb))
    for p in ((p1, yw), (p2, yw), (xs, yb)):
        d.no(*p)
    d.terra(xs, yb)
    return d


FIGURAS = {
    "18.107": fig_18_107,
    "18.108": fig_18_108,
    "18.119": fig_18_119,
    "18.120": fig_18_120,
    "18.121": fig_18_121,
    "18.126": fig_18_126,
    "18.127": fig_18_127,
    "18.130": fig_18_130,
    "18.132": fig_18_132,
    "18.134": fig_18_134,
}
