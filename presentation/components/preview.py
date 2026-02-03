import streamlit as st

from infrastructure.file_storage.controllers.processed import Processed
from infrastructure.i18n.controllers.translator import Translator as t



def render_preview(height: int) -> None:
    files = Processed.list()

    default_file = st.session_state.get("pdf_selected")

    left, right = st.columns([5, 1])

    with left:
        text_select_file = t.translate("select_file")
        file = st.selectbox(
            text_select_file,
            help=text_select_file,
            key="pdf_select",
            options=files,
            index=files.index(default_file) if default_file in files else 0
        )

    with right:
        st.container(key= "download-container")
        if file:
            pdf_path = Processed.get_path(file)
            with open(pdf_path, "rb") as f:
                st.download_button(
                    label= t.translate("download_pdf"),
                    data=f,
                    file_name=pdf_path.name,
                    mime="application/pdf"
                )

    if file:
        st.session_state.pdf_selected = file
        pdf_path = Processed.get_path(file)
        st.pdf(pdf_path, height=height-70)

