from pathlib import Path
from infrastructure.file_storage.services.util import normalize_name, write, delete


class Util:

    @classmethod
    def write(cls, path: Path, content: str) -> None:
        write(path, content)

    @classmethod
    def normalize_name(cls, name: str) -> str:
        return normalize_name(name)
    
    @classmethod
    def delete(cls, path: Path) -> None:
        delete(path)