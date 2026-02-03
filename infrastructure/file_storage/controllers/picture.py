from pathlib import Path
from infrastructure.file_storage.services.picture import create, example_profile, mount_path
from reportlab.platypus import Image

class Picture:

    @classmethod
    def create(cls, file_name: str, bytes_data: bytes) -> None:
        create(file_name, bytes_data)

    @classmethod
    def example_profile(cls) -> Image:
        return example_profile()

    @classmethod
    def mount_path(cls, file_name: str) -> Path:
        return mount_path(file_name)