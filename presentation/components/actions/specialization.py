import streamlit as st
from infrastructure.file_storage.controllers.util import Util
from infrastructure.file_storage.controllers.topic import Topic
from infrastructure.file_storage.controllers.specialization import Specialization
from infrastructure.i18n.controllers.translator import Translator as t
from presentation.services.file_service import process_file_tree
from infrastructure.application.controllers.factory import Factory


def specialization_button():
    if st.button("📚", help=t.translate("button_specialization")):
        popup_specialization()

@st.dialog(t.translate("button_specialization"))
def popup_specialization():    
    language = st.selectbox(
        t.translate("select_language"),
        options=sorted(Topic.list_topic()),
    )

    text = st.text_input(t.translate("name"), max_chars=10)
    if st.button(t.translate("process")):
        
        if not language or not text:
            st.error(t.translate("all_field_required"))
        else:
            Specialization.create(language, Util.normalize_name(text))
            process_file_tree()
            Factory.all()
            st.session_state.show_success = True
            st.rerun()