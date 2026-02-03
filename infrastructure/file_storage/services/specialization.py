from infrastructure.file_storage.services.util import root_dir
from infrastructure.i18n.controllers.translator import Translator as t


def create(topic: str, file_name: str) -> None:
    path = root_dir() / "storage" /"content" / f"{topic}_{file_name}.yml"
    path.write_text(f"header:\n  title: {t.translate("your_title")}", encoding="utf-8")

def list(key: str) -> dict:
    BASE_DIR = root_dir() / "storage" / "content"
    pattern = f"{key}_*.yml"
    files = []
    for file_path in sorted(BASE_DIR.glob(pattern)):
        if "common" in file_path.stem:
            continue

        files.append(file_path)
    return files