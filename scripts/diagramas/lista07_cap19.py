"""Lista 07 — figuras do capítulo 19 (Potência CA), redesenhadas a partir dos dados técnicos do livro."""

import re

from esquemas import AZUL, CAIXA, TAM, TRACO, Esquema, _num, rich

CINZA = "#d4d6d8"


# ---------------------------------------------------------------------- auxiliares locais
def _texto_it(d: Esquema, x, y, s, ancora="middle", cor=TRACO, tam=TAM):
    """Texto com trechos em itálico marcados por ``~...~`` (o restante aceita a marcação de ``rich``)."""
    partes = re.split(r"~([^~]+)~", s)
    corpo = "".join(f'<tspan font-style="italic">{rich(p)}</tspan>' if i % 2 else rich(p)
                    for i, p in enumerate(partes))
    d._add(f'<text x="{_num(x)}" y="{_num(y)}" text-anchor="{ancora}" fill="{cor}" stroke="none" '
           f'font-size="{tam}">{corpo}</text>')


def _carga(d: Esquema, cx, cy, linhas, titulo, pos_titulo="acima", w=150, h=64):
    """Caixa de carga centrada em (cx, cy) com duas linhas de texto (``~L~`` em itálico) e o título "Carga n".

    ``pos_titulo``: 'acima' (centrado sobre a caixa) ou 'esquerda' (acima da caixa, à esquerda do fio vertical
    que chega ao meio da borda superior)."""
    x, y = cx - w / 2, cy - h / 2
    d.caixa(x, y, w, h)
    step = TAM * 1.25
    y0 = cy - (len(linhas) - 1) * step / 2 + TAM * 0.35
    for i, s in enumerate(linhas):
        _texto_it(d, cx, y0 + i * step, s)
    if pos_titulo == "acima":
        d.texto(cx, y - 10, titulo)
    else:
        d.texto(cx - 8, y - 9, titulo, ancora="end")
    return x, y, w, h


def _fonte(d: Esquema, xe, yt, yb, rotulo):
    """Fonte senoidal vertical (+ em cima) com o rótulo à esquerda, terra no nó de baixo."""
    ym = (yt + yb) / 2
    d.fonte_ca((xe, yt), (xe, yb), mais="p1")
    d.texto(xe - 34, ym + 6, rotulo, ancora="end")
    d.no(xe, yb)
    d.terra(xe, yb)


def _is(d: Esquema, xe, yt):
    """Seta azul de I_s logo abaixo do fio de cima, saindo da fonte, com o rótulo abaixo."""
    d.corrente(xe + 36, yt + 14, "direita", comprimento=42)
    _texto_it(d, xe + 24, yt + 38, "**I**~_s~", ancora="middle", cor=AZUL)


# ---------------------------------------------------------------------- figuras
def fig_19_46() -> Esquema:
    """Problema 3 (p. 707): E = 100 V ∠ 90°; Carga 1 em série com a fonte; Cargas 2 e 3 em paralelo após a Carga 1."""
    d = Esquema(760, 400, "Figura 19.46")
    xe, yt, yb = 170, 120, 350
    x2, x3 = 500, 670
    _fonte(d, xe, yt, yb, "**E** = 100 V ∠ 90°")
    bx, by, bw, bh = _carga(d, 340, yt, ["200 VAR (~L~)", "0 W"], "Carga 1")
    d.fio((xe, yt), (bx, yt))
    d.fio((bx + bw, yt), (x3, yt))
    _is(d, xe, yt)
    for xc, linhas, tit in ((x2, ["600 VAR (~C~)", "100 W"], "Carga 2"), (x3, ["0 VAR", "300 W"], "Carga 3")):
        cy = 235
        _, y, _, h = _carga(d, xc, cy, linhas, tit, pos_titulo="esquerda", w=140)
        d.fio((xc, yt), (xc, y))
        d.fio((xc, y + h), (xc, yb))
    d.fio((xe, yb), (x3, yb))
    d.no(x2, yt), d.no(x2, yb)
    return d


def fig_19_47() -> Esquema:
    """Problema 4 (p. 707): E = 200 V ∠ 0°; (Carga 1 em série com Carga 2) em paralelo com Carga 3."""
    d = Esquema(740, 420, "Figura 19.47")
    xe, yt, yb = 160, 80, 370
    x1, x3 = 410, 630
    _fonte(d, xe, yt, yb, "**E** = 200 V ∠ 0°")
    d.fio((xe, yt), (x3, yt))
    d.fio((xe, yb), (x3, yb))
    _is(d, xe, yt)
    _, y1, _, h1 = _carga(d, x1, 160, ["1200 VAR (~L~)", "600 W"], "Carga 1", pos_titulo="esquerda")
    _, y2, _, h2 = _carga(d, x1, 290, ["1800 VAR (~C~)", "500 W"], "Carga 2", pos_titulo="esquerda")
    d.fio((x1, yt), (x1, y1))
    d.fio((x1, y1 + h1), (x1, y2))
    d.fio((x1, y2 + h2), (x1, yb))
    _, y3, _, h3 = _carga(d, x3, 225, ["600 VAR (~L~)", "100 W"], "Carga 3", pos_titulo="esquerda")
    d.fio((x3, yt), (x3, y3))
    d.fio((x3, y3 + h3), (x3, yb))
    d.no(x1, yt), d.no(x1, yb)
    return d


def fig_19_54() -> Esquema:
    """Problema 13 (p. 709): E = 100 V ∠ 0°; Carga 1 em paralelo com a fonte; Carga 2 em série com Carga 3."""
    d = Esquema(760, 400, "Figura 19.54")
    xe, yt, yb = 160, 120, 350
    x1, x3 = 300, 650
    _fonte(d, xe, yt, yb, "**E** = 100 V ∠ 0°")
    bx, by, bw, bh = _carga(d, 475, yt, ["0 VAR", "300 W"], "Carga 2", w=140)
    d.fio((xe, yt), (bx, yt))
    d.fio((bx + bw, yt), (x3, yt))
    _is(d, xe, yt)
    for xc, linhas, tit in ((x1, ["500 VAR (~C~)", "0 W"], "Carga 1"), (x3, ["500 VAR (~L~)", "600 W"], "Carga 3")):
        _, y, _, h = _carga(d, xc, 245, linhas, tit, pos_titulo="esquerda", w=140)
        d.fio((xc, yt), (xc, y))
        d.fio((xc, y + h), (xc, yb))
    d.fio((xe, yb), (x3, yb))
    d.no(x1, yt), d.no(x1, yb)
    return d


def fig_19_58() -> Esquema:
    """Problema 20 (p. 710): fonte E; corrente I; wattímetro (bobinas CC e PC); voltímetro V; amperímetro I; CARGA."""
    d = Esquema(770, 360, "Figura 19.58")
    xe, yt, yb = 110, 100, 290
    xw0, xw1 = 225, 420  # região do wattímetro
    xcc0, xcc1, xpc, xv, xa, xcg = 245, 345, 390, 510, 600, 660
    ym = (yt + yb) / 2
    # região destacada do wattímetro (atrás de tudo)
    d._add(f'<rect x="{xw0}" y="{yt - 48}" width="{xw1 - xw0}" height="{yb - yt + 92}" fill="{CAIXA}" '
           f'stroke="none"/>')
    d.texto((xw0 + xpc) / 2 - 4, yb - 14, "Wattímetro")
    # fonte
    d.fonte_ca((xe, yt), (xe, yb), mais="p1")
    d.texto(xe - 34, ym + 6, "**E**", ancora="end")
    d.no(xe, yb)
    d.terra(xe, yb)
    # seta da corrente I saindo da fonte (sobe junto ao fio e vira para a direita)
    xs, ys = xe - 10, yt - 30
    d.caminho(f"M{xs} {yt - 6} L{xs} {ys + 10} Q{xs} {ys} {xs + 10} {ys} L{xe + 36} {ys}", largura=1.8)
    d._ponta((xe + 42, ys), 1, 0, TRACO)
    d.texto(xe + 10, ys - 10, "**I**")
    # bobina de corrente (CC) em série e bobina de potencial (PC) em derivação
    d.fio((xe, yt), (xcc0, yt))
    d.indutor((xcc0, yt), (xcc1, yt), lado="abaixo")
    _texto_it(d, (xcc0 + xcc1) / 2, yt + 30, "~CC~")
    d.fio((xcc1, yt), (xa - 22, yt))
    d.indutor((xpc, yt), (xpc, yb), lado="esquerda")
    _texto_it(d, xpc - 16, ym + 6, "~PC~", ancora="end")
    # voltímetro em paralelo
    d.fio((xv, yt), (xv, ym - 22))
    d.medidor(xv, ym, "V", r=22)
    d.fio((xv, ym + 22), (xv, yb))
    # amperímetro em série
    d.medidor(xa, yt, "I", r=22)
    d.fio((xa + 22, yt), (xcg, yt))
    # carga
    d.fio((xe, yb), (xcg, yb))
    d.caixa(xcg, yt - 22, 100, yb - yt + 44, ["CARGA"], preenchimento=CINZA)
    for x in (xpc, xv):
        d.no(x, yt), d.no(x, yb)
    return d


FIGURAS = {
    "19.46": fig_19_46,
    "19.47": fig_19_47,
    "19.54": fig_19_54,
    "19.58": fig_19_58,
}
