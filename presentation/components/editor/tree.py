import streamlit as st
import streamlit_antd_components as sac
from services.file_service import process_file_tree

def tree(height: int):
    with st.container(key= "tree-container", height=height):
        selected = sac.tree(
            items=process_file_tree(),
            open_all=True, 
            size='sd', 
            color='lime',
            return_index=True,
            height=height
        )

    
    if not selected or not isinstance(selected, int):
        st.session_state.selected = None;
        return
    
    st.session_state.selected = selected