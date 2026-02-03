import streamlit as st
from infrastructure.application.controllers.factory import Factory
from infrastructure.i18n.controllers.translator import Translator as t

def generate_button():
    if st.button("▶️", help=t.translate("button_generate")):
        Factory.all()
        st.session_state.show_success = True