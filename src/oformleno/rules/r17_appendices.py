"""R17: the word «Додаток» on the right of a new page."""

import re

from oformleno.engine import Location
from oformleno.rules._body_text import TextParagraph, finding, manual
from oformleno.rules._page_geometry import GeometryUncertain
from oformleno.rules.r07_new_page import _blocks, _section_boundaries, _start_state
from oformleno.rules.r11_subheadings import heading_level

_WORD = r"додаток\s+(?:[а-яґєіїa-z]|\d{1,2})"


class AppendicesChecker:
    def check(self, document, rule, ruleset):
        if rule.params != {"align": "right", "start_on_new_page": True}:
            yield manual(rule, Location(), "Параметри правила додатків не підтримуються.")
            return
        blocks = list(_blocks(document.document.element.body))
        positions = {element: index for index, element in enumerate(blocks)}
        try:
            boundaries = _section_boundaries(document)
        except GeometryUncertain:
            boundaries = None
        for index, paragraph in enumerate(document.paragraphs, 1):
            runs = document.runs(paragraph)
            text = "".join(run.text for run in runs).strip()
            if not re.fullmatch(_WORD + r"\.?", text, re.IGNORECASE) and not (
                re.match(_WORD + r"\b", text, re.IGNORECASE) and heading_level(document, paragraph)
            ):
                continue  # A contents entry or a sentence about an appendix.
            item = TextParagraph(
                paragraph,
                Location(paragraph=index, excerpt=text[:50]),
                tuple(run for run in runs if run.text),
            )
            actual, target, reasons = {}, {}, set()
            alignment = document.effective_alignment(paragraph)
            if not alignment.resolved:
                reasons.add(alignment.reason)
            elif alignment.value != "right":
                actual["align"], target["align"] = alignment.value, "right"
            state = _start_state(document, item, blocks, positions, boundaries)
            if state is None:
                reasons.add("Початок додатка з нової сторінки неможливо підтвердити.")
            elif not state:
                actual["start_on_new_page"], target["start_on_new_page"] = False, True
            if actual:
                yield finding(
                    rule,
                    item.location,
                    actual,
                    target,
                    "Додаток не відповідає вимогам; "
                    "фактичні й потрібні властивості наведено у висновку.",
                )
            if reasons:
                yield manual(rule, item.location, " ".join(sorted(reasons)))
