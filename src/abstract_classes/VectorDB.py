from abc import ABC, abstractmethod

class VectorDB(ABC):
    # __init__ implementations should depend on a Tokenizer instance.

    @abstractmethod
    def init(self) -> str:
        """
        Abstract method to return the `k` best documents related to a text.
        Must be implemented by subclasses.
        """
        pass

    @abstractmethod
    def get_k_best_documents(self, prompt: str, k: int) -> str:
        """
        Abstract method to return the `k` best documents related to a text.
        Must be implemented by subclasses.
        """
        pass