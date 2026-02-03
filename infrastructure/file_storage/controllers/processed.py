from pathlib import Path
from infrastructure.file_storage.services.processed import list, delete, mount_path, get_path


class Processed:

    @classmethod
    def get_path(cls, file_name) -> dict:
        return get_path(file_name)

    @classmethod
    def list(cls) -> dict:
        return list()

    @classmethod
    def delete(cls) -> dict:
        delete()

    @classmethod
    def mount_path(cls, file_name: str) -> Path:
        return mount_path(file_name)