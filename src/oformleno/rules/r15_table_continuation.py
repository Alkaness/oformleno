"""R15: wording above the next part of a table, which differs between guides."""

import re

from oformleno.engine import Location
from oformleno.rules._body_text import finding, manual
from oformleno.rules._typed_captions import CONTINUATION


class TableContinuationChecker:
    def check(self, document, rule, ruleset):
        wording = rule.params.get("wording")
        if set(rule.params) != {"wording"} or not isinstance(wording, str) or not wording.strip():
            yield manual(rule, Location(), "Параметри продовження таблиці не підтримуються.")
            return
        pattern = re.compile(r"\s+".join(map(re.escape, wording.split())) + r"\s*\d", re.IGNORECASE)
        for index, paragraph in enumerate(document.paragraphs, 1):
            text = "".join(run.text for run in document.runs(paragraph)).strip()
            if CONTINUATION.match(text) and not pattern.match(text):
                yield finding(
                    rule,
                    Location(paragraph=index, excerpt=text[:50]),
                    {"wording": text[:50]},
                    {"wording": f"{wording} і номер таблиці"},
                    f"Над продовженням таблиці потрібні слова «{wording}» і її номер.",
                )
