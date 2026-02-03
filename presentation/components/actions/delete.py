from pathlib import Path
from infrastructure.file_storage.controllers.util import Util
from infrastructure.i18n.controllers.translator import Translator as t
import streamlit as st

def delete_button():
    if st.button("🗑️", disabled=disabled(), help=t.translate("button_delete")):
        popup_delete()

def disabled() -> bool:
    if not st.session_state.selected:
        return True

    file_path = Path(st.session_state.list_file[st.session_state.selected])

    if file_path.name.startswith("example_"):
        return True

    if "configs" in file_path.parts:
        return True

    return False

@st.dialog(t.translate("button_delete"))
def popup_delete():
    file_path = st.session_state.list_file[st.session_state.selected]
    st.warning(t.translate("confimation_delete"))

    col1, col2 = st.columns(2)

    with col1:
        if st.button(t.translate("confirm")):
            Util.delete(file_path)
            st.session_state.pop("current_file", None)
            st.session_state.pop("confirm_delete", None)
            st.session_state.show_success = True
            st.rerun()

    with col2:
        if st.button(t.translate("cancel")):
            st.session_state.pop("confirm_delete", None)
