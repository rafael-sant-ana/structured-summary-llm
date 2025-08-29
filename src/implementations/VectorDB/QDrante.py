from typing import List
from ...abstract_classes.VectorDB import VectorDB
from qdrant_client import QdrantClient
from langchain.vectorstores import Qdrant
import json
from langchain_core.embeddings import Embeddings

from ..DataFetcher.get_default_data_fetcher import get_default_data_fetcher


class QDrante(VectorDB):
    def __init__(self, Tokenizer):
        """
        Initializes the FAISS vector database.
        """
        
        self.modelo = None
        self.index = None
        self.respostas = []
        self.Tokenizer = Tokenizer
        self.db = None

    def init(self) -> bool:
        """
        Initializes the FAISS vector database with the given prompt and number of results to return.
        """

        DataFetcher = get_default_data_fetcher()

        respostas = DataFetcher.fetch_base_data_for_vector_db()

        client = QdrantClient(host="localhost", port=6333)
        self.client = client
        Tokenizer = self.Tokenizer

        class EmbeddingModel(Embeddings):
            def __init__(self):
                self.model = "CustomTokenizer"

            def embed_documents(self, texts):
                return Tokenizer.encode(texts)
            def embed_query(self, text):
                return self.embed_documents([text])[0]


        embedding_model = EmbeddingModel()

        self.index = Qdrant.from_texts(
            texts=respostas,
            embedding=embedding_model,
            path="/tmp/local_qdrant",
            collection_name="atendimentos",
            qdrant_client=self.client,
        )


        self.respostas = respostas
        
        return True
    
    def get_k_best_documents(self, complaint: str, k: int = 3) -> str:
        """
        Returns the `k` best documents related to the given complaint.
        """
        
        if not all([self.Tokenizer, self.index]):
            raise RuntimeError("Modelo e índice ainda não foram carregados.")

        results = self.index.similarity_search(complaint, k)
        return [doc.page_content for doc in results]