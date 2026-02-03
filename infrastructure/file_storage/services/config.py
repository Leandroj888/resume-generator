
from infrastructure.file_storage.services.style import load_styles
from infrastructure.file_storage.services.util import root_dir
from infrastructure.file_storage.services.yaml import load_yaml


def merge_dicts(picture: dict, styles: dict, templates: dict, other: dict, system: dict) -> dict:
    result = {}
    result["picture"] = {}
    for key, value in picture.items():
        result["picture"][key] = value

    result["styles"] = {}
    for key, value in styles.items():
        result["styles"][key] = value

    result["templates"] = {}
    for key, value in templates.items():
        result["templates"][key] = value

    result["others"] = {}
    for key, value in other.items():
        result["others"][key] = value

    result["system"] = {}
    for key, value in system.items():
        result["system"][key] = value
    return result

def load_config() -> dict:
    BASE_DIR = root_dir() / "storage"
    picture_path = BASE_DIR / "configs" / "picture.yml"
    style_path = BASE_DIR / "configs" / "styles.yml"
    template_path = BASE_DIR / "templates" / "default.yml"
    other_path = BASE_DIR / "configs" / "others.yml"
    system_path = BASE_DIR / "configs" / "system.yml"
    return merge_dicts(load_yaml(picture_path), load_styles(style_path), load_yaml(template_path), load_yaml(other_path), load_yaml(system_path))