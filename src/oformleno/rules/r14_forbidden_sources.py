"""R14: forbidden domains in the list of sources, including hyperlink targets."""

from docx.oxml.ns import qn

from oformleno.engine import Location
from oformleno.rules._body_text import finding, manual
from oformleno.rules.r06_structural_headings import _key


class ForbiddenSourcesChecker:
    def check(self, document, rule, ruleset):
        domains = rule.params.get("forbidden_domains")
        heading = rule.params.get("list_heading")
        if (
            set(rule.params) != {"forbidden_domains", "list_heading"}
            or not isinstance(heading, str)
            or not isinstance(domains, list)
            or not domains
            or any(not isinstance(domain, str) or not domain.strip() for domain in domains)
        ):
            yield manual(rule, Location(), "Параметри заборонених джерел не підтримуються.")
            return
        in_list = False
        for index, paragraph in enumerate(document.paragraphs, 1):
            text = "".join(run.text for run in document.runs(paragraph))
            if _key(text) == _key(heading):
                in_list = True
                continue
            targets = [
                relation._target
                for link in paragraph._p.iter(qn("w:hyperlink"))
                if (relation := document.document.part.rels.get(link.get(qn("r:id"))))
                and relation.is_external
            ]
            found = [
                domain
                for domain in domains
                if any(domain.casefold() in value.casefold() for value in (text, *targets))
            ]
            if not found:
                continue
            location = Location(paragraph=index, excerpt=text[:50] or None)
            if in_list:
                yield finding(
                    rule,
                    location,
                    {"forbidden_domains": found},
                    {"forbidden_domains": "інше джерело"},
                    f"У списку джерел є посилання на {', '.join(found)}; "
                    "методичка не дозволяє цього джерела.",
                )
            else:
                yield manual(rule, location, "У тексті є посилання на заборонене джерело.")
