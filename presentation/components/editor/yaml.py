import streamlit as st
from streamlit_ace import st_ace
from infrastructure.file_storage.providers.config_provider import ConfigProvider
from infrastructure.file_storage.controllers.util import Util
from infrastructure.application.controllers.factory import Factory

    
def editor_yaml(height: int):   
    code = st_ace(
        value=st.session_state.editor_content,
        language="yaml",
        theme="chaos",
        key=str(st.session_state.current_file),
        keybinding="vscode",
        font_size=14,
        tab_size=4,
        wrap=True,
        show_gutter=True,
        height=height-20
    )

    if code is not None:
        if code == st.session_state.editor_content:
            return
        st.session_state.editor_content = code
        
        ConfigProvider.delete()
        Util.write(st.session_state.current_file, st.session_state.editor_content)
        Factory.all()