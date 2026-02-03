from reportlab.lib import colors
from infrastructure.file_storage.services.yaml import load_yaml
from reportlab.lib.styles import ParagraphStyle


def load_styles(style_path: str) -> dict:
    raw = load_yaml(style_path)

    styles = {}
    for name, props in raw.items():
        kwargs = props.copy()
        if "textColor" in kwargs:
            kwargs["textColor"] = colors.HexColor(kwargs["textColor"])

        styles[name] = ParagraphStyle(name=name, **kwargs)

    return styles