from abc import ABC, abstractmethod

class DataFetcher(ABC):
    @abstractmethod
    def fetch_base_data_for_vector_db(self) -> str:
        """
        Abstract method to return the `k` best documents related to a complaint.
        Must be implemented by subclasses.
        """
        pass