import yaml
from pathlib import Path
from infrastructure.file_storage.services.util import ALLOWED_DIRS, root_dir, write
from collections import defaultdict


def load_yaml(path: str) -> dict:
    with open(path, encoding="utf-8") as file:
        return yaml.safe_load(file)
    
def list_files_tree() -> dict[Path, list[Path]]:
    base_path = root_dir() / "storage"
    index = defaultdict(list)
    _list_files(base_path, base_path, index)
    return index


def _list_files(path: Path, base_path: Path, index: dict[Path, list[Path]]) -> None:
    for item in sorted(path.iterdir()):
        if path == base_path and item.is_dir() and item.name not in ALLOWED_DIRS:
            continue

        index[path].append(item)

        if item.is_dir():
            _list_files(item, base_path, index)

def write(path: Path, content: str) -> None:
    write(path, content)
