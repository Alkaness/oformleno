"""Every guide except EOM on saved synthetic works: demo, autofix and cross-checks."""

from collections import Counter
from io import BytesIO

import pytest
from docx import Document
from docx.shared import Pt
from fixtures.make_profiles import DEMO, P1, P2, P5, P7, P8, PROFILES, RESIDUAL, make_profile

from oformleno.engine import RuleEngine
from oformleno.fixer import fix_document_bytes
from oformleno.ruleset import DEFAULT_RULESET_ID, load_ruleset, selectable_rulesets


def saved(document):
    stream = BytesIO()
    document.save(stream)
    return stream.getvalue()


def check(content, identifier):
    ruleset = load_ruleset(identifier)
    report = RuleEngine().check(
        Document(BytesIO(content)),
        ruleset,
        document_type=ruleset.applicability.document_types[0],
        body_text_mode="ordinary",
    )
    assert not report.failed_rules and not report.unavailable_rules
    return report


def fix(content, identifier):
    ruleset = load_ruleset(identifier)
    return fix_document_bytes(
        content,
        ruleset,
        document_type=ruleset.applicability.document_types[0],
        body_text_mode="ordinary",
    )


def violations(report):
    return Counter(item.rule_id for item in report.findings if item.severity != "manual")


def test_profiles_are_selectable_by_a_complete_key_with_eom_first():
    profiles = selectable_rulesets()

    assert profiles[0].id == DEFAULT_RULESET_ID
    assert {profile.id for profile in profiles} == {DEFAULT_RULESET_ID, *PROFILES}
    keys = [
        (key.institution, key.department, key.discipline, key.work_type, key.year)
        for key in (profile.applicability for profile in profiles)
    ]
    assert len(set(keys)) == 9
    same_department = [key for key in keys if key[1].startswith("ММП")]
    assert len(same_department) == 2  # One department, two guides.


@pytest.mark.parametrize("identifier", PROFILES)
def test_every_requirement_points_to_a_place_in_the_guide(identifier):
    ruleset = load_ruleset(identifier)

    assert all(rule.source_location for rule in (*ruleset.rules, *ruleset.manual_checks))
    fixed = {rule.id for rule in ruleset.rules if rule.autofix}
    assert fixed <= {"R01", "R02", "R03", "R04", "R05", "R06", "R12"}


@pytest.mark.parametrize("identifier", PROFILES)
def test_correct_work_has_no_errors_or_warnings(identifier):
    assert violations(check(saved(make_profile(identifier)), identifier)) == {}


@pytest.mark.parametrize("identifier", PROFILES)
def test_demo_mistakes_are_all_found_and_autofix_leaves_none(identifier):
    content = saved(make_profile(identifier, demo=True))
    original = bytes(content)

    fixed = fix(content, identifier)

    assert violations(fixed.before) == DEMO[identifier]
    assert 4 <= sum(DEMO[identifier].values()) <= 10
    assert fixed.before.summary.fixable == sum(DEMO[identifier].values())
    assert violations(check(fixed.document_bytes, identifier)) == {}
    assert content == original
    before, after = Document(BytesIO(content)), Document(BytesIO(fixed.document_bytes))
    assert [p.text for p in before.paragraphs] == [p.text for p in after.paragraphs]


@pytest.mark.parametrize("identifier", [name for name in PROFILES if RESIDUAL[name]])
def test_mistakes_without_autofix_are_found_and_kept(identifier):
    fixed = fix(saved(make_profile(identifier, demo=True, residual=True)), identifier)

    assert violations(fixed.before) == Counter(DEMO[identifier]) + Counter(RESIDUAL[identifier])
    assert violations(fixed.after) == RESIDUAL[identifier]


@pytest.mark.parametrize(("written_for", "checked_by"), ((P1, P2), (P2, P1)))
def test_works_of_one_department_do_not_pass_the_other_guide(written_for, checked_by):
    content = saved(make_profile(written_for))

    assert violations(check(content, written_for)) == {}
    assert violations(check(content, checked_by))["R04"] > 0


def test_recommended_margins_are_a_warning_not_an_error():
    document = make_profile(P2)
    document.sections[0].left_margin = Pt(60)

    report = check(saved(document), P2)

    assert report.summary.errors == 0 and report.summary.warnings == 1


def test_requirements_missing_from_the_laboratory_guides_are_not_invented():
    document = make_profile(P7, residual=True)
    document.sections[0].left_margin = Pt(10)

    assert violations(check(saved(document), P7)) == {}


def test_both_afm_guides_share_one_set_of_rules():
    def rules(identifier):
        return [
            (rule.id, rule.name, rule.params, rule.severity, rule.autofix, rule.quote)
            for rule in load_ruleset(identifier).rules
        ]

    assert rules(P5) == rules(P8)
