from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from src.routes.complaint_response_routes import complaint_router
from contextlib import asynccontextmanager
from src.shared.states import vector_dbs

from src.implementations.Tokenizer.choose_tokenizer import choose_tokenizer
from src.implementations.VectorDB.choose_vector_db import choose_vector_db
from src.implementations.LLM.choose_llm import choose_llm
from src.implementations.PromptAugmentor.choose_prompt_augmentor import choose_prompt_augmentor

@asynccontextmanager
async def lifespan(app: FastAPI):
    print("🚀 Application startup: Initializing models...")
    
    tokenizer = choose_tokenizer("paraphrase_multilingual")
    
    faiss_db = choose_vector_db("faiss", tokenizer)
    faiss_db.init()
    
    vector_dbs["faiss_paraphrase_multilingual"] = faiss_db
    print("✅ faiss + paraphrase_multilingual initialized and ready.")

    #---    
    chroma_db = choose_vector_db("chroma", tokenizer)
    chroma_db.init() 
    
    vector_dbs["chroma_paraphrase_multilingual"] = chroma_db
    print("✅ chroma + paraphrase_multilingual initialized and ready.")
    

    print("✅ Models initialized and ready.")
    
    yield
    
    print("Shutting down...")
    vector_dbs.clear()

app = FastAPI(
    lifespan=lifespan
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(complaint_router)
