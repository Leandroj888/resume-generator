from infrastructure.file_storage.services.common import load

class Common:
    @classmethod
    def load(cls, key: str) -> dict:
        return load(key)