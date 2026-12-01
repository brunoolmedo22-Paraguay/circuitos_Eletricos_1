"""Biblioteca de diagramas esquemáticos em SVG (desenho técnico programático, sem imagens embutidas).

Usada para produzir as figuras próprias da Lista 07 a partir dos dados técnicos dos problemas do Boylestad,
12ª ed. Nada é copiado do livro: cada figura é descrita por coordenadas, componentes e rótulos.

Convenções visuais (iguais para todas as figuras):

* fundo branco, traço #24313c com 2,3 px (o mesmo dos SVGs já publicados na plataforma);
* resistor em zigue-zague, indutor com 4 espiras, capacitor de placas paralelas, fonte CA com senoide,
  fonte CC com placa longa no terminal positivo, fonte de corrente com seta interna, terra com 3 traços;
* correntes, polaridades de tensão e grandezas medidas em azul (#1769a0), como nos livros-texto;
* rótulos em Arial 16 px; subscritos e sobrescritos com a marcação ``X_{L1}``, ``X_L``, ``10^{-3}``;
  negrito (fasores) com ``**E**``.

Uso mínimo::

    d = Esquema(640, 300, "Figura 11.108")
    d.fio((80, 60), (560, 60))
    d.resistor((300, 60), (300, 240), rot=["R_1", "4 Ω"], lado="direita")
    svg = d.svg()

As coordenadas são em pixels (origem no canto superior esquerdo). Componentes são desenhados entre dois
pontos ``p1`` e ``p2`` (horizontal, vertical ou diagonal): o corpo fica centralizado e os terminais são
completados com fio até os pontos.
"""

from __future__ import annotations

import math
import re
from html import escape

TRACO = "#24313c"
AZUL = "#1769a0"
CAIXA = "#d6ecf7"
FONTE = "Arial, 'Liberation Sans', Helvetica, sans-serif"
LARGURA_TRACO = 2.3
TAM = 16

_MARK = re.compile(r"\*\*(.+?)\*\*|([_^])(\{([^}]*)\}|(.))")


def _num(v: float) -> str:
    s = f"{v:.2f}".rstrip("0").rstrip(".")
    return "0" if s == "-0" else s


def rich(texto: str) -> str:
    """Converte a marcação simples (``X_{L1}``, ``10^{-3}``, ``**E**``) em ``tspan`` do SVG."""
    out, pos = [], 0
    for m in _MARK.finditer(texto):
        out.append(escape(texto[pos:m.start()]))
        if m.group(1) is not None:
            out.append(f'<tspan font-weight="bold">{rich(m.group(1))}</tspan>')
        else:
            body = m.group(4) if m.group(4) is not None else m.group(5)
            shift = "4" if m.group(2) == "_" else "-7"  # dy positivo desce (subscrito)
            back = "-4" if m.group(2) == "_" else "7"
            out.append(f'<tspan dy="{shift}" font-size="72%">{escape(body)}</tspan><tspan dy="{back}">​</tspan>')
        pos = m.end()
    out.append(escape(texto[pos:]))
    return "".join(out)


def _unit(p1, p2):
    dx, dy = p2[0] - p1[0], p2[1] - p1[1]
    n = math.hypot(dx, dy) or 1.0
    return dx / n, dy / n, n


LADOS = {"acima": (0, -1), "abaixo": (0, 1), "esquerda": (-1, 0), "direita": (1, 0)}
DIRECOES = {"direita": 0, "baixo": 90, "esquerda": 180, "cima": 270}


class Esquema:
    """Uma figura SVG. Métodos de desenho devolvem ``self`` quando faz sentido encadear."""

    def __init__(self, largura: int, altura: int, titulo: str):
        self.w, self.h, self.titulo = int(largura), int(altura), titulo
        self.el: list[str] = []

    # ------------------------------------------------------------------ primitivas
    def _add(self, s: str) -> None:
        self.el.append(s)

    def linha(self, p1, p2, cor=TRACO, largura=LARGURA_TRACO, tracejado=False, seta=False):
        dash = ' stroke-dasharray="7 5"' if tracejado else ""
        mk = f' marker-end="url(#{"sa" if cor == AZUL else "sp"})"' if seta else ""
        self._add(f'<line x1="{_num(p1[0])}" y1="{_num(p1[1])}" x2="{_num(p2[0])}" y2="{_num(p2[1])}" '
                  f'stroke="{cor}" stroke-width="{largura}"{dash}{mk}/>')

    def fio(self, *pts, tracejado=False, cor=TRACO):
        """Fio poligonal pelos pontos dados."""
        d = " ".join(f"{'M' if i == 0 else 'L'}{_num(x)} {_num(y)}" for i, (x, y) in enumerate(pts))
        dash = ' stroke-dasharray="7 5"' if tracejado else ""
        self._add(f'<path d="{d}" stroke="{cor}"{dash}/>')

    def caminho(self, d: str, cor=TRACO, preenchimento="none", largura=None, tracejado=False):
        extra = f' stroke-width="{largura}"' if largura else ""
        extra += ' stroke-dasharray="7 5"' if tracejado else ""
        self._add(f'<path d="{d}" stroke="{cor}" fill="{preenchimento}"{extra}/>')

    def no(self, x, y):
        """Nó (junção) — ponto cheio."""
        self._add(f'<circle cx="{_num(x)}" cy="{_num(y)}" r="3.8" fill="{TRACO}" stroke="none"/>')

    def terminal(self, x, y, cor=TRACO):
        """Terminal aberto — pequeno círculo vazio."""
        self._add(f'<circle cx="{_num(x)}" cy="{_num(y)}" r="4.5" fill="white" stroke="{cor}"/>')

    def texto(self, x, y, s, ancora="middle", cor=TRACO, tam=TAM, italico=False, negrito=False):
        style = (' font-style="italic"' if italico else "") + (' font-weight="bold"' if negrito else "")
        self._add(f'<text x="{_num(x)}" y="{_num(y)}" text-anchor="{ancora}" fill="{cor}" stroke="none" '
                  f'font-size="{tam}"{style}>{rich(s)}</text>')

    def linhas_texto(self, x, y, linhas, ancora="middle", cor=TRACO, tam=TAM, entre=None):
        entre = entre or tam * 1.25
        for i, s in enumerate(linhas):
            self.texto(x, y + i * entre, s, ancora, cor, tam)

    def terra(self, x, y):
        """Referência de terra com a haste começando em (x, y)."""
        self.fio((x, y), (x, y + 12))
        self.linha((x - 14, y + 12), (x + 14, y + 12))
        self.linha((x - 9, y + 18), (x + 9, y + 18))
        self.linha((x - 4, y + 24), (x + 4, y + 24))

    # ------------------------------------------------------------------ rótulos de componentes
    def _rotulo(self, mx, my, rot, lado, dist, cor=TRACO):
        if not rot:
            return
        if isinstance(rot, str):
            rot = [rot]
        nx, ny = LADOS[lado] if isinstance(lado, str) else lado
        n = len(rot)
        step = TAM * 1.2
        if abs(nx) > abs(ny):  # à esquerda / à direita: bloco centrado verticalmente
            anc = "start" if nx > 0 else "end"
            y0 = my - (n - 1) * step / 2 + 5.5
            for i, s in enumerate(rot):
                self.texto(mx + nx * dist, y0 + i * step, s, anc, cor)
        else:  # acima / abaixo
            if ny < 0:
                y0 = my - dist - (n - 1) * step
            else:
                y0 = my + dist + 11
            for i, s in enumerate(rot):
                self.texto(mx + nx * dist, y0 + i * step, s, "middle", cor)

    def _corpo(self, p1, p2, comprimento, desenho, rot, lado, dist, oposto=None, dist_oposto=None):
        """Terminais até o corpo; ``desenho(g)`` recebe a função que emite elementos no sistema local."""
        ux, uy, n = _unit(p1, p2)
        mx, my = (p1[0] + p2[0]) / 2, (p1[1] + p2[1]) / 2
        a = (mx - ux * comprimento / 2, my - uy * comprimento / 2)
        b = (mx + ux * comprimento / 2, my + uy * comprimento / 2)
        self.fio(p1, a)
        self.fio(b, p2)
        ang = math.degrees(math.atan2(uy, ux))
        parts: list[str] = []
        desenho(parts, comprimento)
        self._add(f'<g transform="translate({_num(a[0])} {_num(a[1])}) rotate({_num(ang)})">{"".join(parts)}</g>')
        if lado is None:
            lado = "acima" if abs(ux) >= abs(uy) else "direita"
        self._rotulo(mx, my, rot, lado, dist)
        if oposto:  # rótulo do lado oposto (ex.: nome acima e valor abaixo)
            lx, ly = LADOS[lado] if isinstance(lado, str) else lado
            self._rotulo(mx, my, oposto, (-lx, -ly), dist_oposto or dist)
        return mx, my

    def resistor(self, p1, p2, rot=None, lado=None, dist=16, oposto=None):
        def g(parts, L):
            pts = [(0, 0)]
            k = 6
            for i in range(k):
                pts.append(((i + 0.5) * L / k, -7 if i % 2 == 0 else 7))
            pts.append((L, 0))
            parts.append('<path d="' + " ".join(f"{'M' if i == 0 else 'L'}{_num(x)} {_num(y)}"
                                                for i, (x, y) in enumerate(pts)) + f'" stroke="{TRACO}"/>')
        return self._corpo(p1, p2, 44, g, rot, lado, dist, oposto)

    def indutor(self, p1, p2, rot=None, lado=None, dist=16, espiras=4, oposto=None, nucleo=False, inverter=False):
        """Indutor; as espiras ficam à esquerda do sentido p1→p2 (acima, se horizontal da esquerda para a direita;
        à direita, se vertical de cima para baixo). ``inverter`` troca o lado. ``nucleo`` desenha os dois traços de
        núcleo ferromagnético do lado das espiras, como no livro."""
        sg = 1 if inverter else -1

        def g(parts, L):
            w = L / espiras
            sweep = 0 if inverter else 1
            d = "M0 0 " + " ".join(f"a {_num(w / 2)} {_num(w * 0.62)} 0 0 {sweep} {_num(w)} 0" for _ in range(espiras))
            parts.append(f'<path d="{d}" stroke="{TRACO}"/>')
            if nucleo:
                for off in (11.5, 15.5):
                    parts.append(f'<path d="M2 {_num(sg * off)} L{_num(L - 2)} {_num(sg * off)}" stroke="{TRACO}" '
                                 f'stroke-width="1.5"/>')
        if nucleo:  # afasta o rótulo do lado do núcleo
            ux, uy, _ = _unit(p1, p2)
            lado_nucleo = (uy * -sg, -ux * -sg)  # lado das espiras em coordenadas globais
            ln = LADOS[lado] if isinstance(lado, str) else (lado or ((0, -1) if abs(ux) >= abs(uy) else (1, 0)))
            if ln[0] * lado_nucleo[0] + ln[1] * lado_nucleo[1] > 0.5:
                return self._corpo(p1, p2, 12 * espiras, g, rot, lado, dist + 10, oposto, dist)
            return self._corpo(p1, p2, 12 * espiras, g, rot, lado, dist, oposto, dist + 10)
        return self._corpo(p1, p2, 12 * espiras, g, rot, lado, dist, oposto)

    def capacitor(self, p1, p2, rot=None, lado=None, dist=20, oposto=None):
        def g(parts, L):
            parts.append(f'<path d="M0 0 L{_num(L / 2 - 4)} 0 M{_num(L / 2 + 4)} 0 L{_num(L)} 0" stroke="{TRACO}"/>')
            for x in (L / 2 - 4, L / 2 + 4):
                parts.append(f'<path d="M{_num(x)} -14 L{_num(x)} 14" stroke="{TRACO}" stroke-width="2.6"/>')
        return self._corpo(p1, p2, 8, g, rot, lado, dist, oposto)

    def fonte_cc(self, p1, p2, rot=None, lado=None, dist=22, mais="p1", sinais=True):
        """Bateria: placa longa (positiva) do lado ``mais`` ('p1' ou 'p2')."""
        def g(parts, L):
            longa, curta = (0, 10) if mais == "p1" else (10, 0)
            parts.append(f'<path d="M{longa} -15 L{longa} 15" stroke="{TRACO}"/>')
            parts.append(f'<path d="M{curta} -8 L{curta} 8" stroke="{TRACO}" stroke-width="3.4"/>')
        mx, my = self._corpo(p1, p2, 10, g, rot, lado, dist)
        if sinais:
            self._sinais_fonte(p1, p2, mais, 16, 21)
        return mx, my

    def _sinais_fonte(self, p1, p2, mais, meia, afast, cor=TRACO, lado_sinais=None):
        ux, uy, _ = _unit(p1, p2)
        mx, my = (p1[0] + p2[0]) / 2, (p1[1] + p2[1]) / 2
        s = -1 if mais == "p1" else 1
        nx, ny = (-uy, ux)
        if lado_sinais is not None:
            nx, ny = LADOS[lado_sinais]
        elif abs(ux) < abs(uy):  # vertical: sinais à esquerda
            nx, ny = -1, 0
        else:  # horizontal: sinais acima
            nx, ny = 0, -1
        px, py = mx + ux * s * meia + nx * afast, my + uy * s * meia + ny * afast
        qx, qy = mx - ux * s * meia + nx * afast, my - uy * s * meia + ny * afast
        self.texto(px, py + 6, "+", cor=cor, tam=18)
        self.texto(qx, qy + 6, "−", cor=cor, tam=18)

    def fonte_ca(self, p1, p2, rot=None, lado=None, dist=30, mais="p1", sinais=True, lado_sinais=None):
        """Fonte senoidal (círculo com senoide); sinais de polaridade + / − junto aos terminais."""
        r = 19

        def g(parts, L):
            parts.append(f'<circle cx="{r}" cy="0" r="{r}" stroke="{TRACO}" fill="white"/>')
        mx, my = self._corpo(p1, p2, 2 * r, g, rot, lado, dist)
        # senoide sempre horizontal, independentemente da orientação
        self._add(f'<path d="M{_num(mx - 11)} {_num(my)} q 5.5 -13 11 0 q 5.5 13 11 0" stroke="{TRACO}"/>')
        if sinais:
            self._sinais_fonte(p1, p2, mais, 26, 14, lado_sinais=lado_sinais)
        return mx, my

    def fonte_corrente(self, p1, p2, rot=None, lado=None, dist=30, para="p2"):
        """Fonte de corrente ideal: seta interna apontando para ``para`` ('p1' ou 'p2')."""
        r = 19

        def g(parts, L):
            parts.append(f'<circle cx="{r}" cy="0" r="{r}" stroke="{TRACO}" fill="white"/>')
            x0, x1 = (r - 11, r + 11) if para == "p2" else (r + 11, r - 11)
            sgn = 1 if para == "p2" else -1
            parts.append(f'<path d="M{x0} 0 L{x1 - sgn * 5} 0" stroke="{TRACO}"/>')
            parts.append(f'<path d="M{x1} 0 L{x1 - sgn * 8} -5.5 L{x1 - sgn * 8} 5.5 Z" fill="{TRACO}" stroke="none"/>')
        return self._corpo(p1, p2, 2 * r, g, rot, lado, dist)

    def fonte_dependente(self, p1, p2, tipo="tensao", rot=None, lado=None, dist=30, mais="p1", para="p2"):
        """Fonte controlada (losango): ``tipo='tensao'`` com + / − ou ``'corrente'`` com seta."""
        r = 20

        def g(parts, L):
            parts.append(f'<path d="M0 0 L{r} -{r} L{2 * r} 0 L{r} {r} Z" stroke="{TRACO}" fill="white"/>')
            if tipo == "corrente":
                x0, x1 = (r - 10, r + 10) if para == "p2" else (r + 10, r - 10)
                sgn = 1 if para == "p2" else -1
                parts.append(f'<path d="M{x0} 0 L{x1 - sgn * 5} 0" stroke="{TRACO}"/>')
                parts.append(f'<path d="M{x1} 0 L{x1 - sgn * 7} -5 L{x1 - sgn * 7} 5 Z" fill="{TRACO}" stroke="none"/>')
        mx, my = self._corpo(p1, p2, 2 * r, g, rot, lado, dist)
        if tipo == "tensao":
            ux, uy, _ = _unit(p1, p2)
            s = -1 if mais == "p1" else 1
            self.texto(mx + ux * s * 9, my + uy * s * 9 + 6, "+", tam=15)
            self.texto(mx - ux * s * 9, my - uy * s * 9 + 6, "−", tam=15)
        return mx, my

    # ------------------------------------------------------------------ anotações
    def corrente(self, x, y, direcao, rotulo=None, lado=None, dist=14, comprimento=30, cor=AZUL):
        """Seta de corrente centrada em (x, y) apontando para 'direita'/'esquerda'/'cima'/'baixo' (ou ângulo)."""
        ang = math.radians(DIRECOES.get(direcao, direcao) if isinstance(direcao, str) else direcao)
        ux, uy = math.cos(ang), math.sin(ang)
        a = (x - ux * comprimento / 2, y - uy * comprimento / 2)
        b = (x + ux * comprimento / 2, y + uy * comprimento / 2)
        self.linha(a, (b[0] - ux * 6, b[1] - uy * 6), cor=cor, largura=2)
        self._ponta(b, ux, uy, cor)
        if rotulo:
            if lado is None:
                lado = "acima" if abs(ux) >= abs(uy) else "direita"
            self._rotulo(x, y, [rotulo], lado, dist, cor)

    def _ponta(self, b, ux, uy, cor):
        nx, ny = -uy, ux
        p = (b[0] - ux * 10 + nx * 5, b[1] - uy * 10 + ny * 5)
        q = (b[0] - ux * 10 - nx * 5, b[1] - uy * 10 - ny * 5)
        self._add(f'<path d="M{_num(b[0])} {_num(b[1])} L{_num(p[0])} {_num(p[1])} L{_num(q[0])} {_num(q[1])} Z" '
                  f'fill="{cor}" stroke="none"/>')

    def seta(self, p1, p2, cor=AZUL, largura=2, tracejado=False, duas_pontas=False):
        """Seta livre de p1 para p2 (ponta cheia)."""
        ux, uy, _ = _unit(p1, p2)
        a = (p1[0] + ux * 6, p1[1] + uy * 6) if duas_pontas else p1
        self.linha(a, (p2[0] - ux * 6, p2[1] - uy * 6), cor=cor, largura=largura, tracejado=tracejado)
        self._ponta(p2, ux, uy, cor)
        if duas_pontas:
            self._ponta(p1, -ux, -uy, cor)

    def tensao(self, mais, menos, rotulo=None, pos_rotulo=None, cor=AZUL, tam=18):
        """Polaridade de tensão: '+' em ``mais``, '−' em ``menos`` e o rótulo em ``pos_rotulo`` (ou no meio)."""
        self.texto(mais[0], mais[1] + 6, "+", cor=cor, tam=tam)
        self.texto(menos[0], menos[1] + 6, "−", cor=cor, tam=tam)
        if rotulo:
            px, py = pos_rotulo or ((mais[0] + menos[0]) / 2, (mais[1] + menos[1]) / 2)
            self.texto(px, py + 6, rotulo, cor=cor)

    def seta_impedancia(self, x, y, rotulo="Z_T", comprimento=34, cor=AZUL, rotulo_abaixo=False):
        """Seta curta apontando para a direita com o rótulo (Z_T, Y_T) — indica a impedância vista dos terminais."""
        self.seta((x, y), (x + comprimento, y), cor=cor)
        self.texto(x + comprimento / 2, y + (20 if rotulo_abaixo else -7), rotulo, cor=cor, negrito=True)

    def caixa(self, x, y, w, h, linhas=None, preenchimento=CAIXA, tam=TAM, cor_texto=TRACO):
        """Retângulo (carga, caixa desconhecida, bloco) com texto centralizado."""
        self._add(f'<rect x="{_num(x)}" y="{_num(y)}" width="{_num(w)}" height="{_num(h)}" fill="{preenchimento}" '
                  f'stroke="{TRACO}"/>')
        if linhas:
            if isinstance(linhas, str):
                linhas = [linhas]
            step = tam * 1.25
            y0 = y + h / 2 - (len(linhas) - 1) * step / 2 + tam * 0.35
            for i, s in enumerate(linhas):
                self.texto(x + w / 2, y0 + i * step, s, tam=tam, cor=cor_texto)

    def medidor(self, x, y, letra, r=17):
        """Instrumento (amperímetro, voltímetro): círculo com a letra."""
        self._add(f'<circle cx="{_num(x)}" cy="{_num(y)}" r="{r}" fill="white" stroke="{TRACO}"/>')
        self.texto(x, y + 6, letra, italico=True, tam=18)

    def svg(self) -> str:
        defs = (f'<defs><marker id="sa" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto">'
                f'<path d="M0 0 L8 4 L0 8Z" fill="{AZUL}"/></marker>'
                f'<marker id="sp" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto">'
                f'<path d="M0 0 L8 4 L0 8Z" fill="{TRACO}"/></marker></defs>')
        return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.w}" height="{self.h}" '
                f'viewBox="0 0 {self.w} {self.h}" role="img"><title>{escape(self.titulo)}</title>{defs}'
                f'<rect width="100%" height="100%" fill="white"/>'
                f'<g fill="none" stroke="{TRACO}" stroke-width="{LARGURA_TRACO}" stroke-linecap="round" '
                f'stroke-linejoin="round" font-family="{FONTE}">' + "".join(self.el) + "</g></svg>\n")


# ---------------------------------------------------------------------- gráficos e osciloscópio
class Grafico:
    """Sistema de eixos dentro de um ``Esquema``: converte valores (x, y) em pixels."""

    def __init__(self, d: Esquema, x, y, w, h, xmin, xmax, ymin, ymax):
        self.d, self.x, self.y, self.w, self.h = d, x, y, w, h
        self.xmin, self.xmax, self.ymin, self.ymax = xmin, xmax, ymin, ymax

    def px(self, xv, yv):
        return (self.x + (xv - self.xmin) / (self.xmax - self.xmin) * self.w,
                self.y + (self.ymax - yv) / (self.ymax - self.ymin) * self.h)

    def eixos(self, rotulo_x, rotulo_y, x_eixo=0.0, y_eixo=0.0, cor=TRACO):
        """Eixo horizontal em y = y_eixo e vertical em x = x_eixo, com setas e rótulos."""
        a = self.px(self.xmin, y_eixo)
        b = self.px(self.xmax, y_eixo)
        self.d.seta((a[0] - 6, a[1]), (b[0] + 16, b[1]), cor=cor, largura=1.8)
        c = self.px(x_eixo, self.ymin)
        e = self.px(x_eixo, self.ymax)
        self.d.seta((c[0], c[1] + 6), (e[0], e[1] - 16), cor=cor, largura=1.8)
        self.d.texto(b[0] + 22, b[1] + 5, rotulo_x, ancora="start")
        self.d.texto(e[0] + 8, e[1] - 10, rotulo_y, ancora="start")

    def marca_x(self, v, texto=None, y_eixo=0.0, abaixo=True, dx=0):
        p = self.px(v, y_eixo)
        self.d.linha((p[0], p[1] - 5), (p[0], p[1] + 5), largura=1.6)
        if texto is not None:
            self.d.texto(p[0] + dx, p[1] + (22 if abaixo else -10), texto, tam=15)

    def marca_y(self, v, texto=None, x_eixo=0.0, dx=-10):
        p = self.px(x_eixo, v)
        self.d.linha((p[0] - 5, p[1]), (p[0] + 5, p[1]), largura=1.6)
        if texto is not None:
            self.d.texto(p[0] + dx, p[1] + 5, texto, ancora="end", tam=15)

    def guia(self, p1v, p2v):
        """Linha tracejada de referência entre dois pontos dados em valores."""
        self.d.linha(self.px(*p1v), self.px(*p2v), largura=1.2, tracejado=True)

    def curva(self, pontos, cor=AZUL, largura=2.6, preencher=None, y_base=0.0):
        """Polilinha por pontos (valores). ``preencher`` pinta a área até ``y_base``."""
        pts = [self.px(*p) for p in pontos]
        d = " ".join(f"{'M' if i == 0 else 'L'}{_num(x)} {_num(y)}" for i, (x, y) in enumerate(pts))
        if preencher:
            b0 = self.px(pontos[0][0], y_base)
            b1 = self.px(pontos[-1][0], y_base)
            self.d.caminho(d + f" L{_num(b1[0])} {_num(b1[1])} L{_num(b0[0])} {_num(b0[1])} Z", cor="none",
                           preenchimento=preencher)
        self.d.caminho(d, cor=cor, largura=largura)

    def senoide(self, amp, periodo, x0, x1, fase=0.0, offset=0.0, passos=240, **kw):
        """y = offset + amp·sen(2π(x − x0_fase)/periodo + fase), amostrada entre x0 e x1 (fase em rad)."""
        pts = []
        for i in range(passos + 1):
            xv = x0 + (x1 - x0) * i / passos
            pts.append((xv, offset + amp * math.sin(2 * math.pi * xv / periodo + fase)))
        self.curva(pts, **kw)


def osciloscopio(d: Esquema, x, y, div=34, colunas=10, linhas=8, tracos=(), rotulos=(), legenda=()):
    """Tela de osciloscópio com grade ``colunas`` × ``linhas`` divisões de ``div`` px.

    ``tracos``: lista de funções f(xdiv) -> ydiv (divisões a partir do centro, positivo para cima), com
    xdiv de 0 a ``colunas`` medido a partir da borda esquerda. ``rotulos``: (xdiv, ydiv, texto) em divisões.
    ``legenda``: linhas de texto abaixo da tela (sensibilidades).
    """
    W, H = colunas * div, linhas * div
    d._add(f'<rect x="{_num(x - 8)}" y="{_num(y - 8)}" width="{_num(W + 16)}" height="{_num(H + 16)}" rx="12" '
           f'fill="#fbf3df" stroke="{TRACO}"/>')
    for i in range(colunas + 1):
        d.linha((x + i * div, y), (x + i * div, y + H), cor="#9c8a68", largura=1.2)
    for j in range(linhas + 1):
        d.linha((x, y + j * div), (x + W, y + j * div), cor="#9c8a68", largura=1.2)
    cx, cy = x + W / 2, y + H / 2
    d.linha((cx, y), (cx, y + H), cor="#4f4636", largura=1.6)
    d.linha((x, cy), (x + W, cy), cor="#4f4636", largura=1.6)
    for i in range(colunas * 5 + 1):  # subdivisões nos eixos centrais
        xx = x + i * div / 5
        d.linha((xx, cy - 4), (xx, cy + 4), cor="#6d6250", largura=1)
    for j in range(linhas * 5 + 1):
        yy = y + j * div / 5
        d.linha((cx - 4, yy), (cx + 4, yy), cor="#6d6250", largura=1)
    for f in tracos:
        pts = []
        n = 600
        for k in range(n + 1):
            xd = colunas * k / n
            yd = f(xd)
            if yd is None:
                continue
            pts.append((x + xd * div, cy - yd * div))
        dd = " ".join(f"{'M' if i == 0 else 'L'}{_num(px)} {_num(py)}" for i, (px, py) in enumerate(pts))
        d.caminho(dd, cor=AZUL, largura=2.6)
    for xd, yd, s in rotulos:
        d.texto(x + xd * div, cy - yd * div, s, cor=AZUL, italico=True)
    for i, s in enumerate(legenda):
        d.texto(cx, y + H + 34 + i * 20, s, tam=15)
