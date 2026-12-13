"""Edges of the rules that the EOM profile does not use: what must not be reported."""

from io import BytesIO

import pytest
from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH as ALIGN
from docx.opc.constants import RELATIONSHIP_TYPE
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Mm, Pt
from fixtures.make_profiles import P1, P3, P4, P5, P6, PROSE, formula, paragraph, picture, table

from oformleno.engine import RuleEngine
from oformleno.fixer import fix_document_bytes
from oformleno.ruleset import load_ruleset

SOURCES = "СПИСОК ВИКОРИСТАНИХ ДЖЕРЕЛ"


def run(document, identifier, rule_id):
    """(severity, actual) pairs of one rule after saving and reopening the document."""
    stream = BytesIO()
    document.save(stream)
    ruleset = load_ruleset(identifier)
    report = RuleEngine().check(
        Document(BytesIO(stream.getvalue())),
        ruleset,
        document_type=ruleset.applicability.document_types[0],
        body_text_mode="ordinary",
    )
    assert not report.failed_rules
    return [(item.severity, item.actual) for item in report.findings if item.rule_id == rule_id]


def errors(document, identifier, rule_id):
    return [
        actual for severity, actual in run(document, identifier, rule_id) if severity != "manual"
    ]


# R06 and R07: chapters and structural headings without Word styles.
@pytest.mark.parametrize(
    "text",
    ("Розділ 1 присвячено умовним показникам роботи.", "ВСТУП\t3", "РОЗДІЛ 1. УМОВНА ЧАСТИНА\t5"),
)
def test_prose_and_contents_entries_are_not_structural_headings(text):
    document = Document()
    paragraph(document, text)

    assert errors(document, P1, "R06") == []
    assert errors(document, P1, "R07") == []


def test_typed_capitals_satisfy_the_heading_rule_and_small_letters_do_not():
    document = Document()
    paragraph(document, "ВИСНОВКИ", style="Heading 1", align=ALIGN.CENTER)
    assert errors(document, P1, "R06") == []

    paragraph(document, "Вступ", style="Heading 1", align=ALIGN.CENTER)
    assert len(errors(document, P1, "R06")) == 1


# R08 and R09: captions typed next to their object.
def test_caption_above_a_figure_is_an_error_only_where_the_guide_names_the_place():
    document = Document()
    paragraph(document, "Рис. 1.1. Умовна схема")
    picture(document)
    paragraph(document, PROSE)

    assert errors(document, P1, "R08") == [{"position": "above"}]
    assert errors(document, P4, "R08") == []


def test_unlabelled_figure_is_left_for_a_person():
    document = Document()
    picture(document)
    paragraph(document, PROSE)

    assert [severity for severity, _actual in run(document, P1, "R08")] == ["manual"]


def test_the_only_table_has_no_number_in_one_guide_and_has_it_in_another():
    document = Document()
    paragraph(document, "Таблиця 1.1", align=ALIGN.RIGHT)
    paragraph(document, "Умовні дані", align=ALIGN.CENTER)
    table(document)

    assert errors(document, P1, "R09") == [{"label": "Таблиця 1.1"}]
    assert errors(document, P4, "R09") == []


@pytest.mark.parametrize(
    ("caption", "wrong_for"),
    (("Рис. 1. 2. Умовна схема", P6), ("Рисунок 2.1 – Умовна схема", P5)),
)
def test_figure_captions_written_like_the_example_in_each_guide(caption, wrong_for):
    document = Document()
    picture(document)
    paragraph(document, caption)
    paragraph(document, PROSE)

    for identifier in (P5, P6):
        assert len(errors(document, identifier, "R08")) == (identifier == wrong_for)


# R07 and R05 of the ZI coursework: what the guide requires and what is only customary.
def test_only_chapters_must_start_on_a_new_page_in_the_coursework():
    document = Document()
    for title in ("ЗМІСТ", "ВСТУП", "РОЗДІЛ 1. УМОВНА ЧАСТИНА", "ВИСНОВКИ", SOURCES):
        paragraph(document, title, style="Heading 1")
        paragraph(document, PROSE)

    severities = [severity for severity, _ in run(document, P6, "R07")]
    assert severities == ["warning", "error", "warning", "warning"]
    assert [severity for severity, _ in run(document, P1, "R07")] == ["error"] * 4


@pytest.mark.parametrize(
    ("spacing", "expected"),
    (
        (0.9, "error"),
        (1.0, "warning"),
        (1.15, "warning"),
        (1.2, "error"),
        (1.4, "error"),
        (1.5, None),
        (2, "error"),
        (Pt(18), "error"),
    ),
)
@pytest.mark.parametrize("place", ("sources", "numbered", "table"))
def test_coursework_spacing_where_the_supervisor_decides(spacing, expected, place):
    document = Document()
    document.styles["Normal"].paragraph_format.line_spacing = 1.5
    if place == "table":
        cells = [cell.paragraphs[0] for cell in table(document)._cells]
    else:
        paragraph(document, SOURCES, style="Heading 1")
        style = "List Number" if place == "numbered" else None
        cells = [paragraph(document, f"Умовне джерело {n}", style=style) for n in (1, 2)]
    for cell in cells:
        cell.paragraph_format.line_spacing = spacing

    found = run(document, P6, "R05")
    # Every wrong entry is an error of its own; a table or an allowed list is reported once.
    count = 2 if expected == "error" and place != "table" else 1
    assert [severity for severity, _ in found] == ([expected] * count if expected else [])


def test_reduced_spacing_is_still_an_error_in_the_text_and_appendices():
    document = Document()
    document.styles["Normal"].paragraph_format.line_spacing = 1.0
    paragraph(document, PROSE)
    paragraph(document, SOURCES, style="Heading 1")
    paragraph(document, "Умовне джерело")
    paragraph(document, "Додаток А", style="Heading 1")
    paragraph(document, PROSE)

    assert [severity for severity, _ in run(document, P6, "R05")] == ["error", "error", "warning"]


def test_unknown_table_spacing_is_one_manual_check():
    document = Document()
    table(document)
    table(document)

    assert run(document, P6, "R05") == [("manual", None)]


def test_autofix_keeps_spacing_that_the_supervisor_may_have_allowed():
    document = Document()
    document.styles["Normal"].paragraph_format.line_spacing = 1.5
    paragraph(document, SOURCES, style="Heading 1")
    for spacing in (1.15, 1.2, 2.0):
        paragraph(document, "Умовне джерело").paragraph_format.line_spacing = spacing
    stream = BytesIO()
    document.save(stream)

    fixed = fix_document_bytes(
        stream.getvalue(),
        load_ruleset(P6),
        document_type="course_project",
        body_text_mode="ordinary",
    )
    spacings = [
        item.paragraph_format.line_spacing
        for item in Document(BytesIO(fixed.document_bytes)).paragraphs[1:]
    ]
    assert spacings == [1.15, 1.5, 1.5]


# R11: headings.
@pytest.mark.parametrize(
    ("text", "expected"),
    (
        ("1.1. Умовні показники за 2020–2024 рр.", []),
        ("1.1. Умовні показники", []),
        ("1.1.", []),
        ("1.1. Умовні показники.", [{"trailing_period": True}]),
        ("1.1 Умовні показники", [{"number_period": False}]),
        ("1.1. УМОВНІ ПОКАЗНИКИ", [{"uppercase": True}]),
    ),
)
def test_subheading_wording(text, expected):
    document = Document()
    paragraph(document, text, style="Heading 2")

    assert errors(document, P4, "R11") == expected


def test_underlined_heading_and_missing_indent():
    document = Document()
    heading = paragraph(document, "1.1. Умовні показники", style="Heading 2")
    heading.runs[0].underline = True
    assert errors(document, P4, "R11") == [{"underline": True}]
    assert errors(document, P1, "R11") == [{"indented": False}]

    heading.paragraph_format.first_line_indent = Mm(10)
    assert errors(document, P1, "R11") == []


# R12: prose only, between the two headings.
def test_indent_is_checked_only_between_the_introduction_and_the_sources():
    document = Document()
    paragraph(document, PROSE)
    paragraph(document, "ВСТУП", style="Heading 1")
    paragraph(document, PROSE, indent=10)
    paragraph(document, "Джерело: розраховано за [1, с. 5].")
    paragraph(document, "Умовна назва таблиці", align=ALIGN.CENTER)
    paragraph(document, SOURCES, style="Heading 1")
    paragraph(document, PROSE)
    assert errors(document, P3, "R12") == []

    document.paragraphs[2].paragraph_format.first_line_indent = Mm(12.5)
    assert errors(document, P3, "R12") == [{"first_line_mm": pytest.approx(12.5, abs=0.02)}]


def test_indent_without_an_introduction_is_left_for_a_person():
    document = Document()
    paragraph(document, PROSE)

    assert [severity for severity, _actual in run(document, P3, "R12")] == ["manual"]


# R13: the source line.
def test_source_line_is_required_after_each_figure_and_table():
    document = Document()
    picture(document)
    paragraph(document, "Рис. 1. Умовна схема")
    paragraph(document, "Джерело: побудовано автором.")
    paragraph(document, "Таблиця 1")
    paragraph(document, "Умовні дані")
    table(document)
    paragraph(document, PROSE)

    assert errors(document, P3, "R13") == [{"source_label": False}]


# R14: Wikipedia, also when only the hyperlink target shows it.
def test_wikipedia_is_an_error_in_the_list_and_a_reminder_in_the_text():
    document = Document()
    paragraph(document, "Умовне посилання https://uk.wikipedia.org/wiki/Example")
    assert [severity for severity, _actual in run(document, P3, "R14")] == ["manual"]

    paragraph(document, SOURCES)
    entry = paragraph(document, "Умовна стаття")
    link = OxmlElement("w:hyperlink")
    target = "https://uk.wikipedia.org/wiki/Example"
    link.set(
        qn("r:id"), document.part.relate_to(target, RELATIONSHIP_TYPE.HYPERLINK, is_external=True)
    )
    entry._p.append(link)

    assert errors(document, P3, "R14") == [{"forbidden_domains": ["wikipedia.org"]}]


# R15: each guide has its own wording.
@pytest.mark.parametrize(
    ("text", "wrong_for"),
    (("Продовження табл. 1.2", P4), ("Продовження табл.1.2", P4), ("Продовження таблиці 1.2", P1)),
)
def test_table_continuation_wording_depends_on_the_profile(text, wrong_for):
    document = Document()
    paragraph(document, text)
    table(document)

    for identifier in (P1, P4):
        assert len(errors(document, identifier, "R15")) == (identifier == wrong_for)


# R16: formulas.
def test_formula_number_and_explanation():
    document = Document()
    formula(document, "(1.1.)")
    paragraph(document, "де x — умовна змінна")
    paragraph(document, "Де: звичайне речення, а не пояснення формули (1.1)")
    assert errors(document, P4, "R16") == []

    formula(document, "(1.2)")
    paragraph(document, "де: x — умовна змінна")
    assert errors(document, P4, "R16") == [{"number_period": False}, {"explanation_colon": True}]


# R17: appendices.
def test_appendix_place_and_page_but_not_mentions_of_it():
    document = Document()
    paragraph(document, "Додаток А наведено в кінці роботи.")
    paragraph(document, "Додаток А. Умовні дані\t25")
    paragraph(document, "Додаток А", align=ALIGN.RIGHT, new_page=True)
    assert errors(document, P4, "R17") == []

    paragraph(document, "Додаток Б")
    assert errors(document, P4, "R17") == [{"align": "left", "start_on_new_page": False}]
