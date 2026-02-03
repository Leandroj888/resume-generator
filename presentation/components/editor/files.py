import streamlit as st
from PIL import Image, UnidentifiedImageError
from presentation.components.editor.yaml import editor_yaml
from presentation.components.editor.images import editor_image
    

def is_image(file) -> bool:
    try:
        Image.open(file).verify()
        return True
    except (UnidentifiedImageError, OSError):
        return False
    
def files(height):
    selected = st.session_state.selected

    if selected and isinstance(selected, int):
        selected_file = st.session_state.list_file[selected]
    if not selected or not isinstance(selected, int) or not selected_file.is_file():
        st.session_state.current_file = None
        st.session_state.editor_content = None
   
        return
    
    st.session_state.selected_file = selected_file
    
    if st.session_state.get("current_file") != selected_file:
        st.session_state.current_file = selected_file
        if not is_image(selected_file):
            st.session_state.editor_content = selected_file.read_text(encoding="utf-8")
       
    if is_image(st.session_state.current_file):
        editor_image(height)
        return
    editor_yaml(height)
