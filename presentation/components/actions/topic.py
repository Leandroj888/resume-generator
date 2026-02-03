import streamlit as st
from infrastructure.file_storage.controllers.util import Util
from infrastructure.file_storage.controllers.topic import Topic
from infrastructure.i18n.controllers.translator import Translator as t
from presentation.services.file_service import process_file_tree
from infrastructure.application.controllers.factory import Factory

def topic_button():
    if st.button("📂", help=t.translate("button_topic")):
        popup_topic()

@st.dialog(t.translate("button_topic"))
def popup_topic():    
    text = st.text_input(t.translate("name"), max_chars=10)
    if st.button(t.translate("process")):    
        if not text:
            st.error(t.translate("all_field_required"))
        else:    
            Topic.create(Util.normalize_name(text))
            process_file_tree()
            Factory.all()
            st.session_state.show_success = True
            st.rerun()