import streamlit as st
import base64
from infrastructure.file_storage.controllers.config import Config
from infrastructure.i18n.controllers.translator import Translator as t
from infrastructure.file_storage.controllers.language import Language
from presentation.services.file_service import root_dir
from st_clickable_images import clickable_images

def language_button():
    config = Config.get()

    icon = icon_to_base64(config['system']['language'])
    text = t.translate("change_language")

    is_dark = st.get_option("theme.base") == "dark"

    if is_dark:
        background = "#131720"
        border = "#fafafa33"
    else:
        background = "#ffffff"
        border = "#31333f33"

    clicked = clickable_images(
        [
            icon
        ],
        titles=[text],
        div_style={
            "display": "flex",
            "alignItems": "center",
            "justifyContent": "center",
            "padding": "6px",
            "border": f"1px solid {border}",
            "borderRadius": "6px",
            "gap": "10px",
            "cursor": "pointer",
            "backgroundColor": background,
            "boxShadow": "0 1px 2px rgba(0,0,0,0.05)",
            "min-height": "2.5rem"
        },
        img_style={
            "max-height": "1.5rem",
            "cursor": "pointer",
        },
    )
    if clicked == 0:
        popup_interface_language()
    

@st.dialog(t.translate("change_language"))
def popup_interface_language():   
    clicked = clickable_images(
        [
            icon_to_base64("en"),
            icon_to_base64("pt_br")
        ],
        titles=[
            t.translate("english"),
            t.translate("brazilian")
        ],
        div_style={
            "display": "flex",
            "alignItems": "center",
            "justifyContent": "center",
            "padding": "6px",
        },
        img_style={
            "max-height": "128px",
            "cursor": "pointer",
            "padding": "32px"
        },
    )

    if clicked == 0:
        process("en")   

    if clicked == 1:
        process("pt_br")   

def icon_to_base64(language: str) -> str:
    icon_path = (
        root_dir()
        / "presentation"
        / "assets"
        / f"interface_language_{language}.png"
    )

    if not icon_path.exists:
        return icon_to_base64("en")
    
    encoded = base64.b64encode(icon_path.read_bytes()).decode()
    return f"data:image/png;base64,{encoded}"

def process(language: str) -> None:
    Language.change(language)
    st.session_state.show_success = True
    st.rerun()