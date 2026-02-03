from typing import Any
from infrastructure.i18n.services.file_service import locales
from infrastructure.i18n.services.translator import Translator
from infrastructure.file_storage.controllers.config import Config


class TranslatorProvider:
    _translator: Translator | None = None

    @classmethod
    def get(cls) -> Translator:
        if cls._translator is None:
            config = Config.get()
            cls._translator = Translator(locales(), config["system"]["language"])
        return cls._translator

    @classmethod
    def translate(
        cls, 
        message: str,
        **kwargs: Any) -> str:
        return cls.get().translate(message, **kwargs)
    
    @classmethod
    def delete(cls) -> None:
        if cls._translator:
            cls._translator = None