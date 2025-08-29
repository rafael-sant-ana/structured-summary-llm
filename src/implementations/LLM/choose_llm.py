from .llhama3 import LLHama3
from .mistral import Mistral
from .qwen import Qwen

def choose_llm(model_name: str):
    if model_name == "llama3":
        return LLHama3()
    elif model_name == "mistral":
        return Mistral()
    elif model_name == "qwen3":
        return Qwen()
    else:
        raise ValueError(f"Modelo {model_name} não suportado.")
