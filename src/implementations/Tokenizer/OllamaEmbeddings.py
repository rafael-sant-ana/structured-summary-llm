from ...abstract_classes.Tokenizer import Tokenizer
from langchain_ollama import OllamaEmbeddings as OllamaEmbeddingsModel
import numpy as np

class OllamaEmbeddings(Tokenizer):
    def __init__(self):
        self.model = OllamaEmbeddingsModel(
            model="llama3:instruct"
        )
        self.name = "ollama_embeddings"

    def encode(self, text: list[str]):

        return np.array(self.model.embed_documents(text))