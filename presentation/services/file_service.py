from pathlib import Path
import streamlit_antd_components as sac
import streamlit as st
from infrastructure.file_storage.controllers.yaml import Yaml

def root_dir() -> Path:
    return Path(__file__).resolve().parents[2]

IMAGE_EXTENSIONS = {".png", ".jpg", ".jpeg", ".gif", ".webp"}

def process_file_tree():
    st.session_state.list_file = []
    index = Yaml.list_files_tree()
    root = next(iter(index))
    st.session_state.list_file.append(root)
    return build_nodes(index, root)


def build_nodes(index, current_dir):
    nodes = []

    items = index.get(current_dir, [])

    directories = [i for i in items if i.is_dir()]
    files = [i for i in items if not i.is_dir()]

    for item in directories:
        nodes.append(
            sac.TreeItem(
                label=f"📁 {item.name}",
                children=build_nodes(index, item)
            )
        )
        st.session_state.list_file.append(item)

    for item in files:
        icon = "📷" if item.suffix.lower() in IMAGE_EXTENSIONS else "📄"
        nodes.append(
            sac.TreeItem(label=f"{icon} {item.name}")
        )
        st.session_state.list_file.append(item)

    return nodes



def load_css():
    path_css = root_dir() / "presentation" / "assets" / "styles.css"
    css = path_css.read_text(encoding="utf-8")
    st.markdown(f"<style>{css}</style>", unsafe_allow_html=True)