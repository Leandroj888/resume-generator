from infrastructure.application.services.factory import all


class Factory:

    @classmethod
    def all(cls) -> None:
        all()