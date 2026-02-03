import streamlit as st

def init_state():
    if "current_file" not in st.session_state:
        st.session_state.setdefault("current_file", None)

    if "editor_content" not in st.session_state:
        st.session_state.setdefault("editor_content", "")

    if "console" not in st.session_state:
        st.session_state.setdefault("console", [])

    if "selected_file" not in st.session_state:
        st.session_state.setdefault("selected_file", None)

    if "logs" not in st.session_state:
        st.session_state.setdefault("logs", [])

    if "generated_files" not in st.session_state:
        st.session_state.setdefault("generated_files", [])

    if "selected" not in st.session_state:
        st.session_state.setdefault("selected", [])
        
    if "expanded" not in st.session_state:
        st.session_state.setdefault("expanded", [])

    if  "list_file" not in st.session_state:
        st.session_state.setdefault("list_file", [])

    if  "pdf_selected" not in st.session_state:
        st.session_state.setdefault("pdf_selected", None)

    if  "confirm_delete" not in st.session_state:
        st.session_state.setdefault("confirm_delete", None)

    if  "show_success" not in st.session_state:
        st.session_state.setdefault("show_success", False)