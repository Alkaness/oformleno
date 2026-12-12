"""R16: typed numbers and explanations of Word formulas."""

import re

from docx.oxml.ns import qn

from oformleno.engine import Location
from oformleno.rules._body_text import finding, manual


class FormulasChecker:
    def check(self, document, rule, ruleset):
        if rule.params != {"number_period": True, "explanation_colon": False}:
            yield manual(rule, Location(), "Параметри правила формул не підтримуються.")
            return
        formula = False
        for index, paragraph in enumerate(document.paragraphs, 1):
            text = "".join(run.text for run in document.runs(paragraph)).strip()
            math = next(paragraph._p.iter(qn("m:oMath")), None) is not None
            if not text and not math:
                continue
            location = Location(paragraph=index, excerpt=text[:50] or None)
            if math and re.search(r"\(\d+(?:\.\d+)*\)$", text):
                yield finding(
                    rule,
                    location,
                    {"number_period": False},
                    {"number_period": True},
                    "Після номера формули в дужках потрібна крапка, наприклад «(1.2.)».",
                )
            elif formula and re.match(r"де\s*:", text, re.IGNORECASE):
                yield finding(
                    rule,
                    location,
                    {"explanation_colon": True},
                    {"explanation_colon": False},
                    "Після слова «де» під формулою двокрапку не ставлять.",
                )
            formula = math
