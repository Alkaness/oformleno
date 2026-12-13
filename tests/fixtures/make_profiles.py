"""Generate synthetic works for every guide except EOM, without student text.

`make_profile(id)` follows the guide. `demo=True` adds only mistakes that autofix
can repair; `RESIDUAL` lists the mistakes a person must repair.
"""

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH as ALIGN
from docx.oxml import OxmlElement
from docx.shared import Mm, Pt, RGBColor

from fixtures.make_fixtures import _field, _font, _picture
from oformleno.ruleset import load_ruleset

P1 = "lpnu-mmp-mizhnarodna-ekonomika-2026"
P2 = "lpnu-mmp-mizhnarodne-pidpryiemnytstvo-2025"
P3 = "lpnu-tpe-makroekonomika-2025"
P4 = "lpnu-epi-ekonomika-pidpryiemstva-2021"
P5 = "lpnu-afm-finansova-hramotnist-2026"
P6 = "lpnu-zi-audyt-kursova-robota-2026"
P7 = "lpnu-zi-audyt-laboratorni-2026"
P8 = "lpnu-afm-tekhnolohii-rozrobky-startapiv-2025"
PROFILES = (P1, P2, P3, P4, P5, P6, P7, P8)

PROSE = "Згенерований абзац основного тексту описує умовні показники без реальних даних."
# Errors and warnings in the demo, all repaired by autofix: P2 only recommends margins.
DEMO = {
    P1: {"R01": 1, "R02": 2, "R03": 1, "R04": 1, "R05": 1, "R06": 2},
    P2: {"R01": 1, "R02": 2, "R03": 1, "R04": 1, "R05": 1},
    P3: {"R01": 1, "R02": 2, "R03": 1, "R04": 1, "R05": 1, "R12": 1},
    P4: {"R01": 1, "R02": 2, "R03": 1, "R04": 1, "R05": 1, "R06": 1},
    P5: {"R01": 1, "R02": 1, "R03": 1, "R04": 1, "R05": 1, "R06": 2},
    P6: {"R01": 1, "R02": 1, "R03": 1, "R04": 1, "R05": 1, "R12": 1},
    P7: {"R01": 1, "R03": 1, "R04": 1, "R05": 1},
}
DEMO[P8] = DEMO[P5]
RESIDUAL = {
    P1: {"R07": 1, "R08": 1, "R09": 1, "R10": 1, "R11": 1, "R15": 1},
    P2: {},
    P3: {"R08": 1, "R09": 1, "R10": 1, "R13": 2, "R14": 1},
    P4: {"R08": 1, "R09": 1, "R10": 1, "R11": 1, "R15": 1, "R16": 2, "R17": 1},
    P5: {"R07": 1, "R08": 1, "R09": 1, "R10": 1, "R11": 1, "R15": 1},
    P6: {"R07": 1, "R08": 1, "R15": 1},
    P7: {},
}
RESIDUAL[P8] = RESIDUAL[P5]


def paragraph(document, text="", *, align=None, indent=None, style=None, new_page=False):
    result = document.add_paragraph(text, style=style)
    if align is not None:
        result.alignment = align
    if indent is not None:
        result.paragraph_format.first_line_indent = Mm(indent)
    if new_page:
        result.paragraph_format.page_break_before = True
    return result


def picture(document):
    result = document.add_paragraph()
    result.alignment = ALIGN.CENTER
    result.add_run().add_picture(_picture(), width=Mm(10))
    return result


def table(document):
    result = document.add_table(rows=2, cols=2)
    for cell in (cell for row in result.rows for cell in row.cells):
        cell.text = "Умовне значення"
    return result


def formula(document, number):
    """A minimal Word formula followed by its typed number."""
    result = document.add_paragraph()
    math, run, text = (OxmlElement("m:" + tag) for tag in ("oMath", "r", "t"))
    text.text = "x=y"
    run.append(text)
    math.append(run)
    result._p.append(math)
    result.add_run(" " + number)
    return result


def _styles(document, params):
    font, size = params["R03"]["font"], params["R04"]["size_pt"]
    normal = document.styles["Normal"]
    _font(normal.font, font, size)
    normal.paragraph_format.line_spacing = params["R05"]["line_spacing"]
    normal.paragraph_format.space_after = Pt(0)
    for name in ("Heading 1", "Heading 2", "Caption"):
        style = document.styles[name]
        _font(style.font, font, size)
        style.font.color.rgb = RGBColor(0, 0, 0)
        style.paragraph_format.line_spacing = params["R05"]["line_spacing"]
    align = {"center": ALIGN.CENTER}.get(params.get("R06", {}).get("align"))
    document.styles["Heading 1"].paragraph_format.alignment = align


def make_profile(identifier, *, demo=False, residual=False):
    """Build a work for the profile; the two flags add its deliberate mistakes."""
    ruleset = load_ruleset(identifier)
    params = {rule.id: rule.params for rule in ruleset.rules}
    document = Document()
    _styles(document, params)

    section = document.sections[0]
    section.page_width, section.page_height = Mm(190 if demo else 210), Mm(297)
    for name, value in params.get("R02", {}).items():
        setattr(section, name.removesuffix("_mm") + "_margin", Mm(value))
    if demo:
        section.left_margin, section.right_margin = Mm(30), Mm(15)
    if "R10" in params:
        section.different_first_page_header_footer = True
        header = section.header.paragraphs[0]
        header.alignment = ALIGN.LEFT if residual else ALIGN.RIGHT
        _field(header, "PAGE", "2")

    for line in ("Згенерований заклад освіти", "Умовна робота", "Львів"):
        paragraph(document, line, align=ALIGN.CENTER)

    def structural(text, *, new_page=True):
        return paragraph(document, text, style="Heading 1", new_page=new_page)

    def prose(text=PROSE):
        indent = params.get("R12", {}).get("first_line_mm", 10)
        return paragraph(document, text, align=ALIGN.JUSTIFY, indent=indent)

    structural("ЗМІСТ")
    structural("Вступ" if demo and "R06" in params else "ВСТУП")
    wrong = prose()
    if demo:
        wrong.runs[0].font.name = "Calibri"
        wrong.runs[0].font.size = Pt(params["R04"]["size_pt"] - 1)
        wrong.paragraph_format.line_spacing = 1.15
        if "R12" in params:
            wrong.paragraph_format.first_line_indent = Mm(0)
    main = "ОСНОВНА ЧАСТИНА"
    if main not in ruleset.structural_headings:
        main = "РОЗДІЛ 1. УМОВНА ЧАСТИНА"
    structural(main, new_page=not (residual and "R07" in params))
    subheading = "1.1 Умовний підрозділ." if residual else "1.1. Умовний підрозділ"
    paragraph(document, subheading, style="Heading 2", indent=10)
    prose()

    source = None if "R13" not in params or residual else "Джерело: розраховано за [1, с. 5]."
    picture(document)
    label = params.get("R08", {}).get("label", "Рис.")
    if residual:
        label = "Рис." if label == "Рисунок" else "Рисунок"
    paragraph(document, f"{label} 1.1. Умовна схема", align=ALIGN.CENTER, style="Caption")
    if source:
        paragraph(document, source)
    prose()
    right = ALIGN.RIGHT
    title = "Таблиця 1.1. Умовні дані" if residual else "Таблиця 1.1"
    paragraph(document, title, align=right, style="Caption")
    if not residual:
        paragraph(document, "Умовні дані", align=ALIGN.CENTER)
    table(document)
    if source:
        paragraph(document, source)
    if "R15" in params:
        wording = params["R15"]["wording"]
        if residual:
            wording = {"Продовження табл.": "Продовження таблиці"}.get(wording, "Продовження табл.")
        paragraph(document, f"{wording} 1.1", align=right, style="Caption")
        table(document)
    prose()
    if "R16" in params:
        formula(document, "(1.1)" if residual else "(1.1.)")
        paragraph(document, "де: x — умовна змінна" if residual else "де x — умовна змінна")
    structural("ВИСНОВКИ")
    prose()
    sources = [name for name in ruleset.structural_headings if name.startswith("СПИСОК")]
    structural(sources[0] if sources else "СПИСОК ВИКОРИСТАНИХ ДЖЕРЕЛ")
    entry = "Умовне джерело. URL: https://example.org"
    if residual and "R14" in params:
        entry = "Умовна стаття. URL: https://uk.wikipedia.org/wiki/Example"
    paragraph(document, entry)
    if demo and "align" in params.get("R06", {}):
        structural("ДОДАТКИ").alignment = ALIGN.LEFT
    if "R17" in params:
        paragraph(document, "Додаток А", align=None if residual else right, new_page=not residual)
        paragraph(document, "Умовні вихідні дані", align=ALIGN.CENTER)
    return document
