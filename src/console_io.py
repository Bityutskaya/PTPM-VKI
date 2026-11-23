from abc import ABC, abstractmethod


class InputOutputInterface(ABC):
    @abstractmethod
    def get_input(self, prompt: str) -> str:
        pass


class ConsoleIO(InputOutputInterface):
    def get_input(self, prompt: str) -> str:
        return input(prompt)