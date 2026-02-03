import yaml
from infrastructure.file_storage.services.util import root_dir
from infrastructure.file_storage.services.yaml import load_yaml
from infrastructure.file_storage.providers.config_provider import ConfigProvider
from infrastructure.i18n.controllers.translator import Translator as t


def change(language: str) -> None:
    path = root_dir() / "storage" / "configs" / "system.yml"
    data = load_yaml(path)
    data["language"] = language

    with open(path, "w", encoding="utf-8") as file:
        yaml.safe_dump(
            data,
            file,
            allow_unicode=True,
            sort_keys=False
        )
        
        ConfigProvider.delete()
        t.delete()