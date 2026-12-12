"""R12: first-line indent of prose between two named headings of the guide."""

from docx.shared import Mm

from oformleno.engine import Location
from oformleno.rules._body_text import body_paragraphs, finding, manual
from oformleno.rules._page_geometry import fixable_length
from oformleno.rules.r06_structural_headings import _key

_KEYS = {"role", "first_line_mm", "from_heading", "until_heading"}


class FirstLineIndentChecker:
    def check(self, document, rule, ruleset):
        expected = rule.params.get("first_line_mm")
        if (
            set(rule.params) != _KEYS
            or rule.params["role"] != "body"
            or isinstance(expected, bool)
            or not isinstance(expected, (int, float))
            or not 0 < expected <= 50
        ):
            yield manual(rule, Location(), "Параметри абзацного відступу не підтримуються.")
            return
        start = end = None
        for index, paragraph in enumerate(document.paragraphs, 1):
            title = _key("".join(run.text for run in document.runs(paragraph)))
            if start is None and title == _key(rule.params["from_heading"]):
                start = index
            elif start is not None and title == _key(rule.params["until_heading"]):
                end = index
                break
        if start is None:
            # Title-page and contents lines look like prose, so do not guess.
            yield manual(
                rule,
                Location(),
                f"Не знайдено заголовок «{rule.params['from_heading']}», від якого починається "
                "основний текст.",
            )
            return
        for item in body_paragraphs(document, rule, ruleset):
            if item.location.paragraph < start or (end and item.location.paragraph > end):
                continue
            if item.reason:
                yield manual(rule, item.location, item.reason)
                continue
            text = "".join(run.text for run in document.runs(item.paragraph))
            alignment = document.effective_alignment(item.paragraph)
            if (alignment.resolved and alignment.value in ("center", "right")) or (
                text.strip().casefold().startswith(("джерело", "де "))
            ):
                continue  # Table titles, source lines and formula notes are not prose.
            indents = document.effective_indents(item.paragraph)
            if not indents.resolved:
                yield manual(rule, item.location, indents.reason)
            elif abs(indents.value[1] - expected) > ruleset.tolerance_mm:
                if text[:1].isspace():
                    yield manual(rule, item.location, "Відступ зроблено пробілами або табуляцією.")
                    continue
                yield finding(
                    rule,
                    item.location,
                    {"first_line_mm": indents.value[1]},
                    {"first_line_mm": expected},
                    f"Абзацний відступ: {indents.value[1]:g} мм; потрібно {expected:g} мм.",
                    fixable=fixable_length(expected, ruleset.tolerance_mm),
                )

    def fix(self, document, rule, ruleset):
        locations = {
            item.location.paragraph for item in self.check(document, rule, ruleset) if item.fixable
        }
        for index, paragraph in enumerate(document.paragraphs, 1):
            if index in locations:
                paragraph.paragraph_format.first_line_indent = Mm(rule.params["first_line_mm"])
        return len(locations)
