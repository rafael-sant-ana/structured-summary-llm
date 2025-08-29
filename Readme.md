## Install Docker & Docker-Compose
- Run install_docker.sh

## Run
- docker compose up --build -d
- docker exec -it ollama ollama pull llama3:instruct 
- docker exec -it ollama ollama pull qwen3:8b
- docker exec -it ollama ollama pull mistral:7b
- docker exec -it ollama ollama list

## Docker commands
- docker restart <container>
- docker exec -it ollama ollama list
- docker compose up --build --no-deps fastapi
- docker compose down
- docker compose restart fastapi
- docker compose up --build fastapi