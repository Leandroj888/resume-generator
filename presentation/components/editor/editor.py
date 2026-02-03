import streamlit as st
from presentation.components.editor.files import files
from presentation.components.editor.comands import comands
from presentation.components.editor.tree import tree

file_path = None

def render_editor(height: int) -> None:

    left, right = st.columns([0.50, 1])

    with left:
        tree(height-60)  
        comands()

    with right:
        files(height-60)  


