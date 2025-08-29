from abc import ABC, abstractmethod

class Tokenizer(ABC):
    # On __init__, set tokenizer name. Example: self.name = 'tokenizer_name
    @abstractmethod
    def encode(self, text: list[str]): # should return a numpy array
        """
        Abstract method to generate an embedding for the given text.
        Must be implemented by subclasses.
        """
        pass