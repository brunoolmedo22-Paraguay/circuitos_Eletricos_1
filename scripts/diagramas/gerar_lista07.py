"""Gera as figuras SVG próprias da Lista 07 em ``conteudo/pacotes/boylestad_12ed_lista_07/Figuras``.

    python scripts/diagramas/gerar_lista07.py            # grava no pacote
    python scripts/diagramas/gerar_lista07.py --saida DIR  # grava em outra pasta (usado nos testes)

Cada módulo ``lista07_capNN.py`` expõe ``FIGURAS = {"15.124": função, ...}``; o arquivo de saída é derivado do
número da figura do livro (``FIG_15_124.svg``), nunca do código do exercício.
"""

from __future__ import annotations

import argparse
import importlib
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
PACOTE = AQUI.parent.parent / "conteudo" / "pacotes" / "boylestad_12ed_lista_07" / "Figuras"
CAPITULOS = (11, 13, 14, 15, 16, 17, 18, 19)


def modulos() -> list[str]:
    """Módulos ``lista07_cap<NN>[sufixo].py`` (um capítulo pode ter mais de um módulo)."""
    return sorted(p.stem for p in AQUI.glob("lista07_cap*.py"))


def figuras(somente_modulo: str | None = None) -> dict[str, object]:
    todas: dict[str, object] = {}
    for nome in modulos():
        if somente_modulo and nome != somente_modulo:
            continue
        cap = int("".join(ch for ch in nome.removeprefix("lista07_cap") if ch.isdigit()))
        if cap not in CAPITULOS:
            raise SystemExit(f"Módulo {nome}: capítulo {cap} fora da Lista 07.")
        mod = importlib.import_module(nome)
        for num, fn in mod.FIGURAS.items():
            if not num.startswith(f"{cap}.") or num in todas:
                raise SystemExit(f"Figura {num} registrada no módulo errado ou em duplicidade.")
            todas[num] = fn
    return todas


def nome_arquivo(num: str) -> str:
    cap, n = num.split(".")
    return f"FIG_{cap}_{n}.svg"


def gerar(saida: Path, somente: list[str] | None = None, modulo: str | None = None) -> list[Path]:
    saida.mkdir(parents=True, exist_ok=True)
    feitos = []
    for num, fn in sorted(figuras(modulo).items(), key=lambda kv: tuple(map(int, kv[0].split(".")))):
        if somente and num not in somente:
            continue
        d = fn()
        if d.titulo != f"Figura {num}":
            raise SystemExit(f"Título inconsistente em {num}: {d.titulo!r}")
        destino = saida / nome_arquivo(num)
        destino.write_text(d.svg(), encoding="utf-8")
        feitos.append(destino)
    return feitos


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--saida", type=Path, default=PACOTE)
    ap.add_argument("--modulo", help="gera somente as figuras deste módulo (ex.: lista07_cap15a)")
    ap.add_argument("figuras", nargs="*", help="números das figuras (ex.: 15.124); vazio = todas")
    a = ap.parse_args()
    for f in gerar(a.saida, a.figuras or None, a.modulo):
        print(f)
