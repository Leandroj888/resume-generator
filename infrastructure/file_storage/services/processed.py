from pathlib import Path
from infrastructure.file_storage.services.util import root_dir
from infrastructure.file_storage.services.util import normalize_name

def get_path(file) -> Path:
    return root_dir() / "storage" / "processed" / f"{file}.pdf"

def list():
    path = root_dir() / "storage" /"processed" 
    return [
        f.stem
        for f in path.iterdir()
        if f.is_file()
    ]

def delete():
    path = root_dir() / "storage" / "processed" 
    for file in path.iterdir():
        if file.is_file():
            file.unlink()

def mount_path(file_name: str) -> Path:
    file_path = root_dir() / "storage" / "processed" / normalize_name(f"{file_name}.pdf")
    return file_path