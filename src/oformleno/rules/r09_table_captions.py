"""R09: combined table captions above tables with an independent SEQ counter."""

from oformleno.rules._captions import check_captions
from oformleno.rules._typed_captions import check_typed_captions


class TableCaptionsChecker:
    def check(self, document, rule, ruleset):
        check = check_captions if "style" in rule.params else check_typed_captions
        yield from check(document, rule, ruleset, "table")
