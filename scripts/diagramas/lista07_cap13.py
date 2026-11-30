"""Lista 07 — figuras do capítulo 13 (formas de onda), redesenhadas a partir dos dados do livro.

As curvas são geradas a partir dos parâmetros lidos nas figuras (amplitudes, instantes, períodos); as telas de
osciloscópio usam os parâmetros medidos nas coordenadas vetoriais do livro, arredondados à resolução da grade.
"""

import math

from esquemas import AZUL, Esquema, Grafico, osciloscopio

CINZA = "#d4d8dc"


def _fracao(d: Esquema, x, y, num, den, sufixo="", tam=15):
    """Fração empilhada (ex.: 2/3 π) centrada em x."""
    d.texto(x, y - 4, num, tam=tam)
    d.linha((x - 7, y), (x + 7, y), largura=1.3)
    d.texto(x, y + 15, den, tam=tam)
    if sufixo:
        d.texto(x + 10, y + 6, sufixo, ancora="start", tam=tam + 1, italico=True)


def _cota(d: Esquema, x1, x2, y, texto=None, ytexto=None, tam=15):
    """Cota horizontal com setas nas duas pontas e texto opcional."""
    d.seta((x1, y), (x2, y), cor="#24313c", largura=1.4, duas_pontas=True)
    if texto:
        d.texto((x1 + x2) / 2, ytexto if ytexto is not None else y - 6, texto, tam=tam)


def _cota_externa(d: Esquema, x1, x2, y, comprimento=24):
    """Cota estreita: setas vindas de fora apontando para as linhas de chamada (→| |←)."""
    d.seta((x1 - comprimento, y), (x1, y), cor="#24313c", largura=1.4)
    d.seta((x2 + comprimento, y), (x2, y), cor="#24313c", largura=1.4)


def fig_13_82() -> Esquema:
    """Problema 2: i (µA), senoide de pico 200 µA, zeros em 0, 2, 4, 6, 8 e 10 µs (2,5 ciclos)."""
    d = Esquema(600, 360, "Figura 13.82")
    g = Grafico(d, 110, 40, 400, 280, 0, 10, -200, 200)
    g.eixos("t (µs)", "i (µA)")
    g.senoide(200, 4, 0, 10, preencher=CINZA)
    for t in range(1, 11):
        g.marca_x(t)
    for t, dx in ((2, -9), (4, 9), (6, -9), (8, 9), (10, 0)):
        g.marca_x(t, str(t), dx=dx)
    o = g.px(0, 0)
    d.texto(o[0] - 12, o[1] + 22, "0", tam=15)
    g.marca_y(200, "200")
    g.marca_y(-200, "−200")
    return d


def fig_13_83() -> Esquema:
    """Problema 3: v (mV), onda quadrada de ±40 mV com transições a cada 1 ms entre 0 e 7 ms."""
    d = Esquema(600, 360, "Figura 13.83")
    g = Grafico(d, 120, 50, 380, 260, 0, 8, -40, 40)
    g.eixos("t (ms)", "v (mV)")
    pts = []
    for k in range(7):
        nivel = 40 if k % 2 == 0 else -40
        pts += [(k, nivel), (k + 1, nivel)]
        d.caminho(" ".join(f"{'M' if i == 0 else 'L'}{g.px(*p)[0]:.1f} {g.px(*p)[1]:.1f}"
                           for i, p in enumerate([(k, 0), (k, nivel), (k + 1, nivel), (k + 1, 0)])) + " Z",
                  cor="none", preenchimento=CINZA)
    pts.append((7, -40))
    g.curva(pts)
    for t in range(1, 8):
        g.marca_x(t, str(t), dx=10)
    o = g.px(0, 0)
    d.texto(o[0] - 12, o[1] + 22, "0", tam=15)
    g.marca_y(40, "40")
    g.marca_y(-40, "−40")
    return d


def fig_13_85() -> Esquema:
    """Problema 27: (a) v (mV), pico 6, f = 2 kHz, cruza o zero subindo 30° antes da origem;
    (b) i (mA), mínimo −20, f = 60 Hz, cruza o zero descendo 2π/3 antes da origem."""
    d = Esquema(560, 560, "Figura 13.85")
    # (a) — eixo horizontal em graus
    ga = Grafico(d, 130, 50, 330, 170, -60, 360, -7, 7)
    ga.eixos("ωt", "v (mV)")
    ga.senoide(6, 360, -30, 330, fase=math.radians(30), preencher=CINZA)
    pico = ga.px(60, 6)
    ga.marca_y(6, "6")
    d.linha(ga.px(0, 6), pico, largura=1.2, tracejado=True)
    d.texto(*ga.px(150, 6.2), "f = 2 kHz", ancora="start", tam=15)
    o = ga.px(0, 0)
    d.texto(o[0] + 10, o[1] + 22, "0", tam=15)
    x30 = ga.px(-30, 0)[0]
    d.linha((x30, o[1]), (x30, o[1] + 36), largura=1.2)
    _cota_externa(d, x30, o[0], o[1] + 30)
    d.texto((x30 + o[0]) / 2, o[1] + 56, "30°", tam=15)
    d.texto(*ga.px(150, -8.2), "(a)", tam=15)
    # (b) — eixo horizontal em radianos (convertidos para graus no desenho)
    gb = Grafico(d, 130, 330, 330, 170, -150, 280, -24, 24)
    gb.eixos("ωt", "i (mA)")
    gb.senoide(20, 360, -120, 240, fase=math.radians(120) + math.pi, preencher=CINZA)
    ob = gb.px(0, 0)
    d.texto(ob[0] + 10, ob[1] + 22, "0", tam=15)
    gb.marca_y(-20)
    d.texto(ob[0] + 10, gb.px(0, -20)[1] + 5, "−20", ancora="start", tam=15)
    x120 = gb.px(-120, 0)[0]
    d.linha((x120, ob[1] - 56), (x120, ob[1]), largura=1.2)
    _cota(d, x120, ob[0], ob[1] - 48)
    _fracao(d, (x120 + ob[0]) / 2 - 6, ob[1] - 70, "2", "3", "π")
    d.texto(*gb.px(115, 25), "f = 60 Hz", ancora="start", tam=15)
    d.texto(*gb.px(65, -31), "(b)", tam=15)
    return d


def fig_13_92() -> Esquema:
    """Problema 39: v (V) em degraus: 0 (0–5 ms), 6 (5–10), 3 (10–20), −3 (20–30); 1 ciclo = 0 a 30 ms."""
    d = Esquema(640, 380, "Figura 13.92")
    g = Grafico(d, 110, 50, 420, 230, -6, 42, -6, 8)
    g.eixos("t (ms)", "v (V)", x_eixo=0)
    pts = [(-5, -3), (0, -3), (0, 0), (5, 0), (5, 6), (10, 6), (10, 3), (20, 3), (20, -3), (30, -3), (30, 0),
           (35, 0), (35, 6), (40, 6)]
    for poly in ([(-5, 0), (-5, -3), (0, -3), (0, 0)], [(5, 0), (5, 6), (10, 6), (10, 0)],
                 [(10, 0), (10, 3), (20, 3), (20, 0)], [(20, 0), (20, -3), (30, -3), (30, 0)],
                 [(35, 0), (35, 6), (40, 6), (40, 0)]):
        d.caminho(" ".join(f"{'M' if i == 0 else 'L'}{g.px(*p)[0]:.1f} {g.px(*p)[1]:.1f}"
                           for i, p in enumerate(poly)) + " Z", cor="none", preenchimento=CINZA)
    g.curva(pts)
    g.guia((0, 6), (5, 6))
    g.guia((0, 3), (10, 3))
    g.guia((0, -3), (20, -3))
    g.marca_y(6, "6")
    g.marca_y(3, "3")
    g.marca_y(-3)
    d.texto(g.px(0, -3)[0] - 12, g.px(0, -3)[1] + 20, "−3", ancora="end", tam=15)
    for t, dx in ((5, 0), (10, 8), (20, 10), (30, -8), (35, 8)):
        g.marca_x(t, str(t), dx=dx)
    o = g.px(0, 0)
    d.texto(o[0] - 10, o[1] + 22, "0", tam=15)
    # cota de 1 ciclo (0 a 30 ms)
    y1 = g.px(0, -5.2)[1]
    d.linha(g.px(30, -3), (g.px(30, 0)[0], y1 + 8), largura=1.2)
    _cota(d, o[0], g.px(30, 0)[0], y1)
    d.texto((o[0] + g.px(30, 0)[0]) / 2, y1 + 22, "1 ciclo", tam=15)
    return d


def fig_13_96() -> Esquema:
    """Problema 43: v (V); rampa 4→12 V (5–10 ms), −8 V (10–15), rampa 12→4 V (15–20), −8 V (20–25); 1 ciclo de 5 a 25."""
    d = Esquema(620, 400, "Figura 13.96")
    g = Grafico(d, 110, 50, 400, 250, 3, 30, -10, 14)
    g.eixos("t (ms)", "v (V)", x_eixo=5)
    pts = [(5, 4), (10, 12), (10, -8), (15, -8), (15, 12), (20, 4), (20, -8), (25, -8), (25, 4)]
    for poly in ([(5, 0), (5, 4), (10, 12), (10, 0)], [(10, 0), (10, -8), (15, -8), (15, 0)],
                 [(15, 0), (15, 12), (20, 4), (20, 0)], [(20, 0), (20, -8), (25, -8), (25, 0)]):
        d.caminho(" ".join(f"{'M' if i == 0 else 'L'}{g.px(*p)[0]:.1f} {g.px(*p)[1]:.1f}"
                           for i, p in enumerate(poly)) + " Z", cor="none", preenchimento=CINZA)
    g.curva(pts)
    g.guia((5, 4), (25, 4))
    g.guia((5, -8), (10, -8))
    g.marca_y(12, "12", x_eixo=5)
    g.marca_y(4, "4", x_eixo=5)
    g.marca_y(-8, "−8", x_eixo=5)
    o = g.px(5, 0)
    d.texto(o[0] - 12, o[1] + 22, "5", tam=15)
    for t, dx in ((10, -14), (15, 14), (20, 14), (25, 14)):
        g.marca_x(t, str(t), dx=dx)
    y1 = g.px(0, -9.6)[1]
    x25 = g.px(25, 0)[0]
    d.linha((x25, g.px(25, -8)[1]), (x25, y1 + 8), largura=1.2)
    d.linha((o[0], g.px(5, -8)[1]), (o[0], y1 + 8), largura=1.2)
    _cota(d, o[0], x25, y1)
    d.texto((o[0] + x25) / 2, y1 + 22, "1 ciclo", tam=15)
    return d


def fig_13_103() -> Esquema:
    """Problema 52: duas telas (grade 10 × 8).
    (a) 20 mV/div, 10 µs/div: senoide entre +3 e −1 div (amplitude 2 div, nível médio +1 div), período 4 div.
    (b) 0,2 V/div, 50 µs/div: senoide entre 0 e −3 div (amplitude 1,5 div, nível médio −1,5 div), período 2 div."""
    d = Esquema(720, 380, "Figura 13.103")
    div = 30
    osciloscopio(d, 30, 26, div=div,
                 tracos=[lambda x: 1 + 2 * math.sin(2 * math.pi * x / 4)],
                 legenda=["Sensibilidade vertical = 20 mV/div.", "Sensibilidade horizontal = 10 µs/div.", "(a)"])
    osciloscopio(d, 390, 26, div=div,
                 tracos=[lambda x: -1.5 + 1.5 * math.sin(2 * math.pi * (x - 1) / 2)],
                 legenda=["Sensibilidade vertical = 0,2 V/div.", "Sensibilidade horizontal = 50 µs/div.", "(b)"])
    return d


FIGURAS = {"13.82": fig_13_82, "13.83": fig_13_83, "13.85": fig_13_85, "13.92": fig_13_92,
           "13.96": fig_13_96, "13.103": fig_13_103}
