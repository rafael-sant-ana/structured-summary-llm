from fastapi import HTTPException, status #type: ignore
from ..shared.states import vector_dbs, tokenizers, llms, prompt_augmentors

from ..implementations.LLM.choose_llm import choose_llm
from ..implementations.Tokenizer.choose_tokenizer import choose_tokenizer
from ..implementations.VectorDB.choose_vector_db import choose_vector_db
from ..implementations.PromptAugmentor.choose_prompt_augmentor import choose_prompt_augmentor

def get_vector_db(db_name: str, tokenizer):
    """
    Retrieves a pre-initialized vector database from the global cache.
    """
    key = f"{db_name}_{tokenizer.name}"
    db = vector_dbs.get(key)
    if not db:
        vector_dbs[key] = choose_vector_db(db_name, tokenizer)
        db = vector_dbs.get(key)
        db.init()

    return db

def get_tokenizer(tokenizer_name: str):
    """
    Retrieves a pre-initialized tokenizer from the global cache.
    """
    tokenizer = tokenizers.get(tokenizer_name)
    if not tokenizer:
        tokenizers[tokenizer_name] = choose_tokenizer(tokenizer_name)
        tokenizer = tokenizers.get(tokenizer_name)

    return tokenizer

def get_llm(llm_name: str):
    """
    Retrieves a pre-initialized LLM from the global cache.
    """
    llm = llms.get(llm_name)
    if not llm:
        llms[llm_name] = choose_llm(llm_name)
        llm = llms.get(llm_name)

    return llm

def get_prompt_augmentor(augmentor_name: str):
    """
    Retrieves a pre-initialized prompt augmentor from the global cache.
    """
    augmentor = prompt_augmentors.get(augmentor_name)
    if not augmentor:
        prompt_augmentors[augmentor_name] = choose_prompt_augmentor(augmentor_name)
        augmentor = prompt_augmentors.get(augmentor_name)

    return augmentor