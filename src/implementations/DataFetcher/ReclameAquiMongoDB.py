import os
import requests
import json

from ...abstract_classes.DataFetcher import DataFetcher

class ReclameAquiMongoDB(DataFetcher):
    def fetch_base_data_for_vector_db(self):
        json_path = "atendimento.json"  # Path to the JSON file containing the data
        with open(json_path, "r", encoding="utf-8") as f:
            dados = json.load(f)
        respostas = [item["resposta"] for item in dados]

        ids = []
        for i, resposta in enumerate(respostas):
            ids.append(f"resposta_{i}")

        return respostas