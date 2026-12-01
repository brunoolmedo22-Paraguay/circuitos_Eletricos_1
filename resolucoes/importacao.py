"""Importação automática de pacotes de Exercícios Propostos com figuras.

Um *pacote* é uma pasta versionada no repositório, em ``conteudo/pacotes/``,
contendo o arquivo de fichas preparado pelo docente (mesmos campos do
formulário “Novo exercício”), as figuras em PNG e um índice que relaciona cada
figura aos problemas que a utilizam.

Garantias:

* **Fidelidade:** os campos são lidos do arquivo do docente sem reescrita. A
  única adaptação é a linha “Arquivo de apoio da figura … publicar ou anexar”
  dos Materiais de apoio, uma instrução ao docente que a própria importação
  cumpre (a figura passa a ser exibida no exercício).
* **Vínculo exato:** a figura vem do nome de arquivo citado na ficha e é
  conferida contra o índice (lista + número do problema). Nada é deduzido da
  numeração sequencial. Uma figura pode servir a vários exercícios.
* **Idempotência:** cada pacote é aplicado uma única vez por versão (marcador
  no banco). Repetir a operação ou reiniciar a aplicação não duplica nada.
* **Sem sobrescrever o professor:** se o código já existir, o exercício
  cadastrado é mantido; a figura só é anexada se for o mesmo exercício (mesmo
  título) e ele ainda não tiver figuras.

Pacotes com vários capítulos (Lista 07) trazem também o manifesto do docente
(código, capítulo, seção e problema) e um índice de referências de figuras por
capítulo. Cada ficha é conferida contra esses dois arquivos; códigos marcados
como pendentes no manifesto ficam reservados e nunca são cadastrados. Quando a
publicação dos recortes do livro não está autorizada, a figura é um esquema
próprio em SVG (``Figuras/FIG_<cap>_<num>.svg``), desenhado a partir dos dados
técnicos do livro; a versão do pacote considera também os arquivos gráficos.

Ao reaplicar uma versão nova sobre exercícios já cadastrados, a importação só
complementa: vincula a figura que falta, atualiza a frase de referência que dizia
que a figura não estava disponível e as dimensões das figuras do próprio pacote.
Nunca recria exercícios excluídos pela administração (apenas “Importar ausentes”
faz isso), nunca reativa, nunca sobrescreve campos nem figuras do docente.
"""

from __future__ import annotations

import csv
import hashlib
import json
import logging
import re
from dataclasses import dataclass, field
from pathlib import Path

import sqlalchemy as sa

from . import constants as C
from . import db
from .errors import ValidationError
from .services.common import User, audit, require_admin
from .services.exercises import CONTENT_ROOT, FIG_PACOTE
from .validators import normalize_exercise_code

log = logging.getLogger(__name__)

PACKS = [
    {
        "id": "boylestad_12ed_cap8_listas_03_04",
        "nome": "Boylestad, 12ª ed., cap. 8 — Listas 03 e 04",
        "fichas": "Lista_03_04_Carga_Plataforma.txt",
        "indice": "Figuras/INDICE_FIGURAS.txt",
        "figuras": "Figuras",
        "esperado": {"03": 27, "04": 22},
        "somente_ab": {"04": [57, 58, 59, 60]},
    },
    {
        "id": "boylestad_12ed_cap8_listas_03_04",
        "nome": "Boylestad, 12ª ed., cap. 8 — Adicional (15 fichas)",
        "fichas": "Adicional_15_Carga_Plataforma.txt",
        "figuras": "Figuras",
        "esperado": {"AD": 15},
        "indice_auto": True,
        "marcador": "boylestad_12ed_cap8_adicional",
    },
    {
        "id": "boylestad_12ed_lista_07",
        "nome": "Boylestad, 12ª ed., caps. 11 e 13 a 19 — Lista 07",
        "fichas": "Lista_07_Carga_Plataforma.txt",
        "figuras": "Figuras",
        "esperado": {"07": 103},
        # Conferência cruzada com o manifesto do docente e com o índice de figuras do livro.
        "manifesto": "manifesto_lista07.csv",
        "referencias": "REFERENCIAS_FIGURAS.txt",
        "por_capitulo": {11: 3, 13: 12, 14: 25, 15: 21, 16: 14, 17: 8, 18: 11, 19: 9},
        # Código reservado: ocorrência repetida (cap. 14, problema 1) e incompatível com a Seção 14.3.
        "reservados": {"7.18": "Capítulo 14, problema 1: repetido e incompatível com a Seção 14.3 "
                               "(pendente de esclarecimento do docente)."},
        # Figuras: esquemas próprios em SVG (sem recortes do livro), obrigatórios para todo problema com figura.
        "figuras_opcionais": False,
        "extensao_figuras": ".svg",
        "versao_inclui_figuras": True,
        "legenda": "Esquema próprio a partir de Boylestad, 12ª ed., cap. {cap}, p. {pag}",
        # Inconsistências do próprio livro, reproduzidas fielmente e sinalizadas na legenda da figura.
        "notas_figuras": {
            "Figura 16.47": "Nota: no livro, o elemento rotulado R₂ = 1,2 kΩ está desenhado com o símbolo de "
                            "indutor; o esquema reproduz o original.",
        },
    },
]

FIELDS = [
    ("code", "Código *"),
    ("title", "Título *"),
    ("unit", "Unidade ou tema *"),
    ("topics", "Temas e conceitos (separados por vírgula)"),
    ("statement", "Enunciado *"),
    ("description", "Descrição complementar"),
    ("support_material", "Materiais de apoio (links, referências)"),
    ("available", "Disponível para entregas"),
]
_HEADER = re.compile(
    r"^=+\n((?:LISTA (?P<lista>\d+)|ADICIONAL) \| EXERCÍCIO (?P<seq>\d+) DE (?P<total>\d+) \| "
    r"BOYLESTAD: (?:CAPÍTULO (?P<cap>\d+), )?PROBLEMA (?P<prob>\d+))\n=+\n", re.M
)
_FIG_FILE = re.compile(r"Arquivo de apoio da figura:\s*(FIG_[\w.]+?\.(?:png|svg))")
_FIG_NUM = re.compile(r"Figura (\d+\.\d+)")
_FIG_ANY = re.compile(r"Figura \d+\.\d+")
_REF_FIG = re.compile(r"^Figura (\d+)\.(\d+) — p\. (\d+) — Capítulo (\d+): ([\d;\s]+)$")
_REF_SEM = re.compile(r"^Sem figura — Capítulo (\d+): ([\d;\s]+)$")
_INSTRUCAO = re.compile(r"Arquivo de apoio da figura:\s*(FIG_[\w.]+?\.(?:png|svg))\s*\([^)]*\)\.?")
# Frase das fichas da primeira versão da Lista 07 (sem figuras). Ao vincular a figura, só ela é substituída.
FRASE_SEM_FIGURA = ("A {label} não é reproduzida nesta plataforma: consulte-a no exemplar indicado "
                    "(a publicação do recorte do livro depende de autorização).")


@dataclass
class Ficha:
    lista: str
    seq: int
    total_lista: int
    problema: int
    code: str
    title: str
    unit: str
    topics: str
    statement: str
    description: str
    support_material: str
    available: bool
    figure_file: str
    figure_label: str
    figure_page: str
    capitulo: int = 8  # cabeçalhos sem capítulo (Listas 03/04 e Adicional) são do capítulo 8


@dataclass
class Pack:
    id: str
    nome: str
    root: Path
    version: str
    fichas: list[Ficha]
    # (lista, problema) → arquivo; nos pacotes com manifesto, (lista, capítulo, problema) → "Figura c.n" ou "".
    indice: dict[tuple, str]
    figuras_indice: dict[str, str]       # arquivo (ou "Figura c.n") → página
    problems: list[str] = field(default_factory=list)
    spec: dict = field(default_factory=dict)


# --------------------------------------------------------------------------- #
# Leitura
# --------------------------------------------------------------------------- #
def _split_fields(body: str) -> dict[str, str]:
    positions = []
    for key, label in FIELDS:
        m = re.search(r"^" + re.escape(label) + r"[ \t]*$", body, re.M)
        if m is None:
            raise ValidationError(f"Campo ausente: {label}")
        positions.append((m.start(), m.end(), key))
    positions.sort()
    out = {}
    for i, (start, end, key) in enumerate(positions):
        stop = positions[i + 1][0] if i + 1 < len(positions) else len(body)
        out[key] = body[end:stop].strip()
    return out


def parse_fichas(text: str) -> list[Ficha]:
    text = text.lstrip("\ufeff").replace("\r\n", "\n")
    heads = list(_HEADER.finditer(text))
    fichas = []
    for i, h in enumerate(heads):
        end = heads[i + 1].start() if i + 1 < len(heads) else len(text)
        body = text[h.end():end]
        # Remove cabeçalhos de seção (### LISTA 04 ###) que precedem o próximo bloco.
        body = re.split(r"\n#{10,}\n", body)[0]
        f = _split_fields(body)
        mats = f["support_material"]
        mfile = _FIG_FILE.search(mats)
        mnum = _FIG_NUM.search(mats)
        page = re.search(r"p\. (\d+) \(figura\)", mats) or re.search(r"Figura \d+\.\d+, p\. (\d+)", mats)
        fichas.append(
            Ficha(
                lista=f"{int(h['lista']):02d}" if h["lista"] else "AD", seq=int(h["seq"]), total_lista=int(h["total"]),
                problema=int(h["prob"]), code=f["code"], title=f["title"], unit=f["unit"], topics=f["topics"],
                statement=f["statement"], description=f["description"],
                support_material=_INSTRUCAO.sub(
                    r"Figura do circuito: \1 — exibida junto ao enunciado nesta plataforma.", mats
                ).strip(),
                available=f["available"].strip().lower() in {"sim", "s", "yes"},
                figure_file=(mfile.group(1) if mfile else
                             (f"FIG_{mnum.group(1).replace('.', '_')}.{'svg' if mnum.group(1) in {'8.97', '8.99', '8.101', '8.103', '8.104', '8.105', '8.106', '8.110'} else 'png'}"
                              if not h["lista"] and mnum else "")),
                figure_label=f"Figura {mnum.group(1)}" if mnum else "",
                figure_page=page.group(1) if page else "",
                capitulo=int(h["cap"]) if h["cap"] else 8,
            )
        )
    return fichas


def parse_indice(text: str) -> tuple[dict[tuple[str, int], str], dict[str, str]]:
    """Linhas no formato ``FIG_8_113.png — Figura 8.113; p. 279; Lista 03: 17; 34, Lista 04: 22``."""
    mapping: dict[tuple[str, int], str] = {}
    pages: dict[str, str] = {}
    for line in text.lstrip("\ufeff").splitlines():
        m = re.match(r"^(FIG_[\w.]+?\.png)\s+—\s+Figura [\d.]+;\s*p\.\s*(\d+);\s*(.+)$", line.strip())
        if not m:
            continue
        fname, page, rest = m.groups()
        pages[fname] = page
        for part in re.finditer(r"Lista (\d+):\s*([\d;\s]+)", rest):
            for num in re.findall(r"\d+", part.group(2)):
                key = (f"{int(part.group(1)):02d}", int(num))
                if key in mapping and mapping[key] != fname:
                    raise ValidationError(f"Índice ambíguo para Lista {key[0]}, problema {key[1]}.")
                mapping[key] = fname
    return mapping, pages


def parse_referencias(text: str, lista: str) -> tuple[dict[tuple[str, int, int], str], dict[str, str]]:
    """Índice por capítulo: ``Figura 15.124 — p. 583 — Capítulo 15: 5`` ou ``Sem figura — Capítulo 13: 11; 14``.

    Devolve (lista, capítulo, problema) → "Figura c.n" (ou "" se o problema não tem figura) e figura → página.
    """
    mapping: dict[tuple[str, int, int], str] = {}
    pages: dict[str, str] = {}
    for line in text.lstrip("﻿").splitlines():
        line = line.strip()
        if m := _REF_FIG.match(line):
            fcap, fnum, page, cap, nums = m.groups()
            if fcap != cap:
                raise ValidationError(f"Índice de figuras: Figura {fcap}.{fnum} listada no capítulo {cap}.")
            label = f"Figura {fcap}.{fnum}"
            pages[label] = page
        elif m := _REF_SEM.match(line):
            cap, nums = m.groups()
            label = ""
        else:
            continue
        for num in re.findall(r"\d+", nums):
            key = (lista, int(cap), int(num))
            if key in mapping:
                raise ValidationError(f"Índice de figuras ambíguo: capítulo {cap}, problema {num}.")
            mapping[key] = label
    return mapping, pages


def load_pack(spec: dict, root: Path | None = None) -> Pack:
    base = (root or CONTENT_ROOT) / spec["id"]
    raw = (base / spec["fichas"]).read_bytes()
    fichas = parse_fichas(raw.decode("utf-8-sig"))
    if spec.get("referencias"):
        indice, pages = parse_referencias((base / spec["referencias"]).read_text(encoding="utf-8-sig"),
                                          next(iter(spec["esperado"])))
    else:
        indice, pages = (parse_indice((base / spec["indice"]).read_text(encoding="utf-8-sig"))
                         if not spec.get("indice_auto") else
                         ({(f.lista, f.problema): f.figure_file for f in fichas},
                          {f.figure_file: f.figure_page for f in fichas}))
    pack = Pack(id=spec.get("marcador", spec["id"]), nome=spec["nome"], root=base, version=pack_version(spec, base, raw),
                fichas=fichas, indice=indice, figuras_indice=pages, spec=spec)
    pack.problems = validate_pack(pack, spec)
    return pack


def pack_version(spec: dict, base: Path, raw: bytes) -> str:
    """Hash das fichas; se ``versao_inclui_figuras``, também do índice e de cada arquivo gráfico (nome + conteúdo)."""
    h = hashlib.sha256(raw)
    if spec.get("versao_inclui_figuras"):
        for extra in (spec.get("referencias"), spec.get("manifesto")):
            if extra and (base / extra).is_file():
                h.update(b"\0" + extra.encode() + b"\0" + (base / extra).read_bytes())
        pasta = base / spec["figuras"]
        if pasta.is_dir():
            for arq in sorted(pasta.iterdir()):
                if arq.is_file():
                    h.update(b"\0" + arq.name.encode() + b"\0" + arq.read_bytes())
    return h.hexdigest()[:16]


def svg_problems(path: Path, label: str) -> list[str]:
    """Esquema próprio: SVG bem formado, dimensões inteiras, sem imagem embutida nem referência externa."""
    import xml.etree.ElementTree as ET

    probs: list[str] = []
    data = path.read_bytes()
    if not data.lstrip().startswith(b"<svg"):
        probs.append(f"{path.name}: não começa com <svg (a interface depende disso para exibir).")
    try:
        root = ET.fromstring(data)
    except ET.ParseError as exc:
        return probs + [f"{path.name}: XML inválido ({exc})."]
    if not root.tag.endswith("svg"):
        probs.append(f"{path.name}: raiz não é <svg>.")
    for attr in ("width", "height"):
        if not str(root.attrib.get(attr, "")).isdigit() or int(root.attrib[attr]) <= 0:
            probs.append(f"{path.name}: atributo {attr} deve ser inteiro positivo.")
    tags = {el.tag.split("}")[-1] for el in root.iter()}
    if tags & {"image", "foreignObject", "script"}:
        probs.append(f"{path.name}: contém {sorted(tags & {'image', 'foreignObject', 'script'})} (só desenho vetorial).")
    if re.search(rb"(xlink:)?href\s*=\s*[\"'](?!#)", data):
        probs.append(f"{path.name}: contém referência externa.")
    title = next((el.text for el in root.iter() if el.tag.split("}")[-1] == "title"), None)
    if label and title != label:
        probs.append(f"{path.name}: título “{title}” difere de “{label}”.")
    return probs


def validate_pack(pack: Pack, spec: dict) -> list[str]:
    """Confere o pacote inteiro. Lista vazia = pacote íntegro."""
    probs: list[str] = []
    counts: dict[str, int] = {}
    seen: set[str] = set()
    multi = bool(spec.get("manifesto"))  # pacote com vários capítulos, conferido contra o manifesto
    for f in pack.fichas:
        counts[f.lista] = counts.get(f.lista, 0) + 1
        where = f"Lista {f.lista}, ficha {f.seq:02d} ({f'cap. {f.capitulo}, ' if multi else ''}problema {f.problema})"
        try:
            code = normalize_exercise_code(f.code)
        except ValidationError:
            probs.append(f"{where}: código inválido '{f.code}'.")
            continue
        if code in seen:
            probs.append(f"{where}: código duplicado {code}.")
        seen.add(code)
        if not code.startswith("a." if f.lista == "AD" else f"{int(f.lista)}."):
            probs.append(f"{where}: código {code} não pertence à lista.")
        for attr in ("title", "unit", "statement"):
            if not getattr(f, attr).strip():
                probs.append(f"{where}: campo obrigatório vazio ({attr}).")
        if f"problema {f.problema}" not in f.title:
            probs.append(f"{where}: o título não cita o problema original.")
        if multi:
            probs += _validate_figure_ref(pack, spec, f, where)
        else:
            if not f.figure_file:
                probs.append(f"{where}: ficha sem arquivo de figura.")
            elif not (pack.root / spec["figuras"] / f.figure_file).is_file():
                probs.append(f"{where}: figura {f.figure_file} ausente no pacote.")
            expected = pack.indice.get((f.lista, f.problema))
            if expected != f.figure_file:
                probs.append(f"{where}: ficha cita {f.figure_file}, índice indica {expected}.")
        if f.figure_label and f.figure_label not in f.statement and f.figure_label not in f.description:
            probs.append(f"{where}: enunciado não menciona {f.figure_label}.")
        if "Boylestad" not in f.support_material.replace("BOYLESTAD", "Boylestad") or "12. ed" not in f.support_material:
            probs.append(f"{where}: referência bibliográfica incompleta.")
        if f.problema in spec.get("somente_ab", {}).get(f.lista, []):
            items = re.findall(r"^([a-z])\)", f.statement, re.M)
            if items != ["a", "b"]:
                probs.append(f"{where}: deve conter somente os itens a) e b) (encontrado: {items}).")
    for lista, n in spec["esperado"].items():
        if counts.get(lista, 0) != n:
            probs.append(f"Lista {lista}: esperadas {n} fichas, encontradas {counts.get(lista, 0)}.")
    if multi:
        probs += _validate_manifest(pack, spec)
    else:
        unused = set(pack.figuras_indice) - {f.figure_file for f in pack.fichas}
        if unused:
            probs.append(f"Figuras do índice sem ficha: {sorted(unused)}")
    return probs


def _validate_figure_ref(pack: Pack, spec: dict, f: Ficha, where: str) -> list[str]:
    """Pacote por capítulo: a figura citada no enunciado e nos materiais é a do índice para (capítulo, problema).

    O número da figura nunca é deduzido do número do problema. Arquivo de imagem só é exigido se a ficha o citar
    (recorte autorizado); sem ele, os materiais de apoio trazem a referência exata ao exemplar.
    """
    probs: list[str] = []
    key = (f.lista, f.capitulo, f.problema)
    if key not in pack.indice:
        return [f"{where}: problema ausente do índice de figuras."]
    label = pack.indice[key]
    cited = set(_FIG_ANY.findall(f.statement))
    if cited != ({label} if label else set()):
        probs.append(f"{where}: enunciado cita {sorted(cited) or 'nenhuma figura'}, índice indica {label or 'sem figura'}.")
    if label:
        if f.figure_label != label:
            probs.append(f"{where}: materiais de apoio citam {f.figure_label or 'nenhuma figura'}, índice indica {label}.")
        if f"{label}, p. {pack.figuras_indice[label]}" not in f.support_material:
            probs.append(f"{where}: materiais de apoio sem a página da {label} (p. {pack.figuras_indice[label]}).")
    elif _FIG_ANY.search(f.support_material):
        probs.append(f"{where}: materiais de apoio citam figura, mas o problema não tem figura no livro.")
    if f.figure_file:
        # O nome do arquivo deriva da figura validada no índice (capítulo + número), nunca do código do exercício.
        stem = label.replace("Figura ", "FIG_").replace(".", "_") if label else ""
        ext = spec.get("extensao_figuras")
        validos = {stem + ext} if ext else {stem + ".png", stem + ".svg"}
        if not stem or f.figure_file not in validos:
            probs.append(f"{where}: arquivo {f.figure_file} não corresponde à {label or 'ausência de figura'} "
                         f"(esperado {' ou '.join(sorted(validos)) or 'nenhum'}).")
        elif not (pack.root / spec["figuras"] / f.figure_file).is_file():
            probs.append(f"{where}: figura {f.figure_file} ausente no pacote.")
        elif f.figure_file.endswith(".svg"):
            probs += [f"{where}: {p}" for p in svg_problems(pack.root / spec["figuras"] / f.figure_file, label)]
        if f"Arquivo de apoio da figura: {f.figure_file}" not in f.support_material:
            probs.append(f"{where}: materiais de apoio não citam o arquivo {f.figure_file}.")
        if FRASE_SEM_FIGURA.format(label=label) in f.support_material:
            probs.append(f"{where}: materiais de apoio ainda dizem que a {label} não está disponível.")
    elif not spec.get("figuras_opcionais") and label:
        probs.append(f"{where}: ficha sem arquivo de figura.")
    return probs


def _validate_manifest(pack: Pack, spec: dict) -> list[str]:
    """Confere as fichas contra o manifesto do docente: códigos, capítulos, seções, problemas e reservas."""
    probs: list[str] = []
    rows = list(csv.DictReader((pack.root / spec["manifesto"]).read_text(encoding="utf-8-sig").splitlines()))
    reserved = {normalize_exercise_code(c) for c in spec.get("reservados", {})}
    manifest: dict[str, dict] = {}
    for r in rows:
        try:
            code = normalize_exercise_code(r["codigo_proposto"])
        except ValidationError:
            probs.append(f"Manifesto: código inválido '{r['codigo_proposto']}'.")
            continue
        if code in manifest:
            probs.append(f"Manifesto: código duplicado {code}.")
        manifest[code] = r
    fichas: dict[str, Ficha] = {}
    for f in pack.fichas:
        try:
            fichas.setdefault(normalize_exercise_code(f.code), f)
        except ValidationError:
            pass  # já relatado em validate_pack
    for code in sorted(reserved):
        r = manifest.get(code)
        if r is None:
            probs.append(f"Código reservado {code} ausente do manifesto.")
        elif not r["status"].strip().upper().startswith("PENDENTE"):
            probs.append(f"Código reservado {code} não está marcado como PENDENTE no manifesto.")
    for code, r in manifest.items():
        f = fichas.get(code)
        if code in reserved:
            if f is not None:
                probs.append(f"{code}: código reservado (pendente) não pode ser cadastrado.")
            continue
        if f is None:
            probs.append(f"{code}: item do manifesto sem ficha.")
            continue
        where = f"{code} (cap. {f.capitulo}, problema {f.problema})"
        if (f.capitulo, f.problema) != (int(r["capitulo"]), int(r["problema_boylestad"])):
            probs.append(f"{where}: manifesto indica capítulo {r['capitulo']}, problema {r['problema_boylestad']}.")
        sec = r["secao"].strip()
        sec_ref = f"Seções {sec}" if " a " in sec else f"Seção {sec}"
        if not f.unit.startswith(f"{sec_ref} — "):
            probs.append(f"{where}: unidade '{f.unit}' não corresponde à seção {sec} do manifesto.")
        if f"Capítulo {f.capitulo}, {sec_ref}, Problema {f.problema}" not in f.support_material:
            probs.append(f"{where}: referência sem capítulo, seção e problema conferidos.")
        if f"(Boylestad, cap. {f.capitulo}, problema {f.problema})" not in f.title:
            probs.append(f"{where}: o título não cita capítulo e problema originais.")
    for code in fichas:
        if code not in manifest:
            probs.append(f"{code}: ficha fora do manifesto.")
    pairs: dict[tuple[int, int], list[str]] = {}
    for f in pack.fichas:
        pairs.setdefault((f.capitulo, f.problema), []).append(f.code)
    for (cap, prob), codes in sorted(pairs.items()):
        if len(codes) > 1:
            probs.append(f"Capítulo {cap}, problema {prob} cadastrado mais de uma vez: {codes}.")
    per_cap: dict[int, int] = {}
    for f in pack.fichas:
        per_cap[f.capitulo] = per_cap.get(f.capitulo, 0) + 1
    if spec.get("por_capitulo") and per_cap != spec["por_capitulo"]:
        probs.append(f"Fichas por capítulo {dict(sorted(per_cap.items()))}, esperado {spec['por_capitulo']}.")
    unused = {k for k in pack.indice if (k[1], k[2]) not in pairs}
    if unused:
        probs.append(f"Índice de figuras com problemas sem ficha: {sorted(unused)}")
    # Arquivos gráficos: nenhum ausente (verificado por ficha) e nenhum excedente ou fora do padrão.
    pasta = pack.root / spec["figuras"]
    citados = {f.figure_file for f in pack.fichas if f.figure_file}
    if pasta.is_dir():
        extras = sorted(a.name for a in pasta.iterdir() if a.is_file() and a.name not in citados)
        if extras:
            probs.append(f"Arquivos em {spec['figuras']}/ sem ficha correspondente: {extras}")
    if not spec.get("figuras_opcionais"):
        rotulos = {v for v in pack.indice.values() if v}
        com_arquivo = {f.figure_label for f in pack.fichas if f.figure_file}
        if rotulos - com_arquivo:
            probs.append(f"Figuras do índice sem arquivo: {sorted(rotulos - com_arquivo)}")
    return probs


# --------------------------------------------------------------------------- #
# Aplicação no banco
# --------------------------------------------------------------------------- #
def spec_path(pack: Pack) -> str:
    return pack.root.name


def _marker_key(pack_id: str) -> str:
    return f"_pacote:{pack_id}"


def pack_status(platform, pack_id: str) -> dict | None:
    with platform.engine.connect() as conn:
        row = conn.execute(sa.select(db.app_settings.c.value_json)
                           .where(db.app_settings.c.key == _marker_key(pack_id))).first()
    return json.loads(row[0]) if row else None


def _figure_dims(pack: Pack, f: Ficha) -> tuple[int | None, int | None]:
    if f.figure_file.endswith(".svg"):
        import xml.etree.ElementTree as ET
        svg = ET.parse(pack.root / pack.spec.get("figuras", "Figuras") / f.figure_file).getroot()
        return int(svg.attrib["width"]), int(svg.attrib["height"])
    if f.figure_file:
        from PIL import Image
        with Image.open(pack.root / pack.spec.get("figuras", "Figuras") / f.figure_file) as im:
            return im.size
    return None, None


def _mesmo_exercicio(existing, f: Ficha, multi: bool) -> bool:
    """O exercício já cadastrado com este código é o da ficha?

    Pacotes antigos: mesmo título (regra original). Lista 07: mesmo título, ou mesmo enunciado, ou a referência
    exata ao problema do livro ainda presente nos materiais de apoio — assim um título ajustado pelo docente não
    impede o vínculo da figura, e um exercício próprio do docente com o mesmo código nunca recebe a figura.
    """
    if existing.title.strip() == f.title.strip():
        return True
    if not multi:
        return False
    ref = f"Capítulo {f.capitulo}, "
    return (existing.statement.strip() == f.statement.strip()
            or (ref in (existing.support_material or "") and f"Problema {f.problema}" in (existing.support_material or "")
                and f"Problema {f.problema}" in f.support_material))


def apply_pack(platform, pack: Pack, *, actor: User | None = None, recriar_excluidos: bool = True,
               anterior: dict | None = None) -> dict:
    """Cadastra as fichas ausentes e vincula as figuras (transação única).

    ``recriar_excluidos=False`` (inicialização): códigos que este pacote já havia cadastrado e que a administração
    excluiu não são recriados — apenas “Importar ausentes” (``reimport``) faz isso.
    """
    if pack.problems:
        raise ValidationError("Pacote com inconsistências: " + "; ".join(pack.problems[:5]))
    svc = platform.exercises
    multi = bool(pack.spec.get("manifesto"))
    anterior = anterior or {}
    ja_importados = set(anterior.get("codigos_importados", [])) | set(anterior.get("criados", []))
    criados, completados, mantidos, atualizados, excluidos = [], [], [], [], []
    with platform.engine.begin() as conn:
        for f in pack.fichas:
            code = normalize_exercise_code(f.code)
            rel = f"{spec_path(pack)}/{pack.spec.get('figuras', 'Figuras')}/{f.figure_file}" if f.figure_file else ""
            w, h = _figure_dims(pack, f)
            page = f.figure_page or pack.figuras_indice.get(f.figure_file, "")
            if pack.spec.get("legenda"):
                caption = pack.spec["legenda"].format(cap=f.capitulo, pag=page)
                nota = pack.spec.get("notas_figuras", {}).get(f.figure_label)
                if nota:
                    caption = f"{caption} — {nota}"
            else:
                caption = f"Boylestad, 12ª ed., cap. {f.capitulo}, p. {page}".rstrip(", p. ")
            existing = conn.execute(sa.select(db.exercises.c.id, db.exercises.c.title, db.exercises.c.statement,
                                              db.exercises.c.support_material)
                                    .where(db.exercises.c.code == code)).first()
            if existing is not None:
                figs = conn.execute(sa.select(db.exercise_figures.c.id, db.exercise_figures.c.source,
                                              db.exercise_figures.c.ref, db.exercise_figures.c.width,
                                              db.exercise_figures.c.height, db.exercise_figures.c.caption)
                                    .where(db.exercise_figures.c.exercise_id == existing.id)).all()
                same = _mesmo_exercicio(existing, f, multi)
                vinculada = False
                if f.figure_file and same and not figs:
                    svc._attach(conn, existing.id, source=FIG_PACOTE, ref=rel, label=f.figure_label,
                                caption=caption, width=w, height=h)
                    completados.append(code)
                    vinculada = True
                else:
                    mantidos.append(code)
                    propria = [g for g in figs if g.source == FIG_PACOTE and g.ref == rel]
                    for g in propria:  # figura do próprio pacote redesenhada: atualiza dimensões e legenda
                        if (g.width, g.height, g.caption) != (w, h, caption[:300]):
                            conn.execute(db.exercise_figures.update().where(db.exercise_figures.c.id == g.id)
                                         .values(width=w, height=h, caption=caption[:300]))
                    vinculada = bool(propria)
                if multi and vinculada and f.figure_label:
                    # Remove a referência desatualizada (“não é reproduzida”) sem tocar no restante do texto.
                    antiga = FRASE_SEM_FIGURA.format(label=f.figure_label)
                    nova = next((ln for ln in f.support_material.splitlines()
                                 if ln.startswith("Arquivo de apoio da figura:")), "")
                    material = existing.support_material or ""
                    if nova and antiga in material:
                        conn.execute(db.exercises.update().where(db.exercises.c.id == existing.id)
                                     .values(support_material=material.replace(antiga, nova), updated_at=db.utcnow()))
                        atualizados.append(code)
                if pack.id == "boylestad_12ed_cap8_adicional" and existing.title.strip() == f.title.strip() and f.available:
                    conn.execute(db.exercises.update().where(db.exercises.c.id == existing.id).values(active=True, updated_at=db.utcnow()))
                continue
            if not recriar_excluidos and code in ja_importados:
                excluidos.append(code)  # excluído pela administração: não volta sozinho
                continue
            data = svc._clean(title=f.title, statement=f.statement, unit=f.unit, topics=f.topics,
                              description=f.description, support_material=f.support_material)
            eid = svc._insert(conn, code, data, active=f.available, actor_id=actor.id if actor else None)
            if f.figure_file:
                svc._attach(conn, eid, source=FIG_PACOTE, ref=rel, label=f.figure_label, caption=caption, width=w, height=h)
            criados.append(code)
        report = {
            "pacote": pack.nome,
            "versao": pack.version,
            "aplicado_em_utc": db.utcnow().isoformat(timespec="seconds"),
            "fichas": len(pack.fichas),
            "criados": criados,
            "figuras_completadas": completados,
            "mantidos_sem_alteracao": mantidos,
        }
        if multi:
            report["referencias_atualizadas"] = atualizados
            report["excluidos_pela_administracao"] = excluidos
            report["codigos_importados"] = sorted(ja_importados | set(criados), key=lambda c: (len(c), c))
        payload = json.dumps(report, ensure_ascii=False)
        key = _marker_key(pack.id)
        if conn.execute(db.app_settings.update().where(db.app_settings.c.key == key)
                        .values(value_json=payload, updated_at=db.utcnow(), updated_by=actor.id if actor else None)).rowcount == 0:
            conn.execute(db.app_settings.insert().values(key=key, value_json=payload, updated_at=db.utcnow(),
                                                         updated_by=actor.id if actor else None))
        audit(conn, C.LOG_EXERCICIO, "pacote_importado", actor, actor_login=None if actor else "importacao-automatica",
              target_type="pacote", summary=f"{pack.nome}: {len(criados)} criado(s), {len(completados)} figura(s) "
              f"vinculada(s) a existentes, {len(mantidos)} código(s) mantido(s)", mantidos=mantidos)
    return report


def ensure_packs(platform, *, root: Path | None = None) -> list[dict]:
    """Executado na inicialização: aplica cada pacote uma vez por versão."""
    reports = []
    for spec in PACKS:
        if not ((root or CONTENT_ROOT) / spec["id"]).is_dir():
            continue
        try:
            pack = load_pack(spec, root)
            status = pack_status(platform, pack.id)
            if status and status.get("versao") == pack.version:
                continue
            reports.append(apply_pack(platform, pack, recriar_excluidos=False, anterior=status))
            log.info("Pacote %s importado", pack.id)
        except sa.exc.IntegrityError:
            log.info("Pacote %s importado por outra instância em paralelo", spec["id"])
        except Exception:
            log.exception("Falha ao importar o pacote %s (a aplicação continua funcionando)", spec["id"])
    return reports


def reimport(platform, actor: User, pack_id: str) -> dict:
    """Ação administrativa: recria apenas os exercícios ausentes do pacote."""
    require_admin(actor)
    spec = next(s for s in PACKS if s.get("marcador", s["id"]) == pack_id)
    pack = load_pack(spec)
    return apply_pack(platform, pack, actor=actor, recriar_excluidos=True, anterior=pack_status(platform, pack.id))
