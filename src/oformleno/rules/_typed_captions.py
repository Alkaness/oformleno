"""Captions typed as text next to their object, for guides without Word styles."""

import re
from dataclasses import dataclass

from docx.oxml.ns import qn

from oformleno.engine import Location
from oformleno.rules._body_text import finding, manual
from oformleno.rules._caption_fields import CaptionUncertain
from oformleno.rules._captions import _blocks, _object

CONTINUATION = re.compile(r"продовження\s+табл", re.IGNORECASE)
_NUMBER = r"\s*№?\s*(\d+(?:\.\d+)*)\.?\s*(.*)$"
_LABELS = {
    "figure": re.compile(r"(рис\.|рисунок|рис|мал\.|малюнок)" + _NUMBER, re.IGNORECASE | re.DOTALL),
    "table": re.compile(r"(таблиця|табл\.|табл)" + _NUMBER, re.IGNORECASE | re.DOTALL),
}


@dataclass(frozen=True)
class Neighbour:
    """The nearest non-empty block; only a paragraph has text and a location."""

    node: object
    paragraph: object | None = None
    text: str = ""
    location: Location | None = None


@dataclass(frozen=True)
class TypedCaption:
    node: object
    location: Location
    caption: Neighbour | None = None
    title: Neighbour | None = None
    position: str | None = None
    following: Neighbour | None = None
    continuation: bool = False
    reason: str | None = None


def typed_captions(model, kind):
    """Associate every inline figure or table with the typed caption beside it."""
    paragraphs = {p._p: (index, p) for index, p in enumerate(model.paragraphs, 1)}
    paragraph_map = {node: paragraph for node, (_index, paragraph) in paragraphs.items()}
    items = []
    for node in _blocks(model.document.element.body):
        if node.tag == qn("w:sectPr"):
            continue
        index, paragraph = paragraphs.get(node, (None, None))
        text = "".join(run.text for run in model.runs(paragraph)).strip() if paragraph else ""
        reason = None
        try:
            is_object = _object(model, node, kind, paragraph_map)
        except CaptionUncertain as error:
            is_object, reason = True, str(error)
        opaque = next(node.iter(qn("w:drawing"), qn("w:pict"), qn("w:object")), None) is not None
        if paragraph is not None and not text and not is_object and not opaque:
            continue  # Empty paragraphs do not separate a caption from its object.
        location = Location(paragraph=index, excerpt=text[:50] or None)
        items.append((Neighbour(node, paragraph, text, location), is_object, reason))

    def at(index):
        return items[index][0] if 0 <= index < len(items) else Neighbour(None)

    def after(index):
        return at(index) if index < len(items) else None

    pattern, used = _LABELS[kind], set()
    for index, (item, is_object, reason) in enumerate(items):
        if not is_object:
            continue
        previous, following = at(index - 1), at(index + 1)
        if reason:
            yield TypedCaption(item.node, item.location, reason=reason)
        elif kind == "figure":
            if pattern.match(following.text):
                used.add(following.node)
                yield TypedCaption(
                    item.node, following.location, following, None, "below", after(index + 2)
                )
            elif pattern.match(previous.text) and previous.node not in used:
                used.add(previous.node)
                yield TypedCaption(
                    item.node, previous.location, previous, None, "above", after(index + 1)
                )
            else:
                yield TypedCaption(item.node, item.location)
        else:
            above = at(index - 2)
            if CONTINUATION.match(previous.text) or CONTINUATION.match(above.text):
                yield TypedCaption(
                    item.node,
                    previous.location,
                    position="above",
                    following=after(index + 1),
                    continuation=True,
                )
            elif (match := pattern.match(previous.text)) or (
                previous.text and (match := pattern.match(above.text)) and not match.group(3)
            ):
                direct = pattern.match(previous.text) is not None
                caption = previous if direct else above
                yield TypedCaption(
                    item.node,
                    caption.location,
                    caption,
                    None if direct else previous,
                    "above",
                    after(index + 1),
                )
            elif pattern.match(following.text) and not any(
                flag for _item, flag, _reason in items[index + 2 : index + 4]
            ):
                yield TypedCaption(
                    item.node, following.location, following, None, "below", after(index + 2)
                )
            else:
                yield TypedCaption(item.node, item.location)


def check_typed_captions(model, rule, ruleset, kind):
    expected = rule.params
    allowed = {"label", "position", "align", "title_align", "single_without_label"}
    usual = "below" if kind == "figure" else "above"
    if (
        not {"label"} <= set(expected) <= allowed
        or expected.get("position", usual) != usual
        or any(
            expected[name] not in ("left", "center", "right")
            for name in ("align", "title_align")
            if name in expected
        )
    ):
        yield manual(rule, Location(), "Параметри правила підписів не підтримуються.")
        return
    single = len(list(model.document.element.body.iter(qn("w:tbl")))) == 1
    for item in typed_captions(model, kind):
        if item.reason:
            yield manual(rule, item.location, item.reason)
            continue
        if item.continuation:
            continue  # R15 owns the wording above the next part of a table.
        if item.caption is None:
            yield manual(
                rule, item.location, "Підпис поруч із рисунком або таблицею не розпізнано."
            )
            continue
        if single and expected.get("single_without_label"):
            yield finding(
                rule,
                item.location,
                {"label": item.caption.text[:50]},
                {"label": "без слова «Таблиця» й номера"},
                "У роботі одна таблиця: за методичкою її не нумерують.",
            )
            continue
        actual, target, reasons = {}, {}, set()
        label, _number, rest = _LABELS[kind].match(item.caption.text).groups()
        if label.casefold() != expected["label"].casefold():
            actual["label"], target["label"] = label, expected["label"]
        if "position" in expected and item.position != usual:
            actual["position"], target["position"] = item.position, usual
        elif kind == "table" and rest:
            actual["layout"], target["layout"] = "combined_number_and_title", "title_below_number"
        elif kind == "table" and item.title is None:
            actual["title"], target["title"] = "немає", "під словом «Таблиця»"
        elif kind == "figure" and not rest:
            reasons.add("Назву рисунка в рядку з номером не знайдено.")
        for key, owner, name in (
            ("align", item.caption, "align"),
            ("title_align", item.title, "title_align"),
        ):
            if name not in expected or owner is None or (key == "align" and "layout" in actual):
                continue
            alignment = model.effective_alignment(owner.paragraph)
            if not alignment.resolved:
                reasons.add(alignment.reason)
            elif alignment.value != expected[name]:
                actual[key], target[key] = alignment.value, expected[name]
        if actual:
            yield finding(
                rule,
                item.location,
                actual,
                target,
                "Підпис не відповідає вимогам; "
                "фактичні й потрібні властивості наведено у висновку.",
            )
        if reasons:
            yield manual(rule, item.location, " ".join(sorted(reasons)))
