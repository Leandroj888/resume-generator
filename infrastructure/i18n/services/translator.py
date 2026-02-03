from typing import Any
from babel.support import Translations

class Translator:    
    def __init__(self, locales_dir: str, locale: str):
        self._translations = Translations.load(
            dirname=locales_dir,
            locales=[locale],
            domain="messages"
        )

    def translate(
        self,
        message: str,
        **kwargs: Any
    ) -> str:
        merged_params = {}
        
        if kwargs:
            merged_params: dict[str, Any] = {}
            merged_params.update(kwargs)
        translated = self._translations.gettext(message)

        if translated == message:
            print(f"No have translation for '{translated}'")
            pass

        if merged_params:
            try:
                return translated % merged_params
            except KeyError as exc:
                raise ValueError(
                    f"Missing translation parameter: {exc}"
                ) from exc

        return translated