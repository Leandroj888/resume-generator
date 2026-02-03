import streamlit as st
from presentation.components.actions.delete import delete_button
from presentation.components.actions.topic import topic_button
from presentation.components.actions.specialization import specialization_button
from presentation.components.actions.generate import generate_button
from presentation.components.actions.language import language_button
from presentation.components.actions.picture import picture_button
from infrastructure.i18n.controllers.translator import Translator as t


def comands(): 
    col1, col2, col3, col4, col5, col6 = st.columns(6)
    with col1:
        language_button()

    with col2:
        topic_button()

    with col3:
        specialization_button()

    with col4:
        picture_button()

    with col5:
        generate_button()

    with col6:
        delete_button()

    if st.session_state.show_success:
        st.toast(t.translate("process_routine"), icon="✅")
        st.session_state.pop("show_success", False)