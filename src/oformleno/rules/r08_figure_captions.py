"""R08: figure caption placement, typography and automatic chapter numbering."""

from oformleno.rules._captions import check_captions
from oformleno.rules._typed_captions import check_typed_captions


class FigureCaptionsChecker:
    def check(self, document, rule, ruleset):
        check = check_captions if "style" in rule.params else check_typed_captions
        yield from check(document, rule, ruleset, "figure")
