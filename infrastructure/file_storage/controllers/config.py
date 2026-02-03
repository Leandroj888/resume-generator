from infrastructure.file_storage.providers.config_provider import ConfigProvider


class Config:
    @classmethod
    def get(cls) -> dict:
        return ConfigProvider.get()
    
    @classmethod
    def delete(cls) -> None:
        ConfigProvider.delete()