from fastapi import APIRouter
from datetime import datetime, timedelta
from pydantic import BaseModel

from .dependencies import get_llm, get_prompt_augmentor, get_tokenizer, get_vector_db

complaint_router = APIRouter()

class AnswerRequest(BaseModel):
    complaint: str
    model: str = "llama3"
    vector_db: str = "faiss"
    tokenizer: str = "paraphrase_multilingual"

@complaint_router.post("/resposta")
def responder(req: AnswerRequest):
    llm_name = req.model
    vector_db_name = req.vector_db
    tokenizer_name = req.tokenizer

    llm = get_llm(llm_name)
    Tokenizer = get_tokenizer(tokenizer_name)
    vector_db = get_vector_db(vector_db_name, Tokenizer)

    prompt_augmentor = get_prompt_augmentor("trial1")

    k_best_documents = vector_db.get_k_best_documents(
        complaint=req.complaint,
        k=3
    )
    
    augmented_prompt = prompt_augmentor.augment_prompt(
        complaint=req.complaint,
        k_best_documents=k_best_documents
    )

    response = llm.reply(augmented_prompt)

    return {"resposta": response}

class Top3Request(BaseModel):
    complaint: str
    vector_db: str = "faiss"
    tokenizer: str = "paraphrase_multilingual"


@complaint_router.post("/top3")
def top3(req: Top3Request):
    tokenizer_name = req.tokenizer
    vector_db_name = req.vector_db

    Tokenizer = get_tokenizer(tokenizer_name)
    vector_db = get_vector_db(vector_db_name, Tokenizer)

    k_best_documents = vector_db.get_k_best_documents(
        complaint=req.complaint,
        k=3
    )

    return {"top3_respostas": k_best_documents}

