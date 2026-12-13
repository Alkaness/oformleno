"""Run the actual app with Streamlit's component-event protocol and session state."""

import base64
import json
import re
import runpy
import shutil
import sys
from pathlib import Path

from docx import Document
from docx.shared import Pt
from streamlit.components.v2.bidi_component.main import _make_trigger_id
from streamlit.proto.WidgetStates_pb2 import WidgetStates
from streamlit.testing.v1 import AppTest

APP = Path(__file__).resolve().parents[1] / "app" / "streamlit_app.py"
TELEGRAM = "https://t.me/obiqur"


def event(app, kind, value):
    component = app.get("bidi_component")[0]
    states = WidgetStates()
    trigger = states.widgets.add()
    trigger.id = _make_trigger_id(component.proto.id, "events")
    trigger.json_trigger_value = json.dumps([{"event": kind, "value": value}])
    return app._run(states)


def checker():
    app = AppTest.from_file(str(APP))
    app.query_params["view"] = "check"
    return app.run()


def view(app):
    assert not app.exception
    return json.loads(app.get("bidi_component")[0].proto.json)


def test_start_page_is_landing_whose_cta_opens_the_checker():
    app = AppTest.from_file(str(APP)).run()
    assert not app.exception
    assert "oformleno_result" not in app.session_state
    event(app, "open", True)
    assert app.query_params["view"] == "check"
    assert view(app)["report"] is None


def landing(**secrets):
    app = AppTest.from_file(str(APP))
    app.secrets = {"UNRELATED": "1", **secrets}
    app.run()
    assert not app.exception
    return app.get("bidi_component")[0].proto


def test_landing_shows_four_plans_and_buy_buttons_lead_to_no_payment():
    html = landing().html_content
    plans = re.findall(r"<h3[^>]*>([^<]+)</h3>\s*<p><span[^>]*>([^<]+)</span>([^<]*)</p>", html)
    assert plans == [
        ("Free", "0 грн", ""),
        ("Разова перевірка", "29 грн", ""),
        ("Сесійний пропуск", "149 грн", " за семестр"),
        ("Для кафедр", "20 грн", " за студента на рік"),
    ]
    assert "не оголошено" not in html
    doors = re.findall(r'<button class="cta" type="button" data-count="(.+?)"[^>]*>(.+?)<', html)
    assert doors == [
        ("buy-29", "Купити"),
        ("buy-149", "Купити"),
        ("lead-license", "Залишити заявку"),
    ]
    assert html.count("Купити</") == 2
    assert set(re.findall(r'(?:href|action)="([^"]*)"', html)) == {
        "?view=check",
        "#landing-how",
        "#landing-pricing",
        TELEGRAM,
    }
    # The dialog is shared; the script shows this link only for the department licence.
    assert f'telegram" href="{TELEGRAM}" target="_blank" rel="noopener" hidden>' in html


def test_landing_contacts_goatcounter_only_with_a_code():
    plain = landing()
    assert json.loads(plain.json) == {}
    for text in (plain.html_content, plain.css_content, plain.js_content):
        assert "gc.zgo.at" not in text and "goatcounter.com" not in text
        assert "https://" not in text.replace(f'href="{TELEGRAM}"', "")
    form = "https://docs.google.com/forms/d/e/example/viewform"
    assert json.loads(landing(GOATCOUNTER_CODE="example", LEAD_FORM_URL=form).json) == {
        "counter_script": "https://gc.zgo.at/count.js",
        "counter_url": "https://example.goatcounter.com/count",
        "lead_form": form,
    }


def test_landing_lists_every_guide_that_the_checker_offers():
    html = landing().html_content
    items = re.findall(r"<li>(Кафедра [^<]+)</li>", html)
    profiles = view(checker())["profiles"]
    assert len(items) == len(profiles) == 9
    for profile in profiles:
        year = profile["work"].rsplit(" · ", 1)[1]
        discipline = profile["work"].split(" · ")[0] if profile["work"].count(" · ") == 2 else ""
        assert any(item.endswith(year) and discipline in item for item in items)
    text = re.sub(r"<[^>]+>", "", html)
    assert "Немає вашої методички? Напишіть мені в Telegram, і ми її додамо" in text


def test_modules_loaded_before_a_deploy_are_replaced(monkeypatch):
    loaded = {name: sys.modules[name] for name in sys.modules if name.startswith("oformleno")}
    assert view(checker())["profiles"] and sys.modules["oformleno.web"] is loaded["oformleno.web"]
    monkeypatch.delattr("oformleno.is_current")
    monkeypatch.delattr("oformleno.web.profile_options")
    try:
        assert len(view(checker())["profiles"]) == 9
        assert sys.modules["oformleno.web"] is not loaded["oformleno.web"]
    finally:
        # Other tests hold classes of the first import.
        for name in [name for name in sys.modules if name.startswith("oformleno")]:
            del sys.modules[name]
        sys.modules.update(loaded)


def test_a_new_guide_alone_makes_the_running_package_outdated(tmp_path):
    package = tmp_path / "src/oformleno/__init__.py"
    package.parent.mkdir(parents=True)
    (tmp_path / "rulesets").mkdir()
    shutil.copy(sys.modules["oformleno"].__file__, package)
    running = runpy.run_path(str(package))

    assert running["is_current"]()
    (tmp_path / "rulesets/new-guide.yaml").touch()
    assert not running["is_current"]()


def test_initial_app_is_ukrainian_with_no_retained_uploads():
    app = checker()
    assert view(app)["report"] is None
    assert app.session_state.oformleno_result.result is None
    assert app.session_state.oformleno_interface.upload is None


def test_real_component_handles_ordinary_text_and_clears_upload(eom_fixtures, tmp_path):
    document = Document(eom_fixtures["good"])
    paragraph = document.paragraphs[0]
    paragraph.style = "Normal"
    paragraph.runs[0].font.name = "Calibri"
    paragraph.runs[0].font.size = Pt(12)
    paragraph.paragraph_format.line_spacing = 1
    source = tmp_path / "generated.docx"
    document.save(source)
    original = source.read_bytes()
    encoded = base64.b64encode(original).decode("ascii")
    app = checker()
    event(
        app, "upload", {"name": "generated.docx", "content": encoded, "body_text_mode": "ordinary"}
    )
    result = app.session_state.oformleno_result.result
    assert result.before.summary.errors == 3 and result.after.summary.errors == 0
    assert result.before.body_text_mode == result.after.body_text_mode == "ordinary"
    assert "Звичайні абзаци — основний текст" in view(app)["report"]
    assert app.session_state.oformleno_interface.upload is None
    assert encoded not in repr(app.session_state.to_dict())
    assert all(encoded not in str(widget) for widget in app._session_state.get_widget_states())
    event(app, "reveal", True)
    assert base64.b64decode(view(app)["download"]) == result.corrected != original
    assert source.read_bytes() == original
    event(app, "reset", True)
    assert view(app)["report"] is None


def test_real_component_upload_reveal_download_bytes_and_reset(eom_fixtures):
    app = checker()
    original = eom_fixtures["bad_r02"].read_bytes()
    encoded = base64.b64encode(original).decode("ascii")
    event(app, "upload", {"name": "PRIVATE_IDENTIFIER.docx", "content": encoded})
    initial = view(app)
    assert initial["can_reveal"] and initial["download"] is None
    assert "Знайдено 1 помилку" in initial["report"]
    assert app.session_state.oformleno_interface.upload is None
    assert encoded not in repr(app.session_state.to_dict())
    assert "PRIVATE_IDENTIFIER" not in repr(app.session_state.to_dict())
    for widget in app._session_state.get_widget_states():
        assert encoded not in str(widget) and "PRIVATE_IDENTIFIER" not in str(widget)
    event(app, "reveal", True)
    ready = view(app)
    assert ready["ready"] and "Знайдено 0 помилок" in ready["report"]
    corrected = base64.b64decode(ready["download"], validate=True)
    assert (
        corrected != original and corrected == app.session_state.oformleno_result.result.corrected
    )
    event(app, "reset", True)
    assert view(app)["report"] is None and app.session_state.oformleno_result.result is None
    app.run()
    assert view(app)["report"] is None


def test_invalid_input_clears_stale_copy_and_does_not_expose_filename(eom_fixtures):
    app = checker()
    event(
        app,
        "upload",
        {
            "name": "generated.docx",
            "content": base64.b64encode(eom_fixtures["bad_r02"].read_bytes()).decode("ascii"),
        },
    )
    event(app, "reveal", True)
    event(app, "upload", {"name": "PRIVATE_IDENTIFIER.docx", "content": "bm90LWRvY3g="})
    current = view(app)
    assert current["report"] is None and current["error"]
    assert "PRIVATE_IDENTIFIER" not in json.dumps(current)
    assert app.session_state.oformleno_result.result is None
    assert app.session_state.oformleno_interface.upload is None


def test_separate_apptest_sessions_are_isolated(eom_fixtures):
    first = checker()
    second = checker()
    event(
        first,
        "upload",
        {
            "name": "generated.docx",
            "content": base64.b64encode(eom_fixtures["bad_r08"].read_bytes()).decode("ascii"),
        },
    )
    assert view(first)["report"] and view(second)["report"] is None
    second.run()
    assert second.session_state.oformleno_result.result is None
