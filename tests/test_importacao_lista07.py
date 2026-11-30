"""Lista 07 (Boylestad, 12ª ed., caps. 11 e 13 a 19): integridade, correspondência com o livro e importação."""

from __future__ import annotations

import csv
import dataclasses
import hashlib
import re
import shutil

import pytest
import sqlalchemy as sa

from resolucoes import constants as C
from resolucoes import db, importacao
from resolucoes.services import Platform
from resolucoes.services.exercises import CONTENT_ROOT, list_label
from resolucoes.validators import exercise_sort_key

from conftest import ALL_REQ, BOOT, FALSTAD, GOOD_CRITERIA, ROOT, FakeYouTube, make_pdf, row_version

SPEC = next(s for s in importacao.PACKS if s["id"] == "boylestad_12ed_lista_07")
PACK_DIR = CONTENT_ROOT / SPEC["id"]
RAW = (PACK_DIR / SPEC["fichas"]).read_text(encoding="utf-8-sig")
CODIGOS = [f"7.{i:02d}" for i in range(1, 105) if i != 18]
POR_CAPITULO = {11: 3, 13: 12, 14: 25, 15: 21, 16: 14, 17: 8, 18: 11, 19: 9}
# Arquivos do docente copiados sem alteração para o pacote.
SHA_ORIGINAL = "ef9eb6884887bf28c25d9e3ee2754ed35d9adb2824aed186338d37582c0ae3a9"
SHA_MANIFESTO = "c97763bd37188308dc5e949cc30117d6ceea0851c70a79b31db2a3e196843df2"


@pytest.fixture(scope="module")
def pack():
    return importacao.load_pack(SPEC)


@pytest.fixture(scope="module")
def manifesto():
    return list(csv.DictReader((PACK_DIR / SPEC["manifesto"]).read_text(encoding="utf-8-sig").splitlines()))


@pytest.fixture
def seeded(platform):
    """Plataforma iniciada como em produção (importação automática ligada)."""
    s = dataclasses.replace(platform.settings, seed_content=True)
    return Platform(s, engine=platform.engine, store=platform.store, http_get=FakeYouTube())


def _lista_original() -> tuple[list[tuple[int, str, int]], list[int], int]:
    """Lê a seleção do docente: (capítulo, seção, problema) em ordem, subtotais declarados e total declarado."""
    itens, subtotais, total = [], [], None
    for line in (PACK_DIR / "Lista_07_original.txt").read_text(encoding="utf-8-sig").splitlines():
        line = line.strip()
        if m := re.match(r"^Subtotal: (\d+) exercícios\.$", line):
            subtotais.append(int(m.group(1)))
        elif m := re.match(r"^TOTAL: (\d+) exercícios\.$", line):
            total = int(m.group(1))
        elif m := re.match(r"^(\d+)\.\d+(?: a \d+\.\d+)?", line):
            sec = m.group(0)
            nums = line.rpartition(": ")[2].rstrip(".").replace(" e ", ", ")
            for part in nums.split(","):
                part = part.strip()
                if " até " in part:
                    a, b = map(int, part.split(" até "))
                    itens += [(int(m.group(1)), sec, n) for n in range(a, b + 1)]
                else:
                    itens.append((int(m.group(1)), sec, int(part)))
    return itens, subtotais, total


# --------------------------------------------------------------------------- #
# Lista original, manifesto e discrepâncias
# --------------------------------------------------------------------------- #
def test_arquivos_do_docente_intactos():
    assert hashlib.sha256((PACK_DIR / "Lista_07_original.txt").read_bytes()).hexdigest() == SHA_ORIGINAL
    assert hashlib.sha256((PACK_DIR / SPEC["manifesto"]).read_bytes()).hexdigest() == SHA_MANIFESTO


def test_discrepancia_108_declarados_104_ocorrencias_103_pares(manifesto):
    itens, subtotais, total = _lista_original()
    assert total == 108
    assert subtotais == [12, 26, 25, 14, 8, 11, 9] and sum(subtotais) + 3 == 108  # cap. 11 sem subtotal (3 itens)
    assert len(itens) == 104
    assert len(set((c, p) for c, _, p in itens)) == 103
    assert sum(1 for c, _, _ in itens if c == 15) == 21  # declarado: 25
    # O manifesto reproduz a seleção do docente na mesma ordem, sem acréscimos.
    assert [(int(r["capitulo"]), r["secao"], int(r["problema_boylestad"])) for r in manifesto] == itens
    assert [r["codigo_proposto"] for r in manifesto] == [f"7.{i:02d}" for i in range(1, 105)]


def test_pendencia_7_18_reservada(pack, manifesto):
    r = next(r for r in manifesto if r["codigo_proposto"] == "7.18")
    assert (r["capitulo"], r["secao"], r["problema_boylestad"]) == ("14", "14.3", "1")
    assert r["status"].startswith("PENDENTE")
    assert "7.18" in SPEC["reservados"]
    assert "7.18" not in {f.code for f in pack.fichas}
    # O problema 1 do capítulo 14 é cadastrado uma única vez, na Seção 14.2 (código 7.16).
    cap14_p1 = [f for f in pack.fichas if (f.capitulo, f.problema) == (14, 1)]
    assert [f.code for f in cap14_p1] == ["7.16"] and cap14_p1[0].unit.startswith("Seção 14.2 — ")
    assert "7.18 | Capítulo 14 | Seção indicada na lista: 14.3 | Problema 1" in RAW


# --------------------------------------------------------------------------- #
# Integridade do pacote
# --------------------------------------------------------------------------- #
def test_pacote_integro(pack):
    assert pack.problems == []
    assert [f.code for f in pack.fichas] == CODIGOS
    assert len({f.code for f in pack.fichas}) == 103
    assert len({(f.capitulo, f.problema) for f in pack.fichas}) == 103
    assert {c: sum(1 for f in pack.fichas if f.capitulo == c) for c in POR_CAPITULO} == POR_CAPITULO
    assert all(f.lista == "07" and f.available for f in pack.fichas)
    assert all(f"(Boylestad, cap. {f.capitulo}, problema {f.problema})" in f.title for f in pack.fichas)


def test_fichas_correspondem_ao_manifesto(pack, manifesto):
    fichas = {f.code: f for f in pack.fichas}
    for r in manifesto:
        f = fichas.get(r["codigo_proposto"])
        if r["codigo_proposto"] == "7.18":
            assert f is None
            continue
        assert (f.capitulo, f.problema) == (int(r["capitulo"]), int(r["problema_boylestad"])), f.code
        sec = r["secao"]
        ref = f"Seções {sec}" if " a " in sec else f"Seção {sec}"
        assert f.unit.startswith(f"{ref} — "), f.code
        assert f"Capítulo {f.capitulo}, {ref}, Problema {f.problema}" in f.support_material, f.code
        assert "BOYLESTAD" in f.support_material and "12. ed." in f.support_material


def test_campos_preservados_do_arquivo(pack):
    for f in pack.fichas:
        for value in (f.title, f.unit, f.topics, f.statement, f.description, f.support_material):
            assert value and value in RAW, (f.code, value[:60])


@pytest.mark.parametrize("code, figura, pagina, pagina_enunciado", [
    ("7.01", "Figura 11.108", "427", "427"),
    ("7.13", "Figura 13.96", "490", "489"),   # enunciado e figura em páginas diferentes
    ("7.21", "Figura 14.82", "529", "529"),
    ("7.40", "Figura 14.86", "531", "530"),
    ("7.44", "Figura 15.124", "583", "582"),
    ("7.51", "Figura 15.135", "586", "585"),
    ("7.62", "Figura 15.158", "591", "590"),
    ("7.76", "Figura 16.51", "615", "614"),
    ("7.79", "Figura 17.66", "642", "641"),
    ("7.87", "Figura 18.119", "679", "679"),
    ("7.90", "Figura 18.119", "679", "680"),  # mesma figura do problema 15
    ("7.100", "Figura 19.54", "709", "709"),
    ("7.104", "Figura 19.58", "710", "710"),
])
def test_figuras_conferidas_no_livro(pack, code, figura, pagina, pagina_enunciado):
    f = next(x for x in pack.fichas if x.code == code)
    assert f.figure_label == figura and f.figure_page == pagina
    # Arquivo derivado do número da figura validada, nunca do código do exercício.
    assert f.figure_file == "FIG_" + figura.removeprefix("Figura ").replace(".", "_") + ".svg"
    assert f"Problema {f.problema}" in f.support_material and f"p. {pagina_enunciado}" in f.support_material
    assert f"{figura}, p. {pagina}" in f.support_material
    assert set(re.findall(r"Figura \d+\.\d+", f.statement)) == {figura}


def test_referencias_de_figura_coerentes_com_o_indice(pack):
    for f in pack.fichas:
        label = pack.indice[("07", f.capitulo, f.problema)]
        cited = set(re.findall(r"Figura \d+\.\d+", f.statement))
        assert cited == ({label} if label else set()), f.code
        if label:
            assert label.startswith(f"Figura {f.capitulo}."), f.code  # figura do mesmo capítulo
            assert f"{label}, p. {pack.figuras_indice[label]}" in f.support_material
            arq = "FIG_" + label.removeprefix("Figura ").replace(".", "_") + ".svg"
            assert f.figure_file == arq and f"Arquivo de apoio da figura: {arq}" in f.support_material
            assert "não é reproduzida" not in f.support_material  # nenhuma referência desatualizada
            assert (PACK_DIR / SPEC["figuras"] / arq).is_file()
        else:
            assert "Problema sem figura no livro." in f.support_material
            assert not re.search(r"Figura \d+\.\d+", f.support_material + f.description), f.code
            assert f.figure_file == ""
    assert sum(1 for f in pack.fichas if f.figure_label) == 72
    assert len(pack.figuras_indice) == 71
    by_fig: dict[str, list[str]] = {}
    for f in pack.fichas:
        if f.figure_label:
            by_fig.setdefault(f.figure_label, []).append(f.code)
    assert by_fig["Figura 18.119"] == ["7.87", "7.90"]


def test_figuras_svg_proprias_completas(pack):
    """71 esquemas próprios em SVG, um por figura do índice; nenhum recorte do livro (PNG/JPEG/PDF) no pacote."""
    pasta = PACK_DIR / SPEC["figuras"]
    arquivos = sorted(a.name for a in pasta.iterdir())
    esperados = sorted("FIG_" + lbl.removeprefix("Figura ").replace(".", "_") + ".svg"
                       for lbl in pack.figuras_indice)
    assert arquivos == esperados and len(arquivos) == 71
    assert {f.figure_file for f in pack.fichas if f.figure_file} == set(esperados)
    for ext in ("*.png", "*.jpg", "*.jpeg", "*.pdf", "*.gif", "*.webp"):
        assert not list(PACK_DIR.rglob(ext)), ext
    for nome in arquivos:
        dados = (pasta / nome).read_bytes()
        assert dados.startswith(b"<svg") and b"<image" not in dados and b"base64" not in dados, nome
        label = "Figura " + nome.removeprefix("FIG_").removesuffix(".svg").replace("_", ".")
        assert importacao.svg_problems(pasta / nome, label) == [], nome


def test_figuras_reproduziveis_pelo_gerador(tmp_path):
    """Os SVGs do pacote são exatamente a saída da biblioteca de diagramas (fonte versionada em scripts/diagramas)."""
    import importlib.util
    import sys

    pasta = ROOT / "scripts" / "diagramas"
    sys.path.insert(0, str(pasta))
    try:
        spec = importlib.util.spec_from_file_location("gerar_lista07", pasta / "gerar_lista07.py")
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        feitos = mod.gerar(tmp_path)
    finally:
        sys.path.remove(str(pasta))
    assert len(feitos) == 71
    for f in feitos:
        assert f.read_bytes() == (PACK_DIR / SPEC["figuras"] / f.name).read_bytes(), f.name


def test_dependencias_explicitas(pack):
    fichas = {f.code: f for f in pack.fichas}
    for code, prob, dep in [("7.47", 8, "7.46"), ("7.49", 10, "7.48"), ("7.56", 28, "7.55"), ("7.58", 30, "7.57")]:
        f = fichas[code]
        assert f.problema == prob and f"exercício {dep}" in f.statement and f"exercício {dep}" in f.support_material
    assert re.findall(r"^([a-z])\)", fichas["7.49"].statement, re.M) == list("abdefghij")  # sem o item (c)
    assert re.findall(r"^([a-z])\)", fichas["7.58"].statement, re.M) == list("abdefghij")
    # O Problema 13 do cap. 19 repete o Problema 12, que não está na lista: itens reproduzidos na ficha.
    f = fichas["7.100"]
    assert "Problema 12" in f.statement and "não integra a Lista 07" in f.support_material
    assert re.findall(r"^([a-z])\)", f.statement, re.M) == list("abcde")


def test_subitens_preservados(pack):
    itens = {f.code: re.findall(r"^([a-z])\)", f.statement, re.M) for f in pack.fichas}
    assert itens["7.04"] == itens["7.05"] == list("abcde")
    assert itens["7.22"] == itens["7.23"] == list("abcdef")
    assert itens["7.37"] == ["a", "b", "c", "e"]  # o livro não tem item d)
    assert itens["7.46"] == list("abcdefghi") and itens["7.48"] == list("abcdefghij")
    assert itens["7.60"] == list("abcdefg") and itens["7.101"] == list("abcd")


def test_plotagens_recomendam_falstad(pack):
    com_grafico = [f.code for f in pack.fichas if re.search(r"\b(Plote|Esboce|Faça o gráfico)", f.statement)]
    assert com_grafico == ["7.08", "7.16", "7.43", "7.46", "7.47", "7.48", "7.49", "7.55", "7.56", "7.57", "7.58"]
    for f in pack.fichas:
        assert ("Falstad" in f.description) == (f.code in com_grafico), f.code


def test_sem_solucoes_e_texto_seguro_para_markdown(pack):
    for f in pack.fichas:
        text = f"{f.statement}\n{f.description}\n{f.support_material}"
        for word in (r"resposta:", r"solução:", r"\bgabarito", r"resultado esperado", r"\bdicas?\b"):
            assert not re.search(word, text.lower()), (f.code, word)
        sem_arquivos = re.sub(r"FIG_\d+_\d+\.svg", "", text)  # sublinhado dentro do nome não vira itálico
        for ch in ("_", "*", "$", "#"):
            assert ch not in sem_arquivos, (f.code, ch)


@pytest.mark.parametrize("mutacao, esperado", [
    (lambda t: t.replace("circuitos da Figura 15.124", "circuitos da Figura 15.125"),
     "enunciado cita ['Figura 15.125'], índice indica Figura 15.124"),
    (lambda t: t.replace("CAPÍTULO 15, PROBLEMA 5\n", "CAPÍTULO 16, PROBLEMA 5\n"), "manifesto indica capítulo 15"),
    (lambda t: t.replace("Código *\n7.19\n", "Código *\n7.18\n"), "código reservado (pendente) não pode ser cadastrado"),
    (lambda t: t.replace("Seção 15.3 — Configuração em série", "Seção 15.4 — Configuração em série"),
     "não corresponde à seção 15.3"),
    (lambda t: t.replace("Figura 13.96, p. 490", "Figura 13.96, p. 489"), "sem a página da Figura 13.96 (p. 490)"),
    (lambda t: t.split("LISTA 07 | EXERCÍCIO 104 DE 104")[0].rstrip("=\n") + "\n", "7.104: item do manifesto sem ficha"),
    (lambda t: t.replace("Arquivo de apoio da figura: FIG_15_124.svg", "Arquivo de apoio da figura: FIG_15_125.svg"),
     "arquivo FIG_15_125.svg não corresponde à Figura 15.124"),
    (lambda t: t.replace("Arquivo de apoio da figura: FIG_15_124.svg", "Arquivo de apoio da figura: FIG_15_124.png"),
     "arquivo FIG_15_124.png não corresponde à Figura 15.124"),
    (lambda t: t.replace("Arquivo de apoio da figura: FIG_15_124.svg — representação esquemática própria da Figura 15.124, "
                         "elaborada a partir dos dados técnicos do livro e exibida junto ao enunciado.",
                         "A Figura 15.124 não é reproduzida nesta plataforma."), "ficha sem arquivo de figura"),
])
def test_validador_bloqueia_inconsistencias(tmp_path, mutacao, esperado):
    root = tmp_path / "pacotes"
    shutil.copytree(PACK_DIR, root / SPEC["id"])
    fichas = root / SPEC["id"] / SPEC["fichas"]
    fichas.write_text(mutacao(fichas.read_text(encoding="utf-8")), encoding="utf-8")
    probs = importacao.load_pack(SPEC, root).problems
    assert any(esperado in p for p in probs), probs


@pytest.mark.parametrize("alteracao, esperado", [
    ("ausente", "figura FIG_18_119.svg ausente no pacote"),
    ("extra", "sem ficha correspondente: ['FIG_15_999.svg']"),
    ("raster", "contém ['image']"),
    ("titulo", "título “Figura 15.125” difere de “Figura 15.124”"),
    ("xml", "XML inválido"),
])
def test_validador_bloqueia_figuras_inconsistentes(tmp_path, alteracao, esperado):
    root = tmp_path / "pacotes"
    shutil.copytree(PACK_DIR, root / SPEC["id"])
    pasta = root / SPEC["id"] / SPEC["figuras"]
    alvo = pasta / "FIG_15_124.svg"
    if alteracao == "ausente":
        (pasta / "FIG_18_119.svg").unlink()
    elif alteracao == "extra":
        (pasta / "FIG_15_999.svg").write_text(alvo.read_text(encoding="utf-8"), encoding="utf-8")
    elif alteracao == "raster":
        alvo.write_text(alvo.read_text(encoding="utf-8").replace(
            "</g></svg>", '<image href="data:image/png;base64,AAAA" width="10" height="10"/></g></svg>'), encoding="utf-8")
    elif alteracao == "titulo":
        alvo.write_text(alvo.read_text(encoding="utf-8").replace("<title>Figura 15.124</title>",
                                                                 "<title>Figura 15.125</title>"), encoding="utf-8")
    elif alteracao == "xml":
        alvo.write_text(alvo.read_text(encoding="utf-8").replace("</svg>", ""), encoding="utf-8")
    probs = importacao.load_pack(SPEC, root).problems
    assert any(esperado in p for p in probs), probs


def test_versoes_dos_pacotes_anteriores_inalteradas():
    """A versão das Listas 03/04 e do Adicional não muda: a produção não as reaplica nesta atualização."""
    versoes = {s.get("marcador", s["id"]): importacao.load_pack(s).version for s in importacao.PACKS if s is not SPEC}
    assert versoes == {"boylestad_12ed_cap8_listas_03_04": "231f981bcdea5b8c",
                       "boylestad_12ed_cap8_adicional": "89e17cebf3c80991"}


def test_versao_da_lista07_considera_as_figuras(tmp_path):
    root = tmp_path / "pacotes"
    shutil.copytree(PACK_DIR, root / SPEC["id"])
    v0 = importacao.load_pack(SPEC, root).version
    assert v0 == importacao.load_pack(SPEC).version
    alvo = root / SPEC["id"] / SPEC["figuras"] / "FIG_15_124.svg"
    alvo.write_text(alvo.read_text(encoding="utf-8").replace("R = 3 Ω", "R = 3 Ω "), encoding="utf-8")
    assert importacao.load_pack(SPEC, root).version != v0  # só um arquivo gráfico mudou


# --------------------------------------------------------------------------- #
# Importação no banco
# --------------------------------------------------------------------------- #
def test_cenario_a_instalacao_nova_103_exercicios_e_72_figuras(seeded, actors):
    """Cenário A: instalação nova — 167 exercícios, 136 vínculos (64 anteriores + 72 da Lista 07)."""
    p, ana = seeded, actors["ana"]
    with p.engine.connect() as conn:
        assert conn.execute(sa.select(sa.func.count()).select_from(db.exercises)).scalar_one() == 167
        assert conn.execute(sa.select(sa.func.count()).select_from(db.exercise_figures)).scalar_one() == 136
    exs = [e for e in p.exercises.list(ana) if list_label(e.code) == "Lista 07"]
    assert [e.code for e in exs] == CODIGOS
    fichas = {f.code: f for f in importacao.load_pack(SPEC).fichas}
    refs: dict[str, list[str]] = {}
    for ex in exs:
        f = fichas[ex.code]
        assert (ex.title, ex.unit, ex.topics, ex.statement, ex.description, ex.support_material) == (
            f.title, f.unit, f.topics, f.statement, f.description, f.support_material)
        assert ex.active
        figs = p.exercises.figures(ex.id)
        if not f.figure_label:
            assert figs == [], ex.code  # os 31 problemas sem figura continuam sem figura
            continue
        assert len(figs) == 1, ex.code
        fig = figs[0]
        assert fig.source == "pacote" and fig.ref == f"{SPEC['id']}/Figuras/{f.figure_file}"
        assert fig.label == f.figure_label and fig.width and fig.height
        legenda = f"Esquema próprio a partir de Boylestad, 12ª ed., cap. {f.capitulo}, p. {f.figure_page}"
        assert fig.caption == legenda or (f.figure_label == "Figura 16.47" and fig.caption.startswith(legenda + " — Nota:"))
        dados = p.exercises.figure_bytes(fig)
        assert dados.startswith(b"<svg") and f"<title>{f.figure_label}</title>".encode() in dados
        refs.setdefault(fig.ref, []).append(ex.code)
    assert sum(len(v) for v in refs.values()) == 72 and len(refs) == 71
    assert refs[f"{SPEC['id']}/Figuras/FIG_18_119.svg"] == ["7.87", "7.90"]  # figura compartilhada, um arquivo
    assert len({e.unit for e in exs}) == 34  # seções conferidas
    status = importacao.pack_status(p, SPEC["id"])
    assert len(status["criados"]) == 103 and status["mantidos_sem_alteracao"] == []
    assert len(status["codigos_importados"]) == 103


def test_ordenacao_e_filtro_lista07(seeded, actors):
    codes = [e.code for e in seeded.exercises.list(actors["ana"])]
    i7 = [i for i, c in enumerate(codes) if c.startswith("7.")]
    assert codes[i7[0] - 1] == "4.22" and codes[i7[-1] + 1] == "a.01"
    assert codes[i7[0]:i7[-1] + 1] == CODIGOS  # 7.09 < 7.10 < 7.17 < 7.19 < 7.99 < 7.100 < 7.104
    assert codes.index("7.10") < codes.index("7.100")
    assert exercise_sort_key("7.104") == "007.0104"
    assert sorted({list_label(c) for c in codes}) == ["Adicional", "Lista 03", "Lista 04", "Lista 07"]
    assert sum(1 for c in codes if list_label(c) == "Lista 07") == 103
    assert "7.18" not in codes


def _snapshot(p) -> dict:
    out = {}
    with p.engine.connect() as conn:
        for t in (db.exercises, db.exercise_figures, db.submissions, db.versions, db.reviews, db.users, db.files):
            stmt = sa.select(t)
            if t is db.exercises:
                stmt = stmt.where(~db.exercises.c.code.like("7.%"))
            if t is db.exercise_figures:  # vínculos da Lista 07 ficam fora da comparação das listas anteriores
                stmt = stmt.where(~db.exercise_figures.c.ref.like(f"{SPEC['id']}/%"))
            out[t.name] = sorted((dict(r._mapping) for r in conn.execute(stmt)), key=lambda d: str(d.get("id")))
        out["marcadores"] = sorted(tuple(r) for r in conn.execute(
            sa.select(db.app_settings.c.key, db.app_settings.c.value_json)
            .where(db.app_settings.c.key.startswith("_pacote:"), db.app_settings.c.key != f"_pacote:{SPEC['id']}")))
    return out


def test_listas_anteriores_e_submissoes_preservadas(platform, actors):
    """Instalação já em uso (Listas 03/04 e Adicional, com entregas e edições): a Lista 07 só acrescenta."""
    p, ana, monitor = platform, actors["ana"], actors["monitor"]
    for spec in importacao.PACKS:
        if spec is not SPEC:
            importacao.apply_pack(p, importacao.load_pack(spec))
    old = {e.code: e for e in p.exercises.list(monitor, include_inactive=True)}
    assert len(old) == 64
    sid = p.submissions.start(ana, old["3.08"].id)
    p.submissions.save_draft(ana, sid, expected_row_version=row_version(p, sid), youtube_url="https://youtu.be/dQw4w9WgXcQ",
                             falstad_url=FALSTAD, duration_text="4:00", pdf_bytes=make_pdf("3.08"), pdf_name="r.pdf")
    p.submissions.submit(ana, sid, expected_row_version=row_version(p, sid), declaration=True)
    e = old["4.05"]
    p.exercises.update(monitor, e.id, code="4.05", title="Título ajustado pelo professor", statement=e.statement,
                       unit=e.unit, topics=e.topics, description=e.description, support_material=e.support_material)
    p.exercises.set_active(monitor, old["a.03"].id, False)
    before = _snapshot(p)

    reports = importacao.ensure_packs(p)
    assert [r["pacote"] for r in reports] == [SPEC["nome"]]
    assert len(reports[0]["criados"]) == 103 and reports[0]["mantidos_sem_alteracao"] == []
    assert _snapshot(p) == before  # nenhum registro, figura, entrega ou marcador anterior foi alterado
    assert p.submissions.detail(ana, sid)["submission"]["status"] == C.SUBMETIDA


def _pacote_v1_sem_figuras(tmp_path):
    """Reconstrói a 1ª versão publicada da Lista 07 (sem figuras): frase antiga nas fichas e sem a pasta Figuras."""
    root = tmp_path / "v1"
    shutil.copytree(PACK_DIR, root / SPEC["id"])
    shutil.rmtree(root / SPEC["id"] / SPEC["figuras"])
    fichas = root / SPEC["id"] / SPEC["fichas"]
    texto = re.sub(r"Arquivo de apoio da figura: FIG_\d+_\d+\.svg — representação esquemática própria da "
                   r"(Figura \d+\.\d+), elaborada a partir dos dados técnicos do livro e exibida junto ao enunciado\.",
                   lambda m: importacao.FRASE_SEM_FIGURA.format(label=m.group(1)), fichas.read_text(encoding="utf-8"))
    fichas.write_text(texto, encoding="utf-8")
    spec_v1 = {k: v for k, v in SPEC.items() if k not in ("extensao_figuras", "versao_inclui_figuras", "legenda")}
    spec_v1["figuras_opcionais"] = True
    return spec_v1, root


def test_cenario_b_instalacao_existente_recebe_figuras_sem_perder_nada(platform, actors, tmp_path):
    """Cenário B: banco com a Lista 07 já publicada sem figuras, em uso. A atualização só vincula as figuras."""
    from PIL import Image
    import io

    p, ana, beto, monitor = platform, actors["ana"], actors["beto"], actors["monitor"]
    for spec in importacao.PACKS:
        if spec is not SPEC:
            importacao.apply_pack(p, importacao.load_pack(spec))
    spec_v1, root_v1 = _pacote_v1_sem_figuras(tmp_path)
    pack_v1 = importacao.load_pack(spec_v1, root_v1)
    assert pack_v1.problems == [] and pack_v1.version != importacao.load_pack(SPEC).version
    importacao.apply_pack(p, pack_v1)
    exs = {e.code: e for e in p.exercises.list(monitor, include_inactive=True) if e.code.startswith("7.")}
    assert len(exs) == 103 and all(p.exercises.figures(e.id) == [] for e in exs.values())
    frase = importacao.FRASE_SEM_FIGURA
    assert frase.format(label="Figura 15.124") in exs["7.44"].support_material

    # Uso real antes da atualização.
    sid = p.submissions.start(ana, exs["7.46"].id)
    p.submissions.save_draft(ana, sid, expected_row_version=row_version(p, sid), youtube_url="https://youtu.be/dQw4w9WgXcQ",
                             falstad_url=FALSTAD, duration_text="6:00", pdf_bytes=make_pdf("7.46"), pdf_name="r.pdf")
    p.submissions.submit(ana, sid, expected_row_version=row_version(p, sid), declaration=True)
    p.reviews.claim(monitor, sid, expected_row_version=row_version(p, sid))
    p.reviews.approve(monitor, sid, expected_row_version=row_version(p, sid), level=C.BOM,
                      requirements=ALL_REQ, criteria=GOOD_CRITERIA)
    sid2 = p.submissions.start(beto, exs["7.01"].id)
    e = exs["7.44"]  # docente ajusta o título
    p.exercises.update(monitor, e.id, code="7.44", title="Impedância de três circuitos série (ajuste do docente)",
                       statement=e.statement, unit=e.unit, topics=e.topics, description=e.description,
                       support_material=e.support_material)
    e = exs["7.45"]  # docente complementa os materiais de apoio
    p.exercises.update(monitor, e.id, code="7.45", title=e.title, statement=e.statement, unit=e.unit, topics=e.topics,
                       description=e.description, support_material=e.support_material + "\nNota do docente: revisar a Seção 15.3.")
    buf = io.BytesIO()
    Image.new("RGB", (320, 200), "white").save(buf, format="PNG")
    fig_docente = p.exercises.add_figure(monitor, exs["7.62"].id, buf.getvalue(), label="Figura do docente")
    p.exercises.set_active(monitor, exs["7.50"].id, False)
    p.exercises.delete(monitor, exs["7.104"].id)
    antes = _snapshot(p)
    with p.engine.connect() as conn:
        antes7 = {r.code: dict(r._mapping) for r in conn.execute(
            sa.select(db.exercises).where(db.exercises.c.code.like("7.%")))}
        n_sub = conn.execute(sa.select(sa.func.count()).select_from(db.submissions)).scalar_one()

    # Atualização (reinício da aplicação com o pacote novo).
    Platform(dataclasses.replace(p.settings, seed_content=True), engine=p.engine, store=p.store, http_get=FakeYouTube())
    rep = importacao.pack_status(p, SPEC["id"])
    assert rep["versao"] == importacao.load_pack(SPEC).version
    assert rep["criados"] == [] and rep["excluidos_pela_administracao"] == ["7.104"]
    assert len(rep["figuras_completadas"]) == 70  # 72 − 7.104 (excluído) − 7.62 (figura do docente)
    assert "7.62" not in rep["figuras_completadas"] and "7.44" in rep["figuras_completadas"]

    with p.engine.connect() as conn:
        depois7 = {r.code: dict(r._mapping) for r in conn.execute(
            sa.select(db.exercises).where(db.exercises.c.code.like("7.%")))}
        assert conn.execute(sa.select(sa.func.count()).select_from(db.submissions)).scalar_one() == n_sub
    assert set(depois7) == set(antes7) and "7.104" not in depois7  # nada recriado nem apagado
    for code, a in antes7.items():
        d = depois7[code]
        assert d["id"] == a["id"] and d["active"] == a["active"], code  # ids e ativação preservados
        for campo in ("title", "statement", "unit", "topics", "description", "created_at"):
            assert d[campo] == a[campo], (code, campo)  # edições do docente preservadas
    assert depois7["7.44"]["title"] == "Impedância de três circuitos série (ajuste do docente)"
    assert depois7["7.50"]["active"] is False or depois7["7.50"]["active"] == 0
    assert "Nota do docente: revisar a Seção 15.3." in depois7["7.45"]["support_material"]
    fichas = {f.code: f for f in importacao.load_pack(SPEC).fichas}
    for code, f in fichas.items():
        if code not in depois7 or not f.figure_label:
            continue
        figs = p.exercises.figures(depois7[code]["id"])
        mat = depois7[code]["support_material"]
        if code == "7.62":
            assert [g.id for g in figs] == [fig_docente.id]  # figura do docente intacta, sem acréscimo
            continue
        assert len(figs) == 1 and figs[0].ref == f"{SPEC['id']}/Figuras/{f.figure_file}", code
        assert frase.format(label=f.figure_label) not in mat, code  # referência desatualizada removida
        assert f"Arquivo de apoio da figura: {f.figure_file}" in mat, code
    assert _snapshot(p) == antes  # listas anteriores, entregas, avaliações, arquivos e usuários intactos
    assert p.submissions.detail(ana, sid)["submission"]["status"] == C.APROVADA
    assert p.submissions.detail(beto, sid2)["submission"]["exercise_id"] == antes7["7.01"]["id"]

    # Idempotência e persistência após reinício.
    assert importacao.ensure_packs(p) == []
    Platform(dataclasses.replace(p.settings, seed_content=True), engine=p.engine, store=p.store, http_get=FakeYouTube())
    with p.engine.connect() as conn:
        n7f = conn.execute(sa.select(sa.func.count()).select_from(db.exercise_figures)
                           .where(db.exercise_figures.c.ref.like(f"{SPEC['id']}/%"))).scalar_one()
    assert n7f == 70
    # Só a administração recria o excluído — já com a figura.
    rep = importacao.reimport(p, monitor, SPEC["id"])
    assert rep["criados"] == ["7.104"]
    novo = next(e for e in p.exercises.list(monitor, include_inactive=True) if e.code == "7.104")
    assert [g.label for g in p.exercises.figures(novo.id)] == ["Figura 19.58"]


def test_importacao_idempotente_e_persistente(seeded):
    p = seeded
    assert importacao.ensure_packs(p) == []  # repetir: nada a fazer
    p2 = Platform(p.settings, engine=p.engine, store=p.store, http_get=FakeYouTube())  # "reinício"
    with p2.engine.connect() as conn:
        n7 = conn.execute(sa.select(sa.func.count()).select_from(db.exercises)
                          .where(db.exercises.c.code.like("7.%"))).scalar_one()
        n_log = conn.execute(sa.select(sa.func.count()).select_from(db.audit_log)
                             .where(db.audit_log.c.action == "pacote_importado")).scalar_one()
        n7f = conn.execute(sa.select(sa.func.count()).select_from(db.exercise_figures)
                           .where(db.exercise_figures.c.ref.like(f"{SPEC['id']}/%"))).scalar_one()
    assert (n7, n7f, n_log) == (103, 72, 3)


def test_nova_versao_nao_sobrescreve_nem_reativa(seeded, actors, tmp_path):
    p, monitor = seeded, actors["monitor"]
    exs = {e.code: e for e in p.exercises.list(monitor, include_inactive=True)}
    e = exs["7.05"]
    p.exercises.update(monitor, e.id, code="7.05", title="Título revisado pelo docente", statement=e.statement,
                       unit=e.unit, topics=e.topics, description=e.description, support_material=e.support_material)
    p.exercises.set_active(monitor, exs["7.06"].id, False)
    # Nova versão do arquivo de fichas (por exemplo, correção de texto): a importação roda de novo.
    root = tmp_path / "pacotes"
    shutil.copytree(PACK_DIR, root / SPEC["id"])
    fichas = root / SPEC["id"] / SPEC["fichas"]
    fichas.write_text(fichas.read_text(encoding="utf-8") + "\n", encoding="utf-8")
    (rep,) = importacao.ensure_packs(p, root=root)
    assert rep["criados"] == [] and len(rep["mantidos_sem_alteracao"]) == 103
    after = {e.code: e for e in p.exercises.list(monitor, include_inactive=True)}
    assert after["7.05"].title == "Título revisado pelo docente"
    assert after["7.06"].active is False
    assert sum(1 for c in after if c.startswith("7.")) == 103
    assert len(p.exercises.figures(after["7.05"].id)) == 1  # sem duplicar o vínculo


def test_nova_versao_de_figura_atualiza_sem_duplicar(seeded, actors, tmp_path):
    """Só um SVG muda: a nova versão é detectada, o vínculo existente é mantido e as dimensões são atualizadas."""
    p, monitor = seeded, actors["monitor"]
    root = tmp_path / "pacotes"
    shutil.copytree(PACK_DIR, root / SPEC["id"])
    alvo = root / SPEC["id"] / SPEC["figuras"] / "FIG_15_124.svg"
    svg = alvo.read_text(encoding="utf-8")
    w = int(re.search(r'width="(\d+)"', svg).group(1))
    alvo.write_text(svg.replace(f'width="{w}"', f'width="{w + 20}"', 1), encoding="utf-8")
    (rep,) = importacao.ensure_packs(p, root=root)
    assert rep["criados"] == [] and rep["figuras_completadas"] == []
    ex = next(e for e in p.exercises.list(monitor, include_inactive=True) if e.code == "7.44")
    (fig,) = p.exercises.figures(ex.id)
    assert fig.width == w + 20
    with p.engine.connect() as conn:
        assert conn.execute(sa.select(sa.func.count()).select_from(db.exercise_figures)).scalar_one() == 136
    assert importacao.ensure_packs(p, root=root) == []  # mesma versão: nada a fazer


def test_excluido_nao_volta_sozinho_e_reimportacao_restrita(seeded, actors):
    p, monitor = seeded, actors["monitor"]
    ex = next(e for e in p.exercises.list(monitor, include_inactive=True) if e.code == "7.104")
    p.exercises.delete(monitor, ex.id)
    Platform(p.settings, engine=p.engine, store=p.store, http_get=FakeYouTube())  # reinício, mesma versão
    assert "7.104" not in {e.code for e in p.exercises.list(monitor, include_inactive=True)}
    with pytest.raises(Exception):
        importacao.reimport(p, actors["ana"], SPEC["id"])  # aluno não pode
    rep = importacao.reimport(p, monitor, SPEC["id"])
    assert rep["criados"] == ["7.104"] and len(rep["mantidos_sem_alteracao"]) == 102


def test_entrega_completa_em_exercicio_da_lista07(seeded, actors):
    """O fluxo de entrega (YouTube + PDF + Falstad) e a avaliação não mudam para a Lista 07."""
    p, ana, monitor = seeded, actors["ana"], actors["monitor"]
    ex = next(e for e in p.exercises.list(ana) if e.code == "7.46")
    sid = p.submissions.start(ana, ex.id)
    p.submissions.save_draft(ana, sid, expected_row_version=row_version(p, sid),
                             youtube_url="https://youtu.be/dQw4w9WgXcQ", falstad_url=FALSTAD, duration_text="6:00",
                             pdf_bytes=make_pdf("7.46"), pdf_name="r.pdf")
    from resolucoes.errors import ValidationError

    with pytest.raises(ValidationError):  # declaração continua obrigatória
        p.submissions.submit(ana, sid, expected_row_version=row_version(p, sid), declaration=False)
    p.submissions.submit(ana, sid, expected_row_version=row_version(p, sid), declaration=True)
    p.reviews.claim(monitor, sid, expected_row_version=row_version(p, sid))
    p.reviews.approve(monitor, sid, expected_row_version=row_version(p, sid), level=C.BOM,
                      requirements=ALL_REQ, criteria=GOOD_CRITERIA)
    item = p.catalog.get(sid)
    assert item["code"] == "7.46" and "Figura 15.126" in item["statement"]


# --------------------------------------------------------------------------- #
# Interface (Exercícios Propostos renderizado pelo Streamlit)
# --------------------------------------------------------------------------- #
def test_interface_exercicios_propostos_lista07(tmp_path, monkeypatch):
    from streamlit.testing.v1 import AppTest

    from resolucoes.config import load_settings
    from resolucoes.ui.exercise_view import statement_md

    env = dict(CE1_DATABASE_URL=f"sqlite:///{tmp_path / 'ui.db'}", CE1_STORAGE_BACKEND="local",
               CE1_LOCAL_STORAGE_DIR=str(tmp_path / "arquivos"), CE1_MODE="demonstracao",
               CE1_BOOTSTRAP_TOKEN=BOOT, CE1_IMPORT_PACKS="1")
    for k, v in env.items():
        monkeypatch.setenv(k, v)
    p = Platform(load_settings())
    monitor = p.users.bootstrap_admin(BOOT, login="monitor", full_name="Monitor da Disciplina",
                                      email="monitor@unila.edu.br", password="Monitor2026")
    p.users.create(monitor, login="ana", full_name="Ana Souza", matricula="2024001", email="ana@aluno.unila.edu.br",
                   password="AnaSenha123")
    script = tmp_path / "pagina_propostos.py"
    script.write_text(
        "import sys\n"
        f"sys.path.insert(0, {str(ROOT)!r})\n"
        "from resolucoes.ui.runtime import get_platform\n"
        "from resolucoes.ui.views_student import proposed\n"
        "p = get_platform()\n"
        "user, _ = p.users.login('ana', 'AnaSenha123')\n"
        "proposed(p, user)\n",
        encoding="utf-8",
    )

    def cards(at) -> list[str]:
        return re.findall(r'class="ex-prop__code">([^<]+)</div>', "\n".join(m.value for m in at.markdown))

    at = AppTest.from_file(str(script), default_timeout=120).run()
    assert not at.exception, [e.value for e in at.exception]
    todos = cards(at)
    assert len(todos) == 167 and "Lista 07 · Exercício 7.18" not in todos
    assert len(at.get("image")) == 136  # 64 figuras das listas anteriores + 72 da Lista 07
    assert "Lista 07" in at.multiselect(key="prop_listas").options

    at.multiselect(key="prop_listas").set_value(["Lista 07"]).run()
    assert not at.exception
    so7 = cards(at)
    assert so7 == [f"Lista 07 · Exercício {c}" for c in CODIGOS]
    ex = next(e for e in p.exercises.list(monitor) if e.code == "7.44")
    textos = [m.value for m in at.markdown]
    assert statement_md(ex.statement) in textos and statement_md(ex.support_material) in textos
    assert len(at.get("image")) == 72  # um diagrama por exercício com figura (18.119 aparece em 7.87 e 7.90)
    legendas = "\n".join(m.value for m in at.markdown)
    assert legendas.count('class="ex-fig__caption">Figura ') == 72
    assert "Figura 18.119 · Esquema próprio a partir de Boylestad, 12ª ed., cap. 18, p. 679" in legendas
    assert "Ampliar figura" in [b.label for b in at.button]

    at.text_input(key="prop_q").input("15.124").run()
    assert cards(at) == ["Lista 07 · Exercício 7.44"]
    (img,) = at.get("image")  # a figura certa no exercício certo
    textos = "\n".join(m.value for m in at.markdown)
    assert "Figura 15.124 · Esquema próprio a partir de Boylestad, 12ª ed., cap. 15, p. 583" in textos
    at.text_input(key="prop_q").input("7.06").run()
    assert cards(at) == ["Lista 07 · Exercício 7.06"] and at.get("image") == []  # problema sem figura


def test_interface_painel_de_pacotes(tmp_path, monkeypatch):
    """Configurações → Pacotes de exercícios: um painel por pacote, inclusive a Lista 07, sem chaves duplicadas."""
    from streamlit.testing.v1 import AppTest

    from resolucoes.config import load_settings

    env = dict(CE1_DATABASE_URL=f"sqlite:///{tmp_path / 'adm.db'}", CE1_STORAGE_BACKEND="local",
               CE1_LOCAL_STORAGE_DIR=str(tmp_path / "arquivos"), CE1_MODE="demonstracao",
               CE1_BOOTSTRAP_TOKEN=BOOT, CE1_IMPORT_PACKS="1")
    for k, v in env.items():
        monkeypatch.setenv(k, v)
    p = Platform(load_settings())
    p.users.bootstrap_admin(BOOT, login="monitor", full_name="Monitor da Disciplina", email="monitor@unila.edu.br",
                            password="Monitor2026")
    script = tmp_path / "pagina_config.py"
    script.write_text(
        "import sys\n"
        f"sys.path.insert(0, {str(ROOT)!r})\n"
        "from resolucoes.ui.runtime import get_platform\n"
        "from resolucoes.ui.views_admin import config\n"
        "p = get_platform()\n"
        "user, _ = p.users.login('monitor', 'Monitor2026')\n"
        "config(p, user)\n",
        encoding="utf-8",
    )
    at = AppTest.from_file(str(script), default_timeout=120).run()
    assert not at.exception, [e.value for e in at.exception]
    texto = "\n".join(m.value for m in at.markdown)
    for spec in importacao.PACKS:
        assert f"**{spec['nome']}**" in texto
    assert "103 fichas · 103 criado(s)" in texto and "15 fichas · 15 criado(s)" in texto
    botoes = [b.key for b in at.button if b.label == "Importar ausentes"]
    assert sorted(botoes) == sorted(f"pack-{s.get('marcador', s['id'])}" for s in importacao.PACKS)
