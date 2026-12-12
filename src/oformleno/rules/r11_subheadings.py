"""R11: wording and indent of confirmed headings, without guessing unstyled ones."""

import re

from docx.oxml.ns import qn

from oformleno.engine import Location
from oformleno.rules._body_text import finding, manual

_KEYS = {"trailing_period", "uppercase", "underline", "number_period", "indented"}
# "2020–2024 рр." ends with an abbreviation, not with a full stop.
_ABBREVIATION = re.compile(
    r"(?:\b(?:рр?|ін|грн|тис|млн|млрд|ст|обл)|т\.\s?[дпі])\.$", re.IGNORECASE
)


def heading_level(model, paragraph):
    """Heading level from a built-in style or outline level; None is not a heading."""
    chain = model.paragraph_style_chain(paragraph)
    if not chain.resolved:
        return None
    direct = paragraph._p.pPr
    for element in (direct, *(style.find(qn("w:pPr")) for style in chain.value)):
        outline = None if element is None else element.find(qn("w:outlineLvl"))
        if outline is not None:
            level = outline.get(qn("w:val"), "")
            return int(level) + 1 if level in set("012345678") and level else None
    for style in chain.value:
        name = style.find(qn("w:name"))
        match = re.fullmatch(
            r"heading ([1-9])", "" if name is None else name.get(qn("w:val"), "").casefold()
        )
        if match:
            return int(match.group(1))
    return None


def _automatic_number(model, paragraph):
    chain = model.paragraph_style_chain(paragraph)
    for element in (paragraph._p.pPr, *(style.find(qn("w:pPr")) for style in chain.value)):
        number = None if element is None else element.find(qn("w:numPr"))
        if number is not None:
            identifier = number.find(qn("w:numId"))
            return identifier is None or identifier.get(qn("w:val")) != "0"
    return False


class SubheadingsChecker:
    def check(self, document, rule, ruleset):
        expected = rule.params
        if (
            not expected
            or not set(expected) <= _KEYS
            or any(not isinstance(value, bool) for value in expected.values())
        ):
            yield manual(rule, Location(), "Параметри правила заголовків не підтримуються.")
            return
        for index, paragraph in enumerate(document.paragraphs, 1):
            runs = [run for run in document.runs(paragraph) if run.text.strip()]
            text = "".join(run.text for run in document.runs(paragraph)).strip()
            level = heading_level(document, paragraph)
            if level is None or not text:
                continue
            actual, target, reasons = {}, {}, set()
            if expected.get("trailing_period") is False and (
                text.endswith(".")
                and not text.endswith("..")
                and not _ABBREVIATION.search(text)
                # A bare number owns its period; only a title must not end with one.
                and not re.fullmatch(r"(?:\w+\s+)?[\d.]+", text)
            ):
                actual["trailing_period"], target["trailing_period"] = True, False
            if expected.get("underline") is False:
                underlines = [document.effective_underline(run) for run in runs]
                if any(item.resolved and item.value for item in underlines):
                    actual["underline"], target["underline"] = True, False
                reasons.update(item.reason for item in underlines if not item.resolved)
            if expected.get("number_period"):
                number = re.match(
                    r"(?:розділ\s+)?\d{1,2}(?:\.\d{1,2})*(\.?)(?:\s|$)"
                    if level == 1
                    else r"\d{1,2}(?:\.\d{1,2})+(\.?)(?:\s|$)",
                    text,
                    re.IGNORECASE,
                )
                if number and not number.group(1):
                    actual["number_period"], target["number_period"] = False, True
                elif not number and _automatic_number(document, paragraph):
                    reasons.add("Номер заголовка створює список Word; перевірте в ньому крапку.")
            if level > 1 and expected.get("uppercase") is False:
                letters = [character for character in text if character.isalpha()]
                caps = [document.effective_caps(run) for run in runs]
                # Short all-capital headings may be abbreviations.
                if len(letters) >= 8 and (
                    text.isupper() or (caps and all(item.resolved and item.value for item in caps))
                ):
                    actual["uppercase"], target["uppercase"] = True, False
            if level > 1 and expected.get("indented"):
                indents = document.effective_indents(paragraph)
                if not indents.resolved:
                    reasons.add(indents.reason)
                elif sum(indents.value) <= ruleset.tolerance_mm:
                    if text != "".join(run.text for run in document.runs(paragraph)).rstrip():
                        reasons.add("Відступ заголовка зроблено пробілами або табуляцією.")
                    else:
                        actual["indented"], target["indented"] = False, True
            location = Location(paragraph=index, excerpt=text[:50])
            if actual:
                yield finding(
                    rule,
                    location,
                    actual,
                    target,
                    "Заголовок не відповідає вимогам; "
                    "фактичні й потрібні властивості наведено у висновку.",
                )
            if reasons:
                yield manual(rule, location, " ".join(sorted(reasons)))
