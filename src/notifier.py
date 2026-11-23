from abc import ABC, abstractmethod


class NotifierInterface(ABC):
    @abstractmethod
    def send(self, message: str) -> bool:
        pass


class EmailNotifier(NotifierInterface):
    def send(self, message: str) -> bool:
        print(f"[ИМИТАЦИЯ EMAIL] Отправлено: {message}")
        return True