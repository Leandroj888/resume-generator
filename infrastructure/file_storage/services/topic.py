import yaml
from infrastructure.file_storage.services.util import root_dir
from infrastructure.file_storage.services.yaml import load_yaml
from infrastructure.i18n.controllers.translator import Translator as t
from infrastructure.file_storage.services.common import create as create_common


def common_file(topic: str) -> None:
    create_common(topic)

def create(file_name: str) -> None:
    data = load_template()
    result = ""
    if data:
        top_level_keys = list(data.keys())
        result = "\n".join(f"{key}: '{key}'" for key in top_level_keys)
    path = root_dir() / "storage" / "topics" / f"{file_name}.yml"
    path.write_text(result, encoding="utf-8")

    create_common(file_name)


def load_template() -> dict:
    return load_yaml(root_dir() / "storage" / "templates" / "default.yml")

def list_topic() -> dict:
    return [
        f.stem
        for f in (root_dir() / "storage" / "topics").iterdir()
        if f.is_file()
    ]

def load_all() -> dict:
    path = root_dir() / "storage" / "topics"
    paths = {}
    for file in path.glob("*.yml"):
        with open(file, encoding="utf-8") as f:
            paths[file.stem] = yaml.safe_load(f) 
    
    return paths