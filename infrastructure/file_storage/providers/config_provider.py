from infrastructure.file_storage.services.config import load_config


class ConfigProvider:
    _config: dict | None = None

    @classmethod
    def get(cls) -> dict:
        if cls._config is None:
            cls._config = load_config()
        return cls._config
    
    @classmethod
    def delete(cls) -> None:
        if cls._config:
            cls._config.clear()
            cls._config = None
