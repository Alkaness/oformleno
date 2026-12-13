"""R05: multiple line spacing is distinct from exact or minimum point spacing."""

import re

from docx.oxml.ns import qn
from docx.text.paragraph import Paragraph

from oformleno.engine import Location
from oformleno.rules._body_text import body_paragraphs, finding, manual, parameter, representable
from oformleno.rules.r06_structural_headings import _key

_REDUCED = ("reduced_spacing", "reduced_heading")
_KINDS = {"multiple": "кратний", "exact": "точно", "at_least": "щонайменше"}


def _parameters(rule):
    expected = parameter(rule, "line_spacing", optional=_REDUCED)
    if not any(key in rule.params for key in _REDUCED):
        return expected, None
    values, heading = (rule.params.get(key) for key in _REDUCED)
    if (
        not isinstance(values, list)
        or len(values) != 2
        or any(isinstance(value, bool) or not isinstance(value, (int, float)) for value in values)
        or not 0 < values[0] <= values[1] < expected
        or not isinstance(heading, str)
        or not heading.strip()
    ):
        raise ValueError("Параметри зменшеного інтервалу неповні або непідтримувані.")
    return expected, (*values, heading)


def _number(value):
    return str(round(float(value), 2)).replace(".", ",")


def _shown(spacing):
    if spacing.kind == "multiple":
        return f"{_number(spacing.value)} рядка"
    return f"{_KINDS[spacing.kind]} {_number(spacing.value)} пт"


def _sources(document, heading, ruleset):
    """Entries of the source list: from its heading to the next part of the work."""
    titles, inside, result = {_key(title) for title in ruleset.structural_headings}, False, []
    for index, paragraph in enumerate(document.paragraphs, 1):
        text = "".join(run.text for run in document.runs(paragraph))
        key = _key(text)
        if key == _key(heading) or key in titles or re.match(r"додат(?:ок|ки)\b", key):
            inside = key == _key(heading)
        elif inside and text.strip():
            result.append((Location(paragraph=index, excerpt=text[:50]), paragraph))
    return result


def _cells(document, table):
    result = []
    for element in table._tbl.iter(qn("w:p")):
        paragraph = Paragraph(element, table._parent)
        text = "".join(run.text for run in document.runs(paragraph))
        if text.strip():
            result.append((Location(excerpt=text[:50]), paragraph))
    return result


def _check_reduced(document, rule, expected, reduced, sources):
    """The supervisor may allow the reduced range here; any other spacing is an error."""
    low, high, _heading = reduced
    places = [("Список джерел", sources, True)]
    places += [
        (f"Таблиця {number} за порядком у документі", _cells(document, table), False)
        for number, table in enumerate(document.tables, 1)
    ]
    target, unclear = {"kind": "multiple", "value": expected}, []
    for place, members, fixable in places:
        outside, smaller = [], []
        for location, paragraph in members:
            spacing = document.effective_line_spacing(paragraph)
            if not spacing.resolved:
                if place not in unclear:
                    unclear.append(place)
            elif spacing.value.kind == "multiple" and low <= spacing.value.value <= high:
                smaller.append((location, spacing.value.value))
            elif spacing.value.kind != "multiple" or spacing.value.value != expected:
                outside.append((location, spacing.value))
        for location, value in outside if fixable else outside[:1]:
            yield finding(
                rule,
                location,
                {"kind": value.kind, "value": value.value},
                target,
                f"{place}: міжрядковий інтервал {_shown(value)}; потрібно {_number(expected)} "
                f"або {_number(low)}–{_number(high)} за рішенням керівника.",
                fixable=fixable and representable(expected, 240),
            )
        if smaller:
            values = "; ".join(_number(value) for value in sorted({item[1] for item in smaller}))
            yield finding(
                rule,
                smaller[0][0],
                {"kind": "multiple", "value": smaller[0][1]},
                target,
                f"{place}: міжрядковий інтервал {values} рядка замість {_number(expected)}. "
                f"{_number(low)}–{_number(high)} допускається за рішенням керівника.",
                severity="warning",
            )
    if unclear:
        yield manual(
            rule,
            Location(),
            f"Не вдалося визначити міжрядковий інтервал. {'; '.join(unclear)}.",
        )


class BodyLineSpacingChecker:
    def check(self, document, rule, ruleset):
        try:
            expected, reduced = _parameters(rule)
        except ValueError as error:
            yield manual(rule, Location(), str(error))
            return
        sources = _sources(document, reduced[2], ruleset) if reduced else []
        listed = {location.paragraph for location, _paragraph in sources}
        for item in body_paragraphs(document, rule, ruleset):
            if item.location.paragraph in listed:
                continue
            if item.reason:
                yield manual(rule, item.location, item.reason)
                continue
            spacing = document.effective_line_spacing(item.paragraph)
            if not spacing.resolved:
                yield manual(rule, item.location, spacing.reason)
                continue
            value = spacing.value
            if value.kind != "multiple" or value.value != expected:
                unit = "рядка" if value.kind == "multiple" else "пт"
                yield finding(
                    rule,
                    item.location,
                    {"kind": value.kind, "value": value.value},
                    {"kind": "multiple", "value": expected},
                    f"Міжрядковий інтервал: {_KINDS[value.kind]} {value.value:g} {unit}; "
                    f"потрібно {expected:g} рядка.",
                    fixable=representable(expected, 240),
                )
        if reduced:
            yield from _check_reduced(document, rule, expected, reduced, sources)

    def fix(self, document, rule, ruleset):
        locations = {
            item.location.paragraph for item in self.check(document, rule, ruleset) if item.fixable
        }
        for index, paragraph in enumerate(document.paragraphs, 1):
            if index in locations:
                paragraph.paragraph_format.line_spacing = float(rule.params["line_spacing"])
        return len(locations)
