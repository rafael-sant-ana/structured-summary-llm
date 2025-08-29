from .Chroma import Chroma
from .FAISS import FAISS
from .QDrante import QDrante

def choose_vector_db(vector_db_name: str, Tokenizer):
    if vector_db_name == "faiss":
        return FAISS(Tokenizer=Tokenizer)
    elif vector_db_name == "chroma":
        return Chroma(Tokenizer=Tokenizer)
    elif vector_db_name == "qdrant":
        return QDrante(Tokenizer=Tokenizer)
    else:
        raise ValueError(f"Vector DB {vector_db_name} não suportado.")

