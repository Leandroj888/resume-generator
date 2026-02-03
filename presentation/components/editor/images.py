import streamlit as st
from PIL import Image    

def editor_image(height: int):   
    image = Image.open(st.session_state.current_file)
    original_width, original_height = image.size

    scale = height / original_height
    max_width = int(original_width * scale)
    st.image(image, caption="", width=max_width)
