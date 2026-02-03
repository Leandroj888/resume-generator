from pathlib import Path
from infrastructure.file_storage.services.util import root_dir
from reportlab.platypus import Image
from reportlab.lib.units import cm


def create(file_name: str, bytes_data: bytes) -> None:
    path = root_dir() / "storage" / "assets" / f"{file_name}.png"
    path.write_bytes(bytes_data)


def example_profile() -> Image:
    path = root_dir() / "storage" / "assets" / "example_profile.png"
    return Image(path, width=2.3*cm, height=3.0*cm)

def mount_path(file_name: str) -> Path:
    file_path = root_dir() / "storage" /(f"{file_name}")
    return file_path