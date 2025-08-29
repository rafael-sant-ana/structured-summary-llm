from ...abstract_classes.VectorDB import VectorDB
import faiss
import json

from ..DataFetcher.get_default_data_fetcher import get_default_data_fetcher


class FAISS(VectorDB):
    def __init__(self, Tokenizer):
        """
        Initializes the FAISS vector database.
        """
        
        self.modelo = None
        self.index = None
        self.respostas = []
        self.Tokenizer = Tokenizer

    def init(self) -> bool:
        """
        Initializes the FAISS vector database with the given prompt and number of results to return.
        """

        DataFetcher = get_default_data_fetcher()

        respostas = DataFetcher.fetch_base_data_for_vector_db()

        embeddings = self.Tokenizer.encode(respostas)

        index = faiss.IndexFlatL2(embeddings.shape[1])
        index.add(embeddings)

        self.index = index
        self.respostas = respostas
        
        return True
    
    def get_k_best_documents(self, complaint: str, k: int = 3) -> str:
        """
        Returns the `k` best documents related to the given complaint.
        """
        
        if not all([self.Tokenizer, self.index]):
            raise RuntimeError("Modelo e índice ainda não foram carregados.")

        embedding = self.Tokenizer.encode([complaint])
        _, indices = self.index.search(embedding, k=k)
        top_responses = [self.respostas[i] for i in indices[0]]

        return top_responses