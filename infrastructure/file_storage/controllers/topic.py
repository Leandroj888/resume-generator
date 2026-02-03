from infrastructure.file_storage.services.topic import create, list_topic, load_all


class Topic:

    @classmethod
    def create(cls, file_name: str) -> None:
        create(file_name)

    @classmethod
    def list_topic(cls) -> dict:
        return list_topic()

    @classmethod
    def load_all(cls) -> dict:
        return load_all()