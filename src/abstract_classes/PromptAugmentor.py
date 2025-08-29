from abc import ABC, abstractmethod

class PromptAugmentor(ABC):
    @abstractmethod
    def augment_prompt(self, complaint: str, k_best_documents: list[str]) -> str:
        """
        Abstract method to return the `k` best documents related to a complaint.
        Must be implemented by subclasses.
        """
        pass