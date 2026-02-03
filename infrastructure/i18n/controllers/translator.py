from infrastructure.i18n.providers.translator_provider import TranslatorProvider
from typing import Any

class Translator:
    @classmethod
    def translate(
        cls, 
        message: str,
        **kwargs: Any) -> str:
        return TranslatorProvider.translate(message, **kwargs)
    
    @classmethod
    def delete(cls) -> None:
        TranslatorProvider.delete()