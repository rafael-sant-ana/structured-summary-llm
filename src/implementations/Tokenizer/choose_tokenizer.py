from .ParaphraseMultilingual import ParaphraseMultilingual
from .OllamaEmbeddings import OllamaEmbeddings

def choose_tokenizer(tokenizer_name: str):
    if tokenizer_name == "paraphrase_multilingual":
        return ParaphraseMultilingual()
    elif tokenizer_name == "ollama_embeddings":
        return OllamaEmbeddings()
    else:
        raise ValueError(f"Tokenizer {tokenizer_name} não suportado.")
