import streamlit as st
from infrastructure.file_storage.controllers.picture import Picture
from infrastructure.file_storage.controllers.util import Util
from presentation.services.file_service import process_file_tree
from infrastructure.i18n.controllers.translator import Translator as t

def picture_button():
    if st.button("🖼️", help=t.translate("button_picture")):
        popup_picture()

@st.dialog(t.translate("button_picture"))
def popup_picture():
    from_picture = t.translate("from_picture")
    from_picture_upload = t.translate("from_picture_upload")
    from_picture_cam = t.translate("from_picture_cam")

    picture = None
    option = st.radio(f"{from_picture}:", [from_picture_upload, from_picture_cam])
    if option == from_picture_upload:
        picture = st.file_uploader(t.translate("send_picture"), type=["png", "jpg", "jpeg"], label_visibility = "hidden")
    elif option == from_picture_cam:
        picture = st.camera_input(t.translate("take_picture"), help = t.translate("take_picture"), label_visibility = "hidden")
    text = st.text_input(t.translate("name"), max_chars=10)

    if st.button(t.translate("process")):
        if not picture or not text:
            st.error(t.translate("all_field_required"))
        else:
            bytes_data = picture.getvalue()
            Picture.create(Util.normalize_name(text), bytes_data)
            process_file_tree()
            st.session_state.show_success = True
            st.rerun()
