from pathlib import Path
from infrastructure.file_storage.services.yaml import list_files_tree, write, load_yaml


class Yaml:

    @classmethod
    def list_files_tree(cls) -> dict[Path, list[Path]]:
        return list_files_tree()

    @classmethod
    def write(cls, path: Path, content: str) -> None:
        write(path, content)

    @classmethod
    def load_yaml(cls, path: str) -> dict:
        return load_yaml(path)