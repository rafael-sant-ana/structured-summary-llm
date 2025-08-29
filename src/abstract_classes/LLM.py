from abc import ABC, abstractmethod

class LLM(ABC):
    @abstractmethod
    def reply(self, prompt: str) -> str:
        """
        Abstract method to generate a reply based on the given prompt.
        Must be implemented by subclasses.
        """
        pass