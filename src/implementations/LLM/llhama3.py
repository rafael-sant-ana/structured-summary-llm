import os
import requests
import json

from ...abstract_classes.LLM import LLM

OLLAMA_HOST = os.getenv("OLLAMA_HOST", "http://ollama:11434")

class LLHama3(LLM):
    def reply(self, prompt: str) -> str:
        try:
            response = requests.post(
                f"{OLLAMA_HOST}/api/generate",
                json={
                    "model": "llama3:instruct",
                    "prompt": prompt,
                    "stream": True
                },
                stream=True
            )

            if response.status_code == 200:
                full_response = ""
                for line in response.iter_lines(decode_unicode=True):
                    if line:
                        try:
                            data = json.loads(line)
                            full_response += data.get("response", "")
                        except json.JSONDecodeError as e:
                            return f"Erro ao decodificar JSON: {str(e)}"
                return full_response.strip()
            else:
                return f"Erro: {response.status_code} - {response.text}"

        except Exception as e:
            return f"Erro de requisição: {str(e)}"
