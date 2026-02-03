from infrastructure.file_storage.services.specialization import create, list


class Specialization:

    @classmethod
    def create(cls, topic: str, file_name: str) -> None:
        create(topic, file_name)

    @classmethod
    def list(cls, key: str) -> dict:
        return list(key)