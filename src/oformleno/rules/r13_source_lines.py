"""R13: a source line under every figure and table with a recognized caption."""

from oformleno.engine import Location
from oformleno.rules._body_text import finding, manual
from oformleno.rules._typed_captions import CONTINUATION, typed_captions


class SourceLinesChecker:
    def check(self, document, rule, ruleset):
        label = rule.params.get("source_label")
        if set(rule.params) != {"source_label"} or not isinstance(label, str) or not label.strip():
            yield manual(rule, Location(), "Параметри рядка джерела не підтримуються.")
            return
        for kind in ("figure", "table"):
            for item in typed_captions(document, kind):
                if item.position is None:
                    continue  # R08 and R09 already report an unrecognized caption.
                following = item.following.text if item.following else ""
                if following.casefold().startswith(label.casefold()) or CONTINUATION.match(
                    following
                ):
                    continue
                yield finding(
                    rule,
                    item.location,
                    {"source_label": False},
                    {"source_label": f"{label}: …"},
                    "Під рисунком не вказано джерело."
                    if kind == "figure"
                    else "Під таблицею не вказано джерело.",
                )
