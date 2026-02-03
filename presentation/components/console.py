import streamlit as st

def render_console(console_height: int) -> None:
    #st.subheader("Console")

    logs = "\n".join(st.session_state.logs[-20:])
    st.text_area("console", logs, height=console_height, disabled=True, key="console-box")

