from infrastructure.file_storage.services.language import change


class Language:

    @classmethod
    def change(cls, language: str) -> None:
        change(language)