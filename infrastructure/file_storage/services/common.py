from pathlib import Path
from infrastructure.file_storage.services.util import root_dir
from infrastructure.file_storage.services.yaml import load_yaml
from infrastructure.i18n.controllers.translator import Translator as t

def create(topic: str) -> None:
    path = root_dir() / "storage" /"content" / f"{topic}_common.yml"
    path.write_text(f"name: {t.translate("your_name")}", encoding="utf-8")

def load(key: str) -> dict:
    BASE_DIR = root_dir() / "storage" / "content"
    common_path = Path(BASE_DIR / f"{key}_common.yml")
        
    if not common_path.exists() and not common_path.is_dir():
        print(t.translate("language_ignored_file_not_found", lang = key, file = common_path))
        return None
    
    common = load_yaml(common_path)
    if not common or not common.get("name"):
        print(t.translate("common_format_invalid", file = common_path))
        return None
    
    return common