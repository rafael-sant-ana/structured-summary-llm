from ...abstract_classes.VectorDB import VectorDB
import pysqlite3
import sys
sys.modules["sqlite3"] = sys.modules.pop("pysqlite3")
import chromadb
from chromadb import EmbeddingFunction, Embeddings
import json

from ..DataFetcher.get_default_data_fetcher import get_default_data_fetcher

class Chroma(VectorDB):
    def __init__(self, Tokenizer):
        """
        Initializes the FAISS vector database.
        """
        
        self.client = None
        self.Tokenizer = Tokenizer

        class TokenizerFunction(EmbeddingFunction):
            def __call__(self, texts: list[str]) -> list[list[float]]:
                """
                Encodes the given texts into embeddings.
                """
                return Tokenizer.encode(texts)

        self.TokenizerFunction = TokenizerFunction

    def init(self) -> bool:
        """
        Initializes the FAISS vector database with the given prompt and number of results to return.
        """

        DataFetcher = get_default_data_fetcher()

        respostas = DataFetcher.fetch_base_data_for_vector_db()

        ids = []
        for i, resposta in enumerate(respostas):
            ids.append(f"resposta_{i}")

        chroma_client = chromadb.Client()

        collection = chroma_client.create_collection(
            name="atendimento",
            embedding_function=self.TokenizerFunction(),
        )

        collection.add(
            ids=ids,
            documents=respostas,
        )

        self.client = chroma_client
        
        return True
    
    def get_k_best_documents(self, complaint: str, k: int = 3) -> str:
        """
        Returns the `k` best documents related to the given complaint.
        """
        
        collection = self.client.get_or_create_collection(name="atendimento")

        top_responses = collection.query(
            query_texts=[complaint],
            n_results=k,
            include=["documents"]
        )["documents"][0]

        return top_responses