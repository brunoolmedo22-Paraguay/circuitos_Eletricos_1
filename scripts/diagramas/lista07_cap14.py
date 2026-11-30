"""Lista 07 — figuras do capítulo 14 (Seções 14.5 e 14.12), redesenhadas a partir dos dados técnicos do livro."""

from esquemas import Esquema


def _bloco_h(d: Esquema, xm, y, w=130, h=50):
    """Bloco (retângulo azul-claro, sem conteúdo) inserido num fio horizontal, centrado em (xm, y)."""
    d.caixa(xm - w / 2, y - h / 2, w, h)
    return xm - w / 2, xm + w / 2


def _bloco_v(d: Esquema, x, ym, w=56, h=110):
    """Bloco (retângulo azul-claro, sem conteúdo) inserido num fio vertical, centrado em (x, ym)."""
    d.caixa(x - w / 2, ym - h / 2, w, h)
    return ym - h / 2, ym + h / 2


def fig_14_82() -> Esquema:
    """Problema 35 (p. 529): e = 120 sen(10⁴t + 60°) alimentando C1 = 2 µF e C2 = 10 µF em paralelo; is, i1, i2."""
    d = Esquema(620, 320, "Figura 14.82")
    xe, x1, x2, yt, yb = 120, 330, 510, 70, 250
    d.fonte_ca((xe, yt), (xe, yb), mais="p1")
    d.texto(xe - 42, (yt + yb) / 2 + 6, "e")
    d.fio((xe, yt), (x2, yt))
    d.capacitor((x1, yt), (x1, yb), rot=["2 µF"], lado="direita", oposto=["C_1"])
    d.capacitor((x2, yt), (x2, yb), rot=["10 µF"], lado="direita", oposto=["C_2"])
    d.fio((xe, yb), (x2, yb))
    d.no(x1, yt), d.no(x1, yb), d.no(xe, yb)
    d.terra(xe, yb)
    d.corrente(190, yt - 20, "direita", "i_s", lado="acima", dist=10)
    d.corrente(x1 + 20, 112, "baixo", "i_1", lado="direita", dist=10)
    d.corrente(x2 + 20, 112, "baixo", "i_2", lado="direita", dist=10)
    d.texto(330, yb + 40, "e = 120 sen(10^{4}t + 60°)")
    return d


def fig_14_84() -> Esquema:
    """Problema 55 (p. 530): diagrama de blocos em série — fonte e_in, bloco com v_a, bloco com v_b; terra."""
    d = Esquema(600, 330, "Figura 14.84")
    xe, xa, xr, yt, yb = 110, 310, 490, 70, 270
    d.fonte_ca((xe, yt), (xe, yb), mais="p1", lado_sinais="direita")
    d.texto(xe + 28, (yt + yb) / 2 + 6, "e_{in}", ancora="start")
    a0, a1 = _bloco_h(d, xa, yt)
    d.fio((xe, yt), (a0, yt))
    ym = 170
    b0, b1 = _bloco_v(d, xr, ym, h=100)
    d.fio((a1, yt), (xr, yt), (xr, b0))
    d.fio((xr, b1), (xr, yb), (xe, yb))
    d.tensao((a0 + 10, yt + 46), (a1 - 10, yt + 46), "v_a")
    d.tensao((xr - 52, b0 + 14), (xr - 52, b1 - 14), "v_b", (xr - 52, ym))
    d.no(xe, yb)
    d.terra(xe, yb)
    return d


def fig_14_85() -> Esquema:
    """Problema 56 (p. 530): dois blocos em paralelo alimentados por terminais à esquerda; is, i1, i2."""
    d = Esquema(560, 320, "Figura 14.85")
    xl, x1, x2, yt, yb = 40, 290, 470, 60, 270
    ym = 170
    d.fio((xl, yt), (x2, yt))
    d.fio((xl, yb), (x2, yb))
    for x in (x1, x2):
        b0, b1 = _bloco_v(d, x, ym)
        d.fio((x, yt), (x, b0))
        d.fio((x, b1), (x, yb))
    d.no(x1, yt), d.no(x1, yb)
    d.corrente(150, yt + 20, "direita", "i_s", lado="abaixo", dist=8)
    d.corrente(x1 + 16, 88, "baixo", "i_1", lado="direita", dist=8)
    d.corrente(x2 - 16, 88, "baixo", "i_2", lado="esquerda", dist=8)
    return d


def fig_14_86() -> Esquema:
    """Problema 57 (p. 531): fonte e_in; bloco v_a em série; bloco sem rótulo ∥ bloco v_b; bloco v_c no retorno."""
    d = Esquema(700, 330, "Figura 14.86")
    xe, xa, xm, xr, yt, yb = 100, 280, 470, 630, 70, 270
    ym = 170
    d.fonte_ca((xe, yt), (xe, yb), mais="p1", lado_sinais="direita")
    d.texto(xe + 28, ym + 6, "e_{in}", ancora="start")
    a0, a1 = _bloco_h(d, xa, yt)
    c0, c1 = _bloco_h(d, xa, yb)
    d.fio((xe, yt), (a0, yt))
    d.fio((a1, yt), (xr, yt))
    d.fio((xe, yb), (c0, yb))
    d.fio((c1, yb), (xr, yb))
    for x in (xm, xr):
        b0, b1 = _bloco_v(d, x, ym)
        d.fio((x, yt), (x, b0))
        d.fio((x, b1), (x, yb))
    d.tensao((a0 + 10, yt + 46), (a1 - 10, yt + 46), "v_a")
    d.tensao((xr - 52, ym - 40), (xr - 52, ym + 40), "v_b", (xr - 52, ym))
    d.tensao((c1 - 10, yb - 46), (c0 + 10, yb - 46), "v_c")
    d.no(xm, yt), d.no(xm, yb), d.no(xe, yb)
    d.terra(xe, yb)
    return d


def fig_14_87() -> Esquema:
    """Problema 58 (p. 531): três ramos em paralelo (o do meio com dois blocos em série); is, i1, i2, i3."""
    d = Esquema(640, 360, "Figura 14.87")
    xl, x1, x2, x3, yt, yb = 40, 230, 400, 570, 60, 320
    d.fio((xl, yt), (x3, yt))
    d.fio((xl, yb), (x3, yb))
    for x in (x1, x3):
        b0, b1 = _bloco_v(d, x, 180)
        d.fio((x, yt), (x, b0))
        d.fio((x, b1), (x, yb))
    s0, s1 = _bloco_v(d, x2, 128, w=104, h=70)
    i0, i1 = _bloco_v(d, x2, 228, w=104, h=70)
    d.fio((x2, yt), (x2, s0))
    d.fio((x2, s1), (x2, i0))
    d.fio((x2, i1), (x2, yb))
    d.no(x1, yt), d.no(x1, yb), d.no(x2, yt), d.no(x2, yb)
    d.corrente(110, yt + 20, "direita", "i_s", lado="abaixo", dist=8)
    d.corrente(x1 + 16, 92, "baixo", "i_1", lado="direita", dist=8)
    d.corrente(x2 + 16, 291, "baixo", "i_2", lado="direita", dist=8)
    d.corrente(x3 - 16, 92, "baixo", "i_3", lado="esquerda", dist=8)
    return d


FIGURAS = {"14.82": fig_14_82, "14.84": fig_14_84, "14.85": fig_14_85, "14.86": fig_14_86, "14.87": fig_14_87}
