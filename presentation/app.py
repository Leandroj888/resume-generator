import streamlit as st
from streamlit_js_eval import streamlit_js_eval
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1]))

from services.file_service import load_css, root_dir
from presentation.components.editor.editor import render_editor
from presentation.components.preview import render_preview
from presentation.components.console import render_console
from presentation.state import init_state
from infrastructure.i18n.controllers.translator import Translator as t

ROOT_DIR = root_dir()

init_state()

title = t.translate("page_title")
st.set_page_config(
    page_title=title,
    layout="wide",
    initial_sidebar_state="collapsed",
    page_icon=ROOT_DIR / "presentation" / "assets" / "favicon.png"
)


title_height = 90
#console_height = 150
console_height = 0
page_height = streamlit_js_eval(
        js_expressions='window.parent.innerHeight',
        key='HEIGHT',
        want_output=True,
    ) or 0 
page_height = page_height - console_height - title_height

if page_height < 0:
    page_height = 100


load_css()

st.title(title)
left, right = st.columns([1.20, 1])

with left:
    render_editor(page_height)

with right:
    render_preview(page_height)

#render_console(console_height)
