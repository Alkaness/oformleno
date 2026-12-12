"""Local Oformleno demo. Run: streamlit run app/streamlit_app.py."""

import base64
from importlib.resources import files

import streamlit as st

from oformleno import web
from oformleno.web import WebState, accept_upload, clear_result, reveal_copy, view_data

st.set_page_config(page_title="Оформлено · Перевірка документа", layout="wide")

_ASSETS = files("oformleno").joinpath("web_assets")
_INTERFACE = st.components.v2.component(
    "oformleno_interface",
    html=_ASSETS.joinpath("interface.html").read_text(encoding="utf-8"),
    css=_ASSETS.joinpath("interface.css").read_text(encoding="utf-8"),
    js=_ASSETS.joinpath("interface.js").read_text(encoding="utf-8"),
    isolate_styles=False,
)


def _landing_css() -> str:
    """Append the landing styles to the shared page rules, with fonts inlined."""
    css = "".join(
        _ASSETS.joinpath(name).read_text(encoding="utf-8")
        for name in ("interface.css", "landing.css")
    )
    for font in _ASSETS.joinpath("fonts").iterdir():
        data = base64.b64encode(font.read_bytes()).decode("ascii")
        css = css.replace(f"fonts/{font.name}", f"data:font/woff2;base64,{data}")
    return css


def _landing_data() -> dict[str, str]:
    """Return the optional integrations; without secrets the landing contacts no other site."""
    secrets = st.secrets if st.secrets.load_if_toml_exists() else {}
    data = {}
    if code := secrets.get("GOATCOUNTER_CODE"):
        data["counter_script"] = "https://gc.zgo.at/count.js"
        data["counter_url"] = f"https://{code}.goatcounter.com/count"
    if form := secrets.get("LEAD_FORM_URL"):
        data["lead_form"] = form
    return data


def _open_checker() -> None:
    st.query_params["view"] = "check"


if st.query_params.get("view") != "check":
    st.components.v2.component(
        "oformleno_landing",
        html=_ASSETS.joinpath("landing.html").read_text(encoding="utf-8"),
        css=_landing_css(),
        js=_ASSETS.joinpath("landing.js").read_text(encoding="utf-8"),
        isolate_styles=False,
    )(key="oformleno_landing", data=_landing_data(), on_open_change=_open_checker)
    st.stop()


def _state() -> WebState:
    if "oformleno_result" not in st.session_state:
        st.session_state.oformleno_result = WebState()
    return st.session_state.oformleno_result


def _upload() -> None:
    payload = st.session_state.oformleno_interface.get("upload")
    if payload is not None:
        accept_upload(_state(), payload)


def _reveal() -> None:
    reveal_copy(_state())


def _reset() -> None:
    clear_result(_state())


# After a deploy, Streamlit Cloud can run this script with the older cached module.
_PROFILES = getattr(web, "profile_options", list)()

_INTERFACE(
    key="oformleno_interface",
    data={**view_data(_state()), "profiles": _PROFILES},
    on_upload_change=_upload,
    on_reveal_change=_reveal,
    on_reset_change=_reset,
)
